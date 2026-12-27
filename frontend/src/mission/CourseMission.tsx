import { Suspense, lazy, useCallback, useEffect, useRef, useState } from "react";
import { api, askCoach, askStation } from "../api.js";
import { HighlightEditor, inline } from "../academy/code.jsx";
import { Icon } from "../academy/icons.jsx";
import { Mascot } from "../academy/brand.jsx";
import { Confirm, Notice, glide, toast } from "../academy/kit.jsx";
import { TaskRow, moduleTint } from "../academy/Course.jsx";
import { COACH_IDEAS, Hints, Problem, Result, Running } from "../academy/Challenge.jsx";
import { reviseTopics } from "../academy/CourseQuiz.jsx";
import { DifficultyBadge, StatusIcon } from "../academy/Practice.jsx";
import { ChatPanel } from "../academy/Tutor.jsx";
import { useChallenge } from "../academy/useChallenge.js";
import type { ChatEvent, ChatMessage, Me } from "../station/types";
import MissionFrame, { useStage, type Hearts, type Stage, type Tab } from "./MissionFrame";
import Briefing, { type Goal } from "./Briefing";
import { NoHearts } from "./Rewards.jsx";
import { AnswerBench, QuestionPanel, QuizSide } from "./QuestionPanel";
import QuizResult from "./QuizResult.jsx";
import Reading from "./Reading.jsx";
import { Stopped } from "./UnitMission";
import Workbench from "./Workbench";
import { forget, useRound, type Exercise } from "./useRound";
import { useHearts } from "./useHearts";

// The reward notice comes with styles and pictures of its own.
const XPNotification = lazy(() => import("../practice/notice"));

interface Ref { id: string; number: number; title: string }
interface Task { id: string; title: string; kind: string; status?: string; xp: number; difficulty: string; levelLabel?: string }
interface Example { title: string; code: string; stdin?: string }
interface QuizQuestion extends Exercise { id: string; topic: string }
interface Data {
  lesson: { id: string; number: number; title: string; minutes: number; objectives: string[]; intro: string; examples: Example[]; quiz: QuizQuestion[] };
  module: { id: string; number: number; title: string };
  state: { quizPassed: boolean; quiz?: { best: number }; solved: number; tasks: number; practical: boolean; challenge: boolean; mastered: boolean };
  tasks: Task[]; challenge: Task[]; prev?: Ref; next?: Ref; nextUnlocked: boolean; hearts: Hearts; runner: boolean;
}
interface Module { module: { lessons: Ref[] }; lessons: Record<string, { unlocked: boolean; quizPassed: boolean }>; state: { assessments: boolean; completed: boolean } }
interface Props { id: string; lid: string; me: Me; setMe: (m: Me) => void }

const LEVELS = [["easy", "Easy", "10 XP each"], ["intermediate", "Intermediate", "20 XP each"], ["advanced", "Advanced", "30 XP each"],
  ["debugging", "Debugging", "20 XP each"], ["real-world", "Real-world", "30 XP"]];
const STAGES: Stage[] = ["learn", "practice", "quiz"];

// ---------- /course/lesson/<id>: a lesson of the Python course ----------

export default function CourseMission(p: Props) {
  const [data, setData] = useState<Data | null>(null);
  const [mod, setMod] = useState<Module | null>(null);
  const [error, setError] = useState<{ status?: number; message: string } | null>(null);
  const [attempt, setAttempt] = useState(0); // a new one starts the quiz over
  const at = useStage(STAGES);
  // Also after a quiz or a task, to show what it changed.
  const load = useCallback(() => {
    setError(null);
    return Promise.all([api.pyLesson(p.id, p.lid), api.pyModule(p.id, p.lid.split("-l")[0])]).then(([d, m]) => { setData(d); setMod(m); }).catch(setError);
  }, [p.id, p.lid]);
  useEffect(() => { load(); }, [load]);
  if (error && !data) return <Stopped error={error} onRetry={load} back={error.status === 403 ? `/course/m/${p.lid.split("-l")[0]}` : "/course"} label={error.status === 403 ? "Back to the module" : "Back to the course"} />;
  if (!data || !mod) return <div className="grid min-h-dvh place-items-center"><p className="text-lg font-semibold text-mute" role="status">Loading the mission…</p></div>;
  const revise = at[0] === "quiz" && at[1] === "revise";
  return <Mission key={`${attempt}-${revise}`} {...p} data={data} mod={mod} at={at} revise={revise} reload={load} onAgain={() => { setAttempt(attempt + 1); if (revise) at[2]("quiz"); }} />;
}

interface MissionProps extends Props { data: Data; mod: Module; at: ReturnType<typeof useStage>; revise: boolean; reload: () => Promise<void>; onAgain: () => void }

function Mission({ id, lid, me, setMe, data, mod, at: [stage, rest, go], revise, reload, onAgain }: MissionProps) {
  const L = data.lesson, m = data.module, st = data.state, passed = st.quizPassed;
  // Decided when the quiz starts: passing it now doesn't change this round.
  const [free] = useState(revise || passed);
  const [questions] = useState(() => {
    const topics: string[] = revise ? reviseTopics(lid) : [], picked = L.quiz.filter((q) => topics.includes(q.topic));
    return (picked.length ? picked : L.quiz).map((ex, i) => ({ i, ex }));
  });
  const key = free ? "" : `academy-mission:${id}:${lid}:quiz`;
  const { hearts, onWrong, out } = useHearts(data.hearts, free, () => api.pyWrong(id, lid), () => api.pyLesson(id, lid));
  const quiz = useRound(questions, { key, onWrong });
  const first = L.examples[0];
  const [open, setOpen] = useState<Example>(first), [code, setCode] = useState(first.code.trimEnd());
  const [ran, setRan] = useState(false);
  const [pip, setPip] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [saving, setSaving] = useState("");
  const bench = useRef<HTMLDivElement>(null);
  const all = [...data.tasks, ...data.challenge], task = stage === "practice" ? all.find((x) => x.id === rest) : undefined;

  async function finish() {
    const right = Object.values(quiz.first).filter(Boolean).length;
    if (revise) { setResult({ revise: true, correct: right }); return; }
    setSaving("busy");
    try {
      const missed = Object.entries(quiz.first).filter(([, ok]) => !ok).map(([i]) => L.quiz[Number(i)].id);
      const r = await api.pyQuiz(id, lid, right, quiz.total, missed);
      if (key) forget(key);
      if (r.summary) setMe(r.summary);
      setResult({ ...r, correct: right }); setSaving("");
      reload();
    } catch (e) { setSaving((e as Error).message); }
  }
  // The last right answer hands the quiz in; so does opening one that was left there.
  const handed = useRef(false);
  useEffect(() => { if (stage === "quiz" && quiz.finished && !handed.current) { handed.current = true; finish(); } }, [stage, quiz.finished]);

  function openExample(e: Example) {
    setOpen(e); setCode(e.code.trimEnd());
    requestAnimationFrame(() => bench.current?.scrollIntoView({ behavior: glide(), block: "start" }));
    toast("The example is in the editor", "blue");
  }
  function complete() {
    go("quiz");
    if (result) onAgain(); // not passed: a new try
    toast("Pass the quiz to complete this mission", "blue");
  }

  const tabs: Tab[] = [
    { id: "learn", label: "Learn", icon: "book", done: passed },
    { id: "practice", label: "Practice", icon: "code", done: st.practical, note: `${st.solved}/${st.tasks}` },
    { id: "quiz", label: "Quiz", icon: "help", done: passed, note: st.quiz ? `${Math.round(st.quiz.best)}%` : undefined },
  ];
  const goals: Goal[] = [
    { text: "Read the lesson and run an example", done: ran || passed },
    { text: `Pass the quiz: ${L.quiz.length} questions, 80% to pass`, done: passed, go: () => go("quiz") },
    { text: `Solve 80% of the ${st.tasks} coding exercises`, done: st.practical, go: () => go("practice") },
    ...(data.challenge.length ? [{ text: "Solve the challenge", done: st.challenge, go: () => go("practice", data.challenge[0].id) }] : []),
  ];
  const lessons = mod.module.lessons, passedCount = lessons.filter((l) => mod.lessons[l.id]?.quizPassed).length;

  let body, work;
  if (stage === "learn") {
    body = (
      <>
        <Briefing world="foundations" icon="book" tint={moduleTint(m.number).hex} where={`Module ${m.number}, lesson ${L.number}`} title={L.title} text={`About ${L.minutes} minutes`} goals={goals}
          rewards={[{ icon: "bolt", text: passed ? "XP for new right answers" : `Quiz: up to ${10 + 5 * L.quiz.length} XP` }, { icon: "code", text: "Exercises: 10 to 30 XP each" }, ...(data.next && !passed ? [{ icon: "lock", text: `Opens: ${data.next.title}` }] : [])]}
          note={st.mastered && <p className="mt-3 flex items-center gap-2 text-[15px] text-[#FFD98A]"><Icon name="crown" size={18} /> Mastered</p>} />
        <section className="mb-6" aria-labelledby="aims-h">
          <h2 id="aims-h" className="mb-2 text-xl">What you'll learn</h2>
          <ul className="flex list-disc flex-col gap-1 pl-5 marker:text-green">{L.objectives.map((o, i) => <li key={i}>{inline(o)}</li>)}</ul>
        </section>
        <Reading lesson={L} onOpen={openExample} />
        <div className="mt-8 flex flex-wrap gap-2">
          <button type="button" className="btn btn-primary" onClick={() => go("quiz")}>{passed ? "Practise the quiz" : "Take the quiz"}</button>
          <button type="button" className="btn btn-white" onClick={() => go("practice")}>Do the coding exercises</button>
        </div>
      </>
    );
    work = <div ref={bench} className="scroll-mt-4"><Workbench key={open.title} code={code} start={open.code.trimEnd()} stdin={open.stdin} onCode={setCode} onRan={() => setRan(true)} label="Try it yourself" /></div>;
  } else if (stage === "practice") {
    if (task) return <TaskMission key={task.id} {...{ id, lid, me, setMe, task, reload, frame: frame() }} onList={() => go("practice")} />;
    body = (
      <>
        <h1 className="text-2xl">Coding exercises</h1>
        <p className="mt-1 mb-5 text-mute">{`${st.solved} of ${st.tasks} solved. Solve 80% of them, plus the challenge, to master this lesson.`}</p>
        <div className="flex flex-col gap-5">
          {LEVELS.map(([k, label, xp]) => {
            const items = data.tasks.filter((x) => x.kind === k);
            return items.length > 0 && <section key={k} aria-label={label}><h2 className="eyebrow mb-1.5">{label}, {xp}</h2><ul className="flex flex-col gap-2">{items.map((x) => <TaskRow key={x.id} t={x} to={`/course/lesson/${lid}#practice/${x.id}`} />)}</ul></section>;
          })}
          {data.challenge.length > 0 && <section aria-labelledby="ch-h"><h2 id="ch-h" className="eyebrow mb-1.5">Challenge</h2><ul>{data.challenge.map((x) => <TaskRow key={x.id} t={x} to={`/course/lesson/${lid}#practice/${x.id}`} />)}</ul></section>}
        </div>
      </>
    );
    work = <Workbench key={open.title} code={code} start={open.code.trimEnd()} stdin={open.stdin} onCode={setCode} label="Try it yourself" />;
  } else if (result) {
    body = <QuizResult result={result} total={quiz.total} lid={lid} onAgain={onAgain} onStage={(s) => go(s)} />;
  } else if (quiz.finished) {
    body = saving && saving !== "busy" ? (
      <div className="m-auto flex flex-col items-center gap-4 text-center" role="alert">
        <h1 className="text-2xl font-bold">Your answers are in, but saving failed</h1><p className="max-w-md text-mute">{saving}</p>
        <button type="button" className="btn btn-primary" onClick={finish}>Try again</button>
      </div>
    ) : <div className="m-auto flex flex-col items-center gap-4"><Mascot size={110} /><p className="text-lg font-semibold text-mute" role="status">Saving…</p></div>;
  } else if (out && !quiz.feedback) {
    body = <NoHearts hearts={hearts} canPractise={me.completed.length > 0} />;
  } else {
    body = <QuestionPanel round={quiz} />;
    work = quiz.item?.ex.type === "write" ? <AnswerBench key={quiz.item.i} round={quiz} />
      : <div className="mission-aside"><QuizSide round={quiz} hearts={hearts} free={free} rule={revise ? "Only the topics you missed. Nothing is saved." : "Get 80% right the first time to pass. Questions you miss come back at the end."} /></div>;
  }

  function frame() {
    return {
      back: { to: `/course/m/${m.id}`, label: "Back to the module" }, where: `Module ${m.number}: ${m.title}`, title: L.title,
      progress: stage === "quiz" && !result ? { done: quiz.done, total: quiz.total } : { done: [passed, st.practical, st.challenge].filter(Boolean).length, total: 3 },
      me, hearts, free: free || passed, stage, onStage: (s: Stage) => go(s), tabs, completed: passed, onComplete: complete,
      curriculum: { title: `Module ${m.number}: ${m.title}`, to: `/course/m/${m.id}`, done: passedCount, total: lessons.length, groups: [
        { id: "lessons", title: "Lessons", done: passedCount, open: true, items: lessons.map((l) => ({ id: l.id, title: l.title, to: `/course/lesson/${l.id}`, icon: "book", done: !!mod.lessons[l.id]?.quizPassed,
          state: l.id === lid ? "here" as const : mod.lessons[l.id]?.quizPassed ? "done" as const : mod.lessons[l.id]?.unlocked ? "open" as const : "locked" as const })) },
        { id: "end", title: "Finish the module", done: mod.state.completed ? 1 : 0, open: true, items: [{ id: "end", title: "Exam, practical test and project", to: `/course/m/${m.id}`, icon: "flag",
          state: mod.state.completed ? "done" as const : mod.state.assessments ? "open" as const : "locked" as const }] },
      ] },
      prev: data.prev && { to: `/course/lesson/${data.prev.id}`, title: data.prev.title },
      next: data.next ? { to: `/course/lesson/${data.next.id}`, title: data.next.title, locked: !data.nextUnlocked } : { to: `/course/m/${m.id}`, title: "Exam, practical test and project", locked: !mod.state.assessments },
    };
  }
  return (
    <>
      <MissionFrame {...frame()} work={work} onPip={stage === "quiz" ? undefined : () => setPip(true)}>{body}</MissionFrame>
      {pip && (
        <ChatPanel id={id} topic={lid} title="Ask Pip" subtitle="About this lesson" onClose={() => setPip(false)}
          ideas={["Explain this lesson in simple words", "Show me another example", "Explain my code line by line"]}
          greeting="Hi! I'm Pip. Ask me about this lesson, or about the code in the editor." placeholder="Ask about this lesson…"
          ask={(messages: ChatMessage[], onEvent: (e: ChatEvent) => void, signal: AbortSignal) => askStation(id, { mode: "ask", code, messages: withLesson(messages, L.title) }, onEvent, signal)} />
      )}
    </>
  );
}

// Pip isn't told which page is open, so the first question names the lesson.
const withLesson = (messages: ChatMessage[], title: string) => messages.map((x, i) => (i === 0 ? { ...x, text: `(I'm reading the lesson "${title}".) ${x.text}` } : x));

// One coding exercise, opened inside its lesson and checked by the sandbox.
function TaskMission({ id, lid, me, setMe, task, reload, frame, onList }: { id: string; lid: string; me: Me; setMe: (m: Me) => void; task: Task; reload: () => Promise<void>; frame: any; onList: () => void }) {
  const t = useChallenge(id, task.id, setMe, (r: any) => { if (r.practice?.solvedNow) reload(); }) as any; // from a .js file
  const [pip, setPip] = useState(false), [ask, setAsk] = useState(false);
  const c = t.data?.challenge, solved = t.data?.status?.status === "solved";
  const siblings = t.data?.siblings ?? [], next = siblings[siblings.findIndex((s: Task) => s.id === task.id) + 1];
  const work = c && (
    <div className="flex flex-col gap-3">
      <div className="flex items-center gap-2"><h2 className="mr-auto text-[17px]">Your solution</h2><button type="button" className="btn btn-ghost min-h-10 px-3 text-sm" onClick={() => setAsk(true)}>Reset code</button></div>
      <HighlightEditor value={t.code} onChange={t.setCode} onRun={() => t.run(false)} onSubmit={() => t.run(true)} label={`Code for ${c.title}`} minLines={12} />
      <div className="flex flex-wrap items-center gap-2">
        <button type="button" className="btn btn-white" onClick={() => t.run(false)} disabled={!!t.busy || !t.data.runner}><Icon name="play" size={18} /> {t.busy === "run" ? "Running…" : "Run code"}</button>
        <button type="button" className="btn btn-primary" onClick={() => t.run(true)} disabled={!!t.busy || !t.data.runner}>{t.busy === "submit" ? "Checking…" : "Submit solution"}</button>
      </div>
      {!t.data.runner && <Notice tone="orange" role="alert">Code can't run right now: the code runner is offline on this server. Your code is saved in this browser.</Notice>}
      <div ref={t.resultRef} aria-live="polite">
        {t.busy && <Running submit={t.busy === "submit"} />}
        {!t.busy && t.result && <Result r={t.result} c={c} next={next} base={`/course/lesson/${lid}#practice/`} course={t.data.course} />}
      </div>
    </div>
  );
  return (
    <>
      <MissionFrame {...frame} work={work || undefined} onPip={() => setPip(true)}>
        <button type="button" className="link mb-3 flex min-h-10 items-center gap-1.5 self-start" onClick={onList}><Icon name="back" size={18} /> All exercises</button>
        <div className="mb-4 flex flex-wrap items-center gap-x-3 gap-y-1">
          {(solved || t.data?.status) && <StatusIcon status={solved ? "solved" : "attempted"} size={24} />}
          <h1 className="text-2xl">{task.title}</h1><DifficultyBadge d={task.difficulty as "easy"} />{task.xp > 0 && <span className="text-yellow-ink">+{task.xp} XP</span>}
        </div>
        {t.error && <Notice tone="red" role="alert">{(t.error as Error).message}</Notice>}
        {!c && !t.error && <p className="text-mute" role="status">Loading the exercise…</p>}
        {c && <Problem c={c} />}
        {c?.hints?.length > 0 && <section className="mt-6" aria-labelledby="hints-h"><h2 id="hints-h" className="mb-2 text-[17px]">Hints</h2><Hints list={c.hints} open={t.hints} onOpen={t.setHints} onCoach={() => setPip(true)} /></section>}
      </MissionFrame>
      {t.reward?.me && <Suspense fallback={null}><XPNotification reward={t.reward} onClose={() => t.setReward(null)} /></Suspense>}
      {ask && <Confirm title="Reset your code?" stay="Keep my code" go="Reset code" onStay={() => setAsk(false)} onGo={() => { t.reset(); setAsk(false); toast("Code reset"); }}>Your changes will be replaced by the starter code.</Confirm>}
      {pip && (
        <ChatPanel id={id} topic={task.id} ideas={COACH_IDEAS} onClose={() => setPip(false)} subtitle={solved ? "You solved it, so full solutions are OK" : "Hints, not answers"}
          greeting={solved ? "Nice work solving it! I can review your code, explain its complexity, or show a cleaner version." : "Hi! I'm Pip. I've read the challenge and your code. I won't write it for you, but I'll help you get there."}
          placeholder="Ask about this challenge or your code…"
          ask={(messages: ChatMessage[], onEvent: (e: ChatEvent) => void, signal: AbortSignal) => askCoach(id, task.id, { code: t.code, messages }, onEvent, signal)} />
      )}
    </>
  );
}
