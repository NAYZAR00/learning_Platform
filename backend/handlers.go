package main

import (
	"encoding/json"
	"log"
	"net/http"
	"regexp"
	"strings"
	"time"
)

var (
	idRe       = regexp.MustCompile(`^[A-Za-z0-9-]{8,64}$`)
	nicknameRe = regexp.MustCompile(`^[\p{L}\p{M}\p{N} _.-]{2,24}$`)
)

type API struct {
	roadmap       *Roadmap
	store         Store
	challenges    []Challenge
	challengeByID map[string]*Challenge

	pg     *PGStore // set by EnableAcademy
	course *Course
	tutor  TutorLLM // nil: the tutor is off
	// tutorServerLimit caps the tutor messages of all learners together per day.
	tutorServerLimit int
	practice         *PracticeBank
	projects         map[string]*PracticeChallenge // real-world projects by ID
	py               *PyCourse
	runner           CodeRunner // nil: no sandbox, so no code runs
	tries            *attempts  // sign-ins and sign-ups
	site             *site      // set by Live: swaps the content without a restart
}

// NewAPI serves the given content (from JSON or the database) and saves to st.
func NewAPI(rm *Roadmap, challenges []Challenge, st Store) (*API, error) {
	list, byID, err := indexChallenges(challenges, rm)
	if err != nil {
		return nil, err
	}
	return &API{roadmap: rm, store: st, challenges: list, challengeByID: byID, tutorServerLimit: TutorServerLimit, tries: &attempts{window: 15 * time.Minute}}, nil
}

func (a *API) Routes() *http.ServeMux {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /api/health", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, http.StatusOK, map[string]string{"status": "ok"})
	})
	mux.HandleFunc("GET /api/roadmap", a.getRoadmap)
	mux.HandleFunc("GET /api/stats", a.getStats)
	mux.HandleFunc("GET /api/learners/{id}", a.getLearner)
	mux.HandleFunc("PATCH /api/learners/{id}", a.patchLearner)
	mux.HandleFunc("PUT /api/learners/{id}/done/{key}", a.setDone)
	mux.HandleFunc("DELETE /api/learners/{id}/done", a.resetDone)
	mux.HandleFunc("POST /api/learners/{id}/solves/{cid}", a.solve)
	mux.HandleFunc("GET /api/challenges", a.listChallenges)
	mux.HandleFunc("GET /api/challenges/{cid}", a.getChallenge)
	mux.HandleFunc("GET /api/challenges/{cid}/solutions", a.listSolutions)
	mux.HandleFunc("PUT /api/challenges/{cid}/solutions/{sid}/vote", a.vote)
	mux.HandleFunc("GET /api/leaderboard", a.leaderboard)
	a.academyRoutes(mux)
	a.insightRoutes(mux)
	a.practiceRoutes(mux)
	a.pyRoutes(mux)
	a.stationRoutes(mux)
	a.accountRoutes(mux)
	a.worldRoutes(mux)
	a.adminRoutes(mux)
	a.contentRoutes(mux)
	return mux
}

func (a *API) getRoadmap(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Cache-Control", "no-cache") // always check, so content edits show at once
	writeJSON(w, http.StatusOK, a.roadmap)
}

// getStats returns community numbers: how many learners, and how many
// finished each stage's lesson.
func (a *API) getStats(w http.ResponseWriter, r *http.Request) {
	n, counts, err := a.store.Stats()
	if err != nil {
		a.fail(w, err)
		return
	}
	lessons := map[string]int{}
	for _, s := range a.roadmap.Stages {
		lessons[s.ID] = counts[LessonKey(s.ID)]
	}
	writeJSON(w, http.StatusOK, map[string]any{"learners": n, "lessonsDone": lessons})
}

func (a *API) learnerID(w http.ResponseWriter, r *http.Request) (string, bool) {
	id := r.PathValue("id")
	if !idRe.MatchString(id) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return "", false
	}
	return id, true
}

func (a *API) getLearner(w http.ResponseWriter, r *http.Request) {
	id, ok := a.learnerID(w, r)
	if !ok {
		return
	}
	l, err := a.store.Get(id)
	a.respond(w, l, err)
}

type settingsPatch struct {
	Track        *string `json:"track"`
	HoursPerWeek *int    `json:"hoursPerWeek"`
	Nickname     *string `json:"nickname"`  // shown on the leaderboard; "" clears it
	DailyGoal    *int    `json:"dailyGoal"` // XP per day: 10, 20, 30 or 50
}

func (a *API) patchLearner(w http.ResponseWriter, r *http.Request) {
	id, ok := a.learnerID(w, r)
	if !ok {
		return
	}
	var p settingsPatch
	if !readJSON(w, r, &p) {
		return
	}
	if p.Track != nil && !a.roadmap.ValidTrack(*p.Track) {
		writeErr(w, http.StatusBadRequest, "unknown track")
		return
	}
	if p.HoursPerWeek != nil && (*p.HoursPerWeek < 1 || *p.HoursPerWeek > 80) {
		writeErr(w, http.StatusBadRequest, "hoursPerWeek must be 1 to 80")
		return
	}
	if p.DailyGoal != nil && *p.DailyGoal != 10 && *p.DailyGoal != 20 && *p.DailyGoal != 30 && *p.DailyGoal != 50 {
		writeErr(w, http.StatusBadRequest, "dailyGoal must be 10, 20, 30 or 50")
		return
	}
	if p.Nickname != nil {
		n := strings.TrimSpace(*p.Nickname)
		if n != "" && !nicknameRe.MatchString(n) {
			writeErr(w, http.StatusBadRequest, "nickname must be 2 to 24 letters, numbers, spaces, dots, dashes or underscores")
			return
		}
		p.Nickname = &n
	}
	l, err := a.store.Update(id, func(l *Learner) {
		if p.Nickname != nil {
			l.Nickname = *p.Nickname
		}
		if p.DailyGoal != nil {
			l.DailyGoal = *p.DailyGoal
		}
		if p.Track != nil {
			l.Track = *p.Track
		}
		if p.HoursPerWeek != nil {
			l.HoursPerWeek = *p.HoursPerWeek
		}
	})
	a.respond(w, l, err)
}

func (a *API) setDone(w http.ResponseWriter, r *http.Request) {
	id, ok := a.learnerID(w, r)
	if !ok {
		return
	}
	key := r.PathValue("key")
	if !a.roadmap.ValidKey(key) {
		writeErr(w, http.StatusNotFound, "unknown topic or lesson")
		return
	}
	var body struct {
		Done bool `json:"done"`
	}
	if !readJSON(w, r, &body) {
		return
	}
	l, err := a.store.Update(id, func(l *Learner) {
		if body.Done {
			l.Done[key] = true
		} else {
			delete(l.Done, key)
		}
	})
	a.respond(w, l, err)
}

func (a *API) resetDone(w http.ResponseWriter, r *http.Request) {
	id, ok := a.learnerID(w, r)
	if !ok {
		return
	}
	l, err := a.store.Update(id, func(l *Learner) { l.Done = map[string]bool{} })
	a.respond(w, l, err)
}

func (a *API) respond(w http.ResponseWriter, l Learner, err error) {
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, a.view(l))
}

// fail logs a storage error and sends a 500 without the details.
func (a *API) fail(w http.ResponseWriter, err error) {
	log.Printf("storage error: %v", err)
	writeErr(w, http.StatusInternalServerError, "storage error, try again")
}

func readJSON(w http.ResponseWriter, r *http.Request, v any) bool {
	return readJSONLimit(w, r, v, 4096)
}

func readJSONLimit(w http.ResponseWriter, r *http.Request, v any, limit int64) bool {
	r.Body = http.MaxBytesReader(w, r.Body, limit)
	dec := json.NewDecoder(r.Body)
	dec.DisallowUnknownFields()
	if err := dec.Decode(v); err != nil {
		writeErr(w, http.StatusBadRequest, "invalid JSON body")
		return false
	}
	return true
}

func writeJSON(w http.ResponseWriter, status int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	_ = json.NewEncoder(w).Encode(v)
}

func writeErr(w http.ResponseWriter, status int, msg string) {
	writeJSON(w, status, map[string]string{"error": msg})
}
