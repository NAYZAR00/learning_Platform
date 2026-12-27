// Thin client for the Go API.
import { lang, loadModule } from "./i18n/index.js";

const ID_KEY = "ai-roadmap-learner";

// Browsers offer crypto.randomUUID only on https and localhost, so a phone that
// opens the site by its Wi-Fi address needs the longer way.
function newId() {
  if (crypto.randomUUID) return crypto.randomUUID();
  return Array.from(crypto.getRandomValues(new Uint8Array(16)), (b) => b.toString(16).padStart(2, "0")).join("");
}

// Each browser gets an anonymous learner id, kept in localStorage.
export function learnerId() {
  let id = null;
  try { id = localStorage.getItem(ID_KEY); } catch {}
  if (!id) {
    id = newId();
    try { localStorage.setItem(ID_KEY, id); } catch {}
  }
  return id;
}

// Signing in switches this browser to the account's learner. The guest who was
// here before is remembered, and comes back after signing out.
const GUEST_KEY = "ai-roadmap-guest";
export function becomeLearner(id) {
  const was = learnerId();
  if (was === id) return;
  try { localStorage.setItem(GUEST_KEY, was); localStorage.setItem(ID_KEY, id); } catch {}
}
export function becomeGuest() {
  try {
    const guest = localStorage.getItem(GUEST_KEY);
    localStorage.removeItem(GUEST_KEY);
    if (guest) localStorage.setItem(ID_KEY, guest); else localStorage.removeItem(ID_KEY);
  } catch {}
}

async function call(method, path, body) {
  // Lessons, tasks and exams of a course module need its translations: /…/py-m01…
  const translations = loadModule(/\/py-m(\d+)/.exec(path)?.[1]);
  const res = await fetch(`/api${path}`, {
    method,
    headers: body ? { "Content-Type": "application/json" } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (res.status === 401 && data.signIn) dispatchEvent(new Event("academy-signed-out"));
  if (!res.ok) throw Object.assign(new Error(data.error || `Request failed (${res.status})`), { status: res.status, data });
  await translations;
  return data;
}

// The learner's IANA time zone, so streaks roll over at their midnight.
export const tz = (() => { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC"; } catch { return "UTC"; } })();

export const api = {
  // {account: {username} | null, learner}
  session: () => call("GET", "/auth/session"),
  signUp: (learner, username, password) => call("POST", "/auth/signup", { learner, username, password }),
  signIn: (username, password) => call("POST", "/auth/signin", { username, password }),
  signOut: () => call("POST", "/auth/signout"),
  changePassword: (current, next) => call("POST", "/auth/password", { current, next }),
  notifications: (id) => call("GET", `/academy/notifications?learner=${id}&tz=${encodeURIComponent(tz)}`),
  readNotifications: (id) => call("POST", "/academy/notifications/read", { learner: id }),
  // Today's three questions, with the module's translations.
  miniQuiz: async (id) => {
    const q = await call("GET", `/academy/miniquiz?learner=${id}&tz=${encodeURIComponent(tz)}`);
    await loadModule(String(q.number).padStart(2, "0"));
    return q;
  },
  finishMiniQuiz: (id, module, answers) => call("POST", "/academy/miniquiz", { learner: id, tz, module, answers }),
  course: () => call("GET", "/academy/course"),
  me: (id) => call("GET", `/academy/me?learner=${id}&tz=${encodeURIComponent(tz)}`),
  lesson: (id, lid) => call("GET", `/academy/lessons/${lid}?learner=${id}`),
  wrong: (id, lid) => call("POST", `/academy/lessons/${lid}/wrong`, { learner: id }),
  completeLesson: (id, lid, correct, total) => call("POST", `/academy/lessons/${lid}/complete`, { learner: id, tz, correct, total }),
  tutorStatus: (id) => call("GET", `/academy/tutor?learner=${id}&tz=${encodeURIComponent(tz)}`),
  practice: (id) => call("GET", `/practice?learner=${id}&tz=${encodeURIComponent(tz)}`),
  openChest: (id, mission) => call("POST", `/practice/missions/${mission}/chest`, { learner: id, tz }),
  practiceProgress: (id) => call("GET", `/practice/progress?learner=${id}&tz=${encodeURIComponent(tz)}`),
  practiceChallenge: (id, cid) => call("GET", `/practice/challenges/${cid}?learner=${id}`),
  practiceSubmissions: (id, cid) => call("GET", `/practice/challenges/${cid}/submissions?learner=${id}`),
  practiceRun: (id, cid, code, submit) => call("POST", `/practice/challenges/${cid}/${submit ? "submit" : "run"}`, { learner: id, tz, code }),
  pyCourse: (id) => call("GET", `/course?learner=${id}`),
  pyModule: (id, mid) => call("GET", `/course/modules/${mid}?learner=${id}`),
  pyLesson: (id, lid) => call("GET", `/course/lessons/${lid}?learner=${id}`),
  pyQuiz: (id, lid, correct, total, wrong) => call("POST", `/course/lessons/${lid}/quiz`, { learner: id, tz, correct, total, wrong }),
  pyWrong: (id, lid) => call("POST", `/course/lessons/${lid}/wrong`, { learner: id }),
  pyExamStart: (id, mid) => call("POST", `/course/modules/${mid}/exam`, { learner: id }),
  pyExamSubmit: (id, mid, session, answers) => call("POST", `/course/modules/${mid}/exam/submit`, { learner: id, tz, session, answers }),
  pyCertificate: (id, mid) => call("GET", `/course/modules/${mid}/certificate?learner=${id}`),
  // Warm-up questions from a course module; the same seed gives the same ones.
  quickQuiz: (mid, n, seed = "") => call("GET", `/course/modules/${mid}/quick?n=${n}&seed=${encodeURIComponent(seed)}`),
  xpLeaderboard: (id) => call("GET", `/academy/leaderboard?learner=${id}&tz=${encodeURIComponent(tz)}`),
  projects: (id) => call("GET", `/projects?learner=${id}&tz=${encodeURIComponent(tz)}`),
  // Skills, quiz results, weak spots, what to do next, and the latest XP.
  insights: (id) => call("GET", `/academy/insights?learner=${id}&tz=${encodeURIComponent(tz)}`),
  // For instructors and admins; the server checks the role each time.
  admin: {
    overview: (days) => call("GET", `/admin/overview?days=${days}&tz=${encodeURIComponent(tz)}`),
    submissions: (f) => call("GET", `/admin/submissions?${new URLSearchParams(f)}`),
    submission: (sid) => call("GET", `/admin/submissions/${sid}`),
    review: (sid, verdict, feedback) => call("PUT", `/admin/submissions/${sid}/review`, { verdict, feedback }),
    users: (f) => call("GET", `/admin/users?${new URLSearchParams(f)}`),
    patchUser: (name, patch) => call("PATCH", `/admin/users/${encodeURIComponent(name)}`, patch),
    announcements: () => call("GET", "/admin/announcements"),
    announce: (n) => call("POST", "/admin/announcements", n),
    unannounce: (nid) => call("DELETE", `/admin/announcements/${nid}`),
    log: () => call("GET", "/admin/log"),
    contentChoices: () => call("GET", "/admin/content"),
    contentList: (kind, f) => call("GET", `/admin/content/${kind}?${new URLSearchParams(f)}`),
    content: (kind, ref) => call("GET", `/admin/content/${kind}/${ref}`),
    contentVersion: (kind, ref, v) => call("GET", `/admin/content/${kind}/${ref}/versions/${v}`),
    saveContent: (kind, ref, body) => call("PUT", `/admin/content/${kind}/${ref}`, body), // {doc, publish, base}
    checkContent: (kind, ref, body) => call("POST", `/admin/content/${kind}/${ref}/check`, body),
    contentState: (kind, ref, state, base) => call("POST", `/admin/content/${kind}/${ref}/state`, { state, base }),
    translate: (texts) => call("PUT", "/admin/translations", { texts }),
  },
  roadmap: () => call("GET", "/roadmap"),
  stats: () => call("GET", "/stats"),
  learner: (id) => call("GET", `/learners/${id}`),
  settings: (id, patch) => call("PATCH", `/learners/${id}`, patch),
  setDone: (id, key, done) => call("PUT", `/learners/${id}/done/${key}`, { done }),
  reset: (id) => call("DELETE", `/learners/${id}/done`),
  challenges: () => call("GET", "/challenges"),
  challenge: (cid) => call("GET", `/challenges/${cid}`),
  solve: (id, cid, code) => call("POST", `/learners/${id}/solves/${cid}`, { code }),
  solutions: (cid, id) => call("GET", `/challenges/${cid}/solutions?learner=${id}`),
  vote: (cid, sid, id, up) => call("PUT", `/challenges/${cid}/solutions/${sid}/vote`, { learner: id, up }),
  leaderboard: (id) => call("GET", `/leaderboard?learner=${id}`),
};

// Asks the AI tutor and streams its reply. onEvent gets {text}, then
// {done, left} or {error, discard?, left}. Returns when the reply ends.
export function askTutor(id, lid, { exercise, attempt, messages }, onEvent, signal) {
  return streamChat(`/api/academy/lessons/${lid}/tutor`, { learner: id, tz, exercise, attempt, messages, lang }, onEvent, signal);
}

// The coding assistant on a practice challenge; same events as askTutor.
export function askCoach(id, cid, { code, messages }, onEvent, signal) {
  return streamChat(`/api/practice/challenges/${cid}/assistant`, { learner: id, tz, code, messages, lang }, onEvent, signal);
}

// Pip on the home page. mode is "ask", "homework" or "error"; same events as askTutor.
export function askStation(id, { mode, code = "", error = "", messages }, onEvent, signal) {
  return streamChat("/api/academy/assistant", { learner: id, tz, mode, code, error, messages, lang }, onEvent, signal);
}

async function streamChat(url, body, onEvent, signal) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
    signal,
  });
  if (!res.ok || !res.body) {
    const data = await res.json().catch(() => ({}));
    onEvent({ error: data.error || `The tutor couldn't answer (${res.status}).`, left: data.left });
    return;
  }
  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buf = "";
  for (;;) {
    const { value, done } = await reader.read();
    if (done) break;
    buf += decoder.decode(value, { stream: true });
    let cut;
    while ((cut = buf.indexOf("\n\n")) >= 0) {
      const line = buf.slice(0, cut).replace(/^data: /, "");
      buf = buf.slice(cut + 2);
      try { onEvent(JSON.parse(line)); } catch {}
    }
  }
}
