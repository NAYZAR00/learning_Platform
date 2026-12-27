// Command airoadmap serves the AI learning roadmap API and, in production,
// the built React app.
package main

import (
	"bufio"
	"flag"
	"fmt"
	"log"
	"net"
	"net/http"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"time"
)

func main() {
	loadDotEnv(".env")
	addr := flag.String("addr", envOr("ADDR", "127.0.0.1:8080"), "listen address; :8080 also lets other devices on the network in")
	dataFile := flag.String("data", envOr("DATA_FILE", "data/progress.json"), "where learner progress is saved")
	static := flag.String("static", envOr("STATIC_DIR", "../frontend/dist"), "built frontend to serve (skipped if missing)")
	dbURL := flag.String("db", os.Getenv("DATABASE_URL"), "PostgreSQL URL; empty means use the JSON file")
	importJSON := flag.Bool("import", false, "copy the JSON file's data into PostgreSQL, then exit")
	seed := flag.Bool("seed-content", false, "replace the lesson content in PostgreSQL with data/*.json, then exit")
	makeAdmin := flag.String("make-admin", "", "give this username the admin role, then exit")
	flag.Parse()

	if *makeAdmin != "" {
		pg, ok := openStore(*dbURL, *dataFile, false).(*PGStore)
		if !ok {
			log.Fatal("-make-admin needs DATABASE_URL (or -db)")
		}
		defer pg.Close()
		if err := pg.MakeAdmin(*makeAdmin); err != nil {
			log.Fatal(err)
		}
		log.Printf("%s is now an admin. Reload the site to see the Admin page", *makeAdmin)
		return
	}

	store := openStore(*dbURL, *dataFile, *importJSON)
	defer store.Close()
	roadmap, challenges, err := loadContent(store, *seed)
	if err != nil {
		log.Fatal(err)
	}
	api, err := NewAPI(roadmap, challenges, store)
	if err != nil {
		log.Fatal(err)
	}
	if pg, ok := store.(*PGStore); ok {
		course, err := loadAcademyCourse(pg, *seed)
		if err != nil {
			log.Fatal(err)
		}
		api.EnableAcademy(pg, course)
		if api.practice, err = loadPracticeBank(pg, false); err != nil {
			log.Fatal(err)
		}
		if api.projects, err = loadProjects(); err != nil {
			log.Fatal(err)
		}
		if api.py, err = loadPyCourse(pg, false); err != nil {
			log.Fatal(err)
		}
		log.Printf("python course: %d lessons and %d coding tasks", len(api.py.lessons), len(api.py.Tasks))
		if envOr("RUNNER", "docker") == "docker" {
			if r := newDockerRunner(); r != nil {
				api.runner = r
				log.Printf("coding practice: %d challenges, code runs in %s containers", len(api.practice.Challenges), RunnerImage)
			}
		}
		if envOr("TUTOR", "on") != "off" {
			api.tutor = newClaudeTutor()
			if v := os.Getenv("TUTOR_SERVER_LIMIT"); v != "" {
				n, err := strconv.Atoi(v)
				if err != nil || n < 0 {
					log.Fatalf("TUTOR_SERVER_LIMIT must be a whole number, not %q", v)
				}
				api.tutorServerLimit = n
			}
			log.Printf("AI tutor on: %s, %d messages a day per learner and %d for everyone together (TUTOR=off turns it off)", TutorModel, TutorDailyLimit, api.tutorServerLimit)
		}
	}
	var pages http.Handler
	if fi, err := os.Stat(*static); err == nil && fi.IsDir() {
		pages = spa(*static)
		log.Printf("serving frontend from %s", *static)
	}
	site, err := api.Live(pages)
	if err != nil {
		log.Fatal(err)
	}

	srv := &http.Server{
		Addr:              *addr,
		Handler:           logRequests(sameSite(site)),
		ReadHeaderTimeout: 5 * time.Second,
	}
	log.Printf("listening on %s", *addr)
	if !loopback(*addr) {
		log.Print("other devices on this network can open the site and use the AI tutor")
	}
	log.Fatal(srv.ListenAndServe())
}

func openStore(dbURL, dataFile string, importJSON bool) Store {
	if dbURL == "" {
		if importJSON {
			log.Fatal("-import needs DATABASE_URL (or -db)")
		}
		fs, err := OpenStore(dataFile)
		if err != nil {
			log.Fatalf("open %s: %v", dataFile, err)
		}
		log.Printf("saving progress to %s (set DATABASE_URL to use PostgreSQL)", dataFile)
		return fs
	}
	pg, err := OpenPG(dbURL)
	if err != nil {
		log.Fatal(err)
	}
	if importJSON {
		fs, err := OpenStore(dataFile)
		if err != nil {
			log.Fatalf("open %s: %v", dataFile, err)
		}
		l, n, err := pg.ImportFiles(fs)
		if err != nil {
			log.Fatalf("import: %v", err)
		}
		log.Printf("imported %d learners and %d solutions from %s", l, n, dataFile)
		pg.Close()
		os.Exit(0)
	}
	log.Print("saving progress to PostgreSQL")
	return pg
}

// loadContent returns the lessons and challenges to serve. With PostgreSQL
// they come from the database, which is filled from the JSON files built into
// the binary the first time (or every time, with -seed-content).
func loadContent(store Store, seed bool) (*Roadmap, []Challenge, error) {
	rm, err := loadRoadmap()
	if err != nil {
		return nil, nil, err
	}
	chs, err := loadChallenges()
	if err != nil {
		return nil, nil, err
	}
	pg, ok := store.(*PGStore)
	if !ok {
		if seed {
			return nil, nil, fmt.Errorf("-seed-content needs DATABASE_URL (or -db)")
		}
		return rm, chs, nil
	}
	if _, _, err := indexChallenges(chs, rm); err != nil {
		return nil, nil, err
	}
	has, err := pg.HasContent()
	if err != nil {
		return nil, nil, err
	}
	if seed || !has {
		if err := pg.SeedContent(rm, chs); err != nil {
			return nil, nil, fmt.Errorf("seed content: %w", err)
		}
		log.Printf("copied %d stages and %d challenges into PostgreSQL", len(rm.Stages), len(chs))
	}
	rm, chs, err = pg.LoadContent()
	if err != nil {
		return nil, nil, err
	}
	log.Printf("serving lesson content from PostgreSQL")
	return rm, chs, nil
}

// loadAcademyCourse fills the Python Academy course tables the first time
// (or with -seed-content) and reads the course from them.
func loadAcademyCourse(pg *PGStore, seed bool) (*Course, error) {
	has, err := pg.HasCourse()
	if err != nil {
		return nil, err
	}
	if seed || !has {
		c, err := loadCourse()
		if err != nil {
			return nil, err
		}
		if err := pg.SeedCourse(c); err != nil {
			return nil, fmt.Errorf("seed academy course: %w", err)
		}
		log.Printf("copied %d academy units into PostgreSQL", len(c.Units))
		if seed {
			b, err := loadPracticeBank(pg, true)
			if err != nil {
				return nil, err
			}
			log.Printf("copied %d practice challenges into PostgreSQL", len(b.Challenges))
			pc, err := loadPyCourse(pg, true)
			if err != nil {
				return nil, err
			}
			log.Printf("copied the Python course (%d lessons, %d coding tasks) into PostgreSQL", len(pc.lessons), len(pc.Tasks))
			pg.Close()
			os.Exit(0)
		}
	}
	return pg.LoadCourse()
}

// loadDotEnv sets KEY=value lines from a file, without overriding the real environment.
func loadDotEnv(path string) {
	f, err := os.Open(path)
	if err != nil {
		return
	}
	defer f.Close()
	sc := bufio.NewScanner(f)
	for sc.Scan() {
		line := strings.TrimSpace(sc.Text())
		k, v, ok := strings.Cut(line, "=")
		if !ok || strings.HasPrefix(line, "#") {
			continue
		}
		if _, set := os.LookupEnv(k); !set {
			os.Setenv(strings.TrimSpace(k), strings.Trim(strings.TrimSpace(v), `"'`))
		}
	}
}

// loopback reports whether only this computer can reach addr.
func loopback(addr string) bool {
	host, _, err := net.SplitHostPort(addr)
	if err != nil {
		return false
	}
	ip := net.ParseIP(host)
	return host == "localhost" || ip != nil && ip.IsLoopback()
}

// sameSite refuses changes and tutor questions sent by pages of other
// websites, which a browser would otherwise deliver to this server.
func sameSite(h http.Handler) http.Handler {
	guard := http.NewCrossOriginProtection()
	guard.SetDenyHandler(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		writeErr(w, http.StatusForbidden, "requests from other websites aren't allowed")
	}))
	return guard.Handler(h)
}

// spa serves files from dir and falls back to index.html for client routes.
// Built files in /assets/ have no fallback: a page opened before a rebuild may
// ask for one that is gone, and needs a clear 404 rather than HTML.
func spa(dir string) http.Handler {
	files := http.FileServer(http.Dir(dir))
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		p := filepath.Join(dir, filepath.Clean("/"+r.URL.Path))
		if _, err := os.Stat(p); err != nil || strings.HasSuffix(r.URL.Path, "/") {
			if strings.HasPrefix(r.URL.Path, "/assets/") {
				http.NotFound(w, r)
				return
			}
			w.Header().Set("Cache-Control", "no-cache") // always check, so a new build shows at once
			http.ServeFile(w, r, filepath.Join(dir, "index.html"))
			return
		}
		files.ServeHTTP(w, r)
	})
}

func logRequests(h http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		start := time.Now()
		h.ServeHTTP(w, r)
		if strings.HasPrefix(r.URL.Path, "/api/") {
			log.Printf("%s %s %s", r.Method, r.URL.Path, time.Since(start).Round(time.Microsecond))
		}
	})
}

func envOr(k, def string) string {
	if v := os.Getenv(k); v != "" {
		return v
	}
	return def
}
