import { Suspense, lazy, useCallback, useEffect, useState } from "react";
import { api, becomeLearner, learnerId } from "./api.js";
import { Link, usePath } from "./router.jsx";
import Boundary from "./Boundary.jsx";
import LegacyApp from "./LegacyApp.jsx";
import Shell, { PageTabs } from "./academy/Shell.jsx";
import { Mascot } from "./academy/brand.jsx";
import { EmptyState, Skeleton, Toaster } from "./academy/kit.jsx";
import LearningPath from "./academy/LearningPath.jsx";
import { Settings } from "./academy/Pages.jsx";
import Profile from "./academy/Profile.jsx";
import Achievements from "./academy/Achievements.jsx";
import Community from "./academy/Community.jsx";
import Account, { SignInAgain } from "./academy/Account.jsx";
import Playground from "./academy/Playground.jsx";
import { ProjectsHome } from "./academy/Projects.jsx";
import { PracticeProgress } from "./academy/Practice.jsx";
import Challenge from "./academy/Challenge.jsx";
import { Certificate, CourseHome, ModulePage } from "./academy/Course.jsx";
import { CourseExam } from "./academy/CourseQuiz.jsx";

// The 3D home page brings its own libraries, so other pages load without them.
const Station = lazy(() => import("./station/Station.tsx"));
const MiniQuiz = lazy(() => import("./station/MiniQuiz.tsx"));
const MissionsPage = lazy(() => import("./practice/MissionsPage.tsx"));
const CoursesPage = lazy(() => import("./courses/CoursesPage.tsx"));
const AdminPage = lazy(() => import("./admin/AdminPage.tsx"));
const UnitMission = lazy(() => import("./mission/UnitMission.tsx"));
const CourseMission = lazy(() => import("./mission/CourseMission.tsx"));
const PipPage = lazy(() => import("./station/PipPage.tsx"));

const LEGACY = ["/roadmap", "/learn", "/challenges"];
const COURSES = [["/courses", "All courses"], ["/course", "Python course"], ["/roadmap", "AI roadmap"]];
const CODING = [["/practice", "Practice Missions"], ["/challenges", "Classic challenges"]];

export default function App() {
  const path = usePath();
  return <><Academy path={path} /><Toaster /></>;
}

function Academy({ path }) {
  const [id, setId] = useState(learnerId);
  const [account, setAccount] = useState(null); // {username} when signed in
  const [locked, setLocked] = useState(false); // this progress needs a sign-in
  const [course, setCourse] = useState(null);
  const [me, setMe] = useState(null);
  const [error, setError] = useState("");

  const refresh = useCallback(() => api.me(id).then(setMe), [id]);
  useEffect(() => {
    let live = true;
    (async () => {
      const s = await api.session();
      if (s.account) becomeLearner(s.learner);
      const now = learnerId();
      const [c, m] = await Promise.all([api.course(), api.me(now)]);
      if (live) { setId(now); setAccount(s.account); setCourse(c); setMe(m); }
    })().catch((e) => { if (live) { if (e.status === 401) setLocked(true); else setError(e.message); } });
    return () => { live = false; };
  }, []);
  // Signed out in another tab, or the session ran out.
  useEffect(() => {
    const out = () => setLocked(true);
    addEventListener("academy-signed-out", out);
    return () => removeEventListener("academy-signed-out", out);
  }, []);
  // Pick up XP earned in other tabs (for example the coding challenges).
  useEffect(() => {
    const onFocus = () => refresh().catch(() => {});
    window.addEventListener("focus", onFocus);
    return () => window.removeEventListener("focus", onFocus);
  }, [refresh]);

  if (locked) return <SignInAgain id={id} />;
  if (error || !course || !me) {
    return (
      <div className="academy grid min-h-screen place-items-center p-6 text-center">
        <div className="flex flex-col items-center gap-4">
          <Mascot size={140} mood={error ? "sleepy" : "happy"} />
          {error
            ? <><h1 className="text-2xl font-bold">Pip can't reach the server</h1>
                <p className="max-w-md font-normal text-mute">The site is open, but its server isn't answering. Wait a moment, then try again. ({error})</p>
                <button className="btn btn-primary" onClick={() => location.reload()}>Try again</button></>
            : <p className="text-lg font-semibold text-mute" role="status">Loading your academy…</p>}
        </div>
      </div>
    );
  }


  // Lessons take the whole screen, without the navigation.
  if (path.startsWith("/lesson/")) {
    const lessonId = decodeURIComponent(path.split("/")[2] || "");
    return <Whole><UnitMission key={lessonId} id={id} lessonId={lessonId} course={course} me={me} setMe={setMe} /></Whole>;
  }

  // So do the lessons and exams of the Python course.
  const seg = path.split("/").map(decodeURIComponent);
  if (path.startsWith("/course/lesson/")) return <Whole><CourseMission key={path} id={id} lid={seg[3]} me={me} setMe={setMe} /></Whole>;
  if (path.startsWith("/course/quiz/")) { // the quiz is part of its lesson now
    const to = `/course/lesson/${seg[3]}`;
    history.replaceState(null, "", `${to}#quiz`);
    return <Whole><CourseMission key={to} id={id} lid={seg[3]} me={me} setMe={setMe} /></Whole>;
  }
  if (path.startsWith("/course/exam/")) return <div className="academy"><CourseExam key={path} id={id} mid={seg[3]} setMe={setMe} /></div>;

  const props = { id, course, me, setMe, refresh, path, account };
  let page, panel = false;
  if (path === "/") page = <Boundary><Suspense fallback={<Skeleton>Loading your academy…</Skeleton>}><Station {...props} /></Suspense></Boundary>;
  else if (path === "/pip") page = <Boundary><Suspense fallback={<Skeleton />}><PipPage {...props} /></Suspense></Boundary>;
  else if (LEGACY.some((p) => path === p || path.startsWith(p + "/"))) page = <LegacyApp />;
  else if (path === "/path") page = <LearningPath {...props} />;
  else if (path === "/quiz") page = <Boundary><Suspense fallback={<Skeleton />}><MiniQuiz {...props} /></Suspense></Boundary>;
  else if (path === "/admin" || path.startsWith("/admin/")) page = <Boundary><Suspense fallback={<Skeleton />}><AdminPage {...props} /></Suspense></Boundary>;
  else if (path === "/account") page = <Account {...props} />;
  else if (path === "/playground") page = <Playground {...props} />;
  else if (path === "/projects") page = <ProjectsHome {...props} />;
  else if (path.startsWith("/projects/")) page = <Challenge key={path} {...props} units={course} cid={seg[2]} />;
  else if (path === "/practice") page = <Boundary><Suspense fallback={<Skeleton>Loading the missions…</Skeleton>}><MissionsPage {...props} /></Suspense></Boundary>;
  else if (path === "/practice/progress") page = <PracticeProgress {...props} />;
  else if (path.startsWith("/practice/c/")) {
    const cid = decodeURIComponent(path.split("/")[3] || "");
    page = <Challenge key={cid} {...props} cid={cid} />;
  }
  else if (path === "/courses") page = <Boundary><Suspense fallback={<Skeleton>Loading the courses…</Skeleton>}><CoursesPage {...props} /></Suspense></Boundary>;
  else if (path === "/course") { page = <CourseHome {...props} />; panel = true; }
  else if (path.startsWith("/course/m/")) page = <ModulePage key={path} {...props} mid={seg[3]} />;
  else if (path.startsWith("/course/task/")) { page = <Challenge key={path} {...props} cid={seg[3]} />; }
  else if (path.startsWith("/course/certificate/")) { page = <Certificate key={path} {...props} mid={seg[3]} />; }
  else if (path === "/community" || path === "/leaderboard") page = <Community {...props} />;
  else if (path === "/achievements") page = <Achievements {...props} />;
  else if (path === "/profile") page = <Profile {...props} />;
  else if (path === "/settings") page = <Settings {...props} />;
  else page = <NotFound />;

  if (COURSES.some(([to]) => to === path)) page = <><PageTabs items={COURSES} path={path} label="Courses" />{page}</>;
  if (CODING.some(([to]) => to === path)) page = <><PageTabs items={CODING} path={path} label="Coding challenges" />{page}</>;

  return <Shell path={path} me={me} id={id} account={account} panel={panel} roomy={["/", "/path", "/courses", "/practice"].includes(path)}>{page}</Shell>;
}

// A page without the menus around it.
const Whole = ({ children }) => <div className="academy"><Boundary><Suspense fallback={<div className="grid min-h-dvh place-items-center"><p className="text-lg font-semibold text-mute" role="status">Loading the mission…</p></div>}>{children}</Suspense></Boundary></div>;

function NotFound() {
  return (
    <div className="card">
      <EmptyState as="h1" mood="wow" title="There's no page here" action={<Link to="/" className="btn btn-primary">Go to the home page</Link>}>
        The address may be mistyped, or the page has moved. Search finds any lesson by its name.
      </EmptyState>
    </div>
  );
}
