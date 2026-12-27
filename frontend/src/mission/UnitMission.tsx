import { useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { CodeView, Rich } from "../academy/code.jsx";
import { Icon } from "../academy/icons.jsx";
import { Mascot } from "../academy/brand.jsx";
import { glide, toast } from "../academy/kit.jsx";
import { KIND, fmt } from "../academy/ui.jsx";
import { TutorPanel, describeAttempt } from "../academy/Tutor.jsx";
import { EnglishNote } from "../i18n/ui.jsx";
import type { Earned, Me, UnitCourse } from "../station/types";
import MissionFrame, { useStage, type Hearts, type Stage, type Tab } from "./MissionFrame";
import Briefing, { type Goal } from "./Briefing";
import { NoHearts, Rewards } from "./Rewards.jsx";
import { AnswerBench, QuestionPanel, QuizSide } from "./QuestionPanel";
import Workbench from "./Workbench";
import { forget, useRound, type Exercise } from "./useRound";
import { useHearts } from "./useHearts";

interface Lesson {
  id: string; kind: "lesson" | "challenge" | "checkpoint"; title: string; xp: number; review: boolean; hearts: Hearts;
  unit: { id: string; number: number; title: string; };
  objective: string; explain: string[]; example: string; exercises: Exercise[];
}
interface Props { id: string; lessonId: string; course: UnitCourse; me: Me; setMe: (m: Me) => void }

// ---------- /lesson/<id>: a lesson, coding challenge or checkpoint of the learning path ----------

export default function UnitMission(p: Props) {
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [error, setError] = useState<{ status?: number; message: string } | null>(null);
  const load = () => { setError(null); api.lesson(p.id, p.lessonId).then(setLesson).catch(setError); };
  useEffect(load, [p.id, p.lessonId]);
  if (error) return <Stopped error={error} onRetry={load} back="/path" label="Back to the learning path" />;
  if (!lesson) return <div className="grid min-h-dvh place-items-center"><p className="text-lg font-semibold text-mute" role="status">Loading the mission…</p></div>;
  return <Mission {...p} lesson={lesson} />;
}

export function Stopped({ error, onRetry, back, label }: { error: { status?: number; message: string }; onRetry: () => void; back: string; label: string }) {
  const locked = error.status === 403;
  return (
    <div className="flex min-h-dvh flex-col items-center justify-center gap-4 p-6 text-center">
      <Mascot size={120} mood="sleepy" />
      <h1 className="text-2xl font-bold">{locked ? "This mission is still locked" : error.status === 404 ? "There's no mission at this address" : "The mission didn't load"}</h1>
      <p className="max-w-md text-mute">{error.message}</p>
      <div className="flex flex-wrap justify-center gap-2">
        <Link to={back} className="btn btn-primary">{label}</Link>
        {!locked && error.status !== 404 && <button type="button" className="btn btn-white" onClick={onRetry}>Try again</button>}
      </div>
    </div>
  );
}

const HANDS_ON = ["blanks", "arrange", "write"]; // practice; the other types ask what you know

function Mission({ id, course, me, setMe, lesson }: Props & { lesson: Lesson }) {
  const all = lesson.exercises.map((ex, i) => ({ i, ex }));
  // Practice builds code and the quiz asks questions. A checkpoint is one long quiz.
  const hands = lesson.kind === "checkpoint" ? [] : all.filter((q) => HANDS_ON.includes(q.ex.type));
  const asks = all.filter((q) => !hands.includes(q));
  const free = lesson.review;
  const { hearts, onWrong, out } = useHearts(lesson.hearts, free, () => api.wrong(id, lesson.id), () => api.lesson(id, lesson.id));
  const key = (part: string) => (free ? "" : `academy-mission:${id}:${lesson.id}:${part}`);
  const practice = useRound(hands, { key: key("practice"), onWrong });
  const quiz = useRound(asks, { key: key("quiz"), onWrong });
  const stages: Stage[] = ["learn", ...(hands.length ? ["practice" as const] : []), ...(asks.length ? ["quiz" as const] : [])];
  const [stage, , go] = useStage(stages);

  const [code, setCode] = useState(lesson.example);
  const [ran, setRan] = useState(false);
  const [read, setRead] = useState(false);
  useEffect(() => { if (stage !== "learn") setRead(true); }, [stage]);
  const [pip, setPip] = useState(false);
  const [result, setResult] = useState<{ earned: Earned; summary: Me; correct: number; seconds: number } | null>(null);
  const [shown, setShown] = useState(false); // the rewards are on screen
  const [saving, setSaving] = useState("");
  const started = useRef(Date.now());
  const editor = useRef<HTMLDivElement>(null);

  // Around this mission: its world, and the steps before and after it.
  const stageOf = course.stages.find((s) => s.units.includes(lesson.unit.id));
  const units = stageOf ? course.units.filter((u) => stageOf.units.includes(u.id)) : course.units.filter((u) => u.id === lesson.unit.id);
  const steps = course.units.flatMap((u) => u.lessons), at = steps.findIndex((l) => l.id === lesson.id);
  const finished = new Set(me.completed), can = new Set(me.open);
  const step = (l?: (typeof steps)[number]) => l && { to: `/lesson/${l.id}`, title: l.title, locked: !finished.has(l.id) && !can.has(l.id) };
  const prev = step(steps[at - 1]), next = step(steps[at + 1]);
  const completed = finished.has(lesson.id);
  const worldSteps = units.flatMap((u) => u.lessons);

  const right = practice.done + quiz.done, total = all.length, ready = right === total;
  const correct = Object.values({ ...practice.first, ...quiz.first }).filter(Boolean).length;

  async function complete() {
    if (saving === "busy") return;
    if (!ready) {
      const part = practice.finished ? quiz : practice, to = practice.finished ? "quiz" : "practice", left = part.total - part.done;
      go(to);
      toast(to === "quiz" ? `First answer the quiz: ${left} to go` : `First finish the practice: ${left} to go`, "blue");
      return;
    }
    setSaving("busy");
    try {
      const r = await api.completeLesson(id, lesson.id, correct, total);
      forget(key("practice")); forget(key("quiz"));
      setMe(r.summary);
      setResult({ ...r, correct, seconds: Math.round((Date.now() - started.current) / 1000) });
      setShown(true); setSaving("");
    } catch (e) { setSaving((e as Error).message); }
  }
  // The last right answer finishes the mission.
  const wasReady = useRef(ready);
  useEffect(() => { if (ready && !wasReady.current && !result) complete(); wasReady.current = ready; }, [ready]);
  // Practice done: on to the quiz.
  const wasPractised = useRef(practice.finished);
  useEffect(() => { if (practice.finished && !wasPractised.current && !quiz.finished) go("quiz"); wasPractised.current = practice.finished; }, [practice.finished]);

  const round = stage === "practice" ? practice : quiz;
  const writing = stage !== "learn" && !out && round.item?.ex.type === "write";
  const tabs: Tab[] = stages.map((s) => s === "learn" ? { id: s, label: "Learn", icon: "book", done: right > 0 || completed }
    : s === "practice" ? { id: s, label: "Practice", icon: "code", done: practice.finished, note: `${practice.done}/${practice.total}` }
    : { id: s, label: "Quiz", icon: "help", done: quiz.finished, note: `${quiz.done}/${quiz.total}` });
  const goals: Goal[] = [
    { text: "Read the explanation", done: read || right > 0 || completed },
    ...(lesson.example ? [{ text: "Run the example in the editor", done: ran || completed, go: () => editor.current?.scrollIntoView({ behavior: glide(), block: "nearest" }) }] : []),
    ...(hands.length ? [{ text: hands.length === 1 ? "Finish 1 practice task" : `Finish ${hands.length} practice tasks`, done: practice.finished || completed, go: () => go("practice") }] : []),
    ...(asks.length ? [{ text: `Answer ${asks.length} quiz questions`, done: quiz.finished || completed, go: () => go("quiz") }] : []),
  ];

  let body, work;
  if (shown && result) {
    body = <Rewards lesson={lesson} result={result} total={total} next={next} onReview={() => { setShown(false); go("learn"); }} />;
  } else if (saving) {
    body = saving === "busy" ? <p className="m-auto text-lg font-semibold text-mute" role="status">Saving your progress…</p> : (
      <div className="m-auto flex flex-col items-center gap-4 text-center" role="alert">
        <h1 className="text-2xl font-bold">Your answers are in, but saving failed</h1><p className="max-w-md text-mute">{saving}</p>
        <button type="button" className="btn btn-primary" onClick={complete}>Try again</button>
      </div>
    );
  } else if (stage === "learn") {
    body = (
      <>
        <Briefing world={stageOf?.id ?? "foundations"} icon={KIND[lesson.kind].icon === "star" ? stageOf?.icon ?? "book" : KIND[lesson.kind].icon} where={`Unit ${lesson.unit.number}: ${lesson.unit.title}`}
          title={lesson.title} text={lesson.kind === "checkpoint" ? lesson.explain[0] : lesson.objective} goals={lesson.kind === "checkpoint" ? goals.slice(1) : goals}
          rewards={[{ icon: "bolt", text: free ? "XP for right answers" : `Up to ${fmt(lesson.xp + 5 * total)} XP` },
            ...(free ? [{ icon: "heart", text: "One heart back" }] : next?.locked ? [{ icon: "lock", text: `Opens: ${next.title}` }] : [])]}
          note={free && <p className="mt-3 text-[15px] text-[#8EF3FF]">You've finished this mission. Practise it as often as you like.</p>} />
        {lesson.kind !== "checkpoint" && <>
          <EnglishNote text={lesson.explain[0]} className="mb-4" />
          <Rich text={lesson.explain.join("\n\n")} className="text-[17px] leading-relaxed" />
        </>}
        {lesson.example && (
          <section className="mt-7" aria-labelledby="example-h">
            <h2 id="example-h" className="mb-2 text-xl">Example</h2>
            <CodeView code={lesson.example} numbers />
            <p className="mt-3 text-mute">It's in the editor too. Run it, change a line, or watch it step by step.</p>
          </section>
        )}
        <button type="button" className="btn btn-primary mt-8 self-start" onClick={() => go(stages[1])}>
          {stages[1] === "practice" ? "Start the practice" : "Start the quiz"} <Icon name="chevron" size={18} strokeWidth={2.6} />
        </button>
      </>
    );
    if (lesson.example) work = <div ref={editor}><Workbench code={code} start={lesson.example} onCode={setCode} onRan={() => setRan(true)} label="Try it yourself" /></div>;
  } else if (out && !round.feedback) {
    body = <NoHearts hearts={hearts} canPractise={me.completed.length > 0} />;
  } else if (!round.item) {
    const other = stage === "practice" ? quiz : practice, to = stage === "practice" ? "quiz" : "practice";
    body = (
      <div className="m-auto flex flex-col items-center gap-4 text-center">
        <Mascot size={120} mood="happy" />
        <h1 className="text-2xl font-bold">{stage === "practice" ? "Practice finished" : "Quiz finished"}</h1>
        {!other.finished && <button type="button" className="btn btn-primary" onClick={() => go(to)}>{to === "quiz" ? "Go to the quiz" : "Go to the practice"}</button>}
        {other.finished && !completed && <button type="button" className="btn btn-primary" onClick={complete}>Complete mission</button>}
      </div>
    );
  } else {
    body = <QuestionPanel round={round} quiet={pip} recap={writing && lesson.explain.join("\n\n")} />;
    work = writing ? <AnswerBench key={round.item.i} round={round} />
      : stage === "practice" ? lesson.example && <Workbench code={code} start={lesson.example} onCode={setCode} label="Try it yourself" />
      : <div className="mission-aside"><QuizSide round={quiz} hearts={hearts} free={free} rule="Questions you miss come back at the end." /></div>;
  }

  return (
    <>
      <MissionFrame back={{ to: `/path#${lesson.unit.id}`, label: "Back to the learning path" }} where={stageOf ? `${stageOf.title}, unit ${lesson.unit.number}` : lesson.unit.title} title={lesson.title}
        progress={{ done: completed && !right ? total : right, total }} me={me} hearts={hearts} free={free} onPip={() => setPip(true)}
        curriculum={{ title: stageOf?.title ?? lesson.unit.title, to: `/path#${lesson.unit.id}`, done: worldSteps.filter((l) => finished.has(l.id)).length, total: worldSteps.length,
          groups: units.map((u) => ({ id: u.id, title: `${u.number}. ${u.title}`, open: u.id === lesson.unit.id, done: u.lessons.filter((l) => finished.has(l.id)).length,
            items: u.lessons.map((l) => ({ id: l.id, title: l.title, to: `/lesson/${l.id}`, icon: KIND[l.kind].icon, done: finished.has(l.id), note: l.kind === "lesson" ? undefined : KIND[l.kind].label,
              state: l.id === lesson.id ? "here" as const : finished.has(l.id) ? "done" as const : can.has(l.id) ? "open" as const : "locked" as const })) })) }}
        tabs={tabs} stage={stage} onStage={(s) => { setShown(false); go(s); }} prev={prev && !prev.locked ? prev : undefined} next={next}
        completed={completed} onComplete={complete} work={work || undefined}>
        {body}
      </MissionFrame>
      {pip && (
        <TutorPanel id={id} lessonId={lesson.id} exercise={stage === "learn" || !round.item ? -1 : round.item.i}
          attempt={() => (stage === "learn" || !round.item ? "" : describeAttempt(round.item.ex, round.value, round.feedback))}
          wrong={!!round.feedback && !round.feedback.ok} onClose={() => setPip(false)} />
      )}
    </>
  );
}
