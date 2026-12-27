// What can be edited, and the form for each kind. Fields.tsx draws the forms;
// the server (content.go) checks everything again.

export type Obj = Record<string, any>;
export interface Option { id: string; title: string; group?: string }
export interface Choices { topics: Option[]; kinds: Option[]; courses: Option[]; units: Option[]; steps: Option[]; metrics: Option[]; runner: boolean }
export interface FormState { isNew: boolean; id: string; choices: Choices; root: Obj }

export type FieldType =
  | "text" | "long" | "number" | "check" | "pick" | "many" | "icon" | "colour" // one value
  | "mono" | "code" // code: in a small box, or in the big editor
  | "lines" | "monolines" | "steps" // lists of text; steps is the order of a unit
  | "group" | "object" // a list of objects, or one
  | "options" | "whichline" | "pairs" | "table"; // parts of questions

export interface FieldDef {
  k: string; label: string; t: FieldType; help?: string;
  options?: (f: FormState) => Option[];
  of?: FieldDef[]; one?: string; blank?: () => Obj; name?: (x: Obj) => string;
  show?: (x: Obj, f: FormState) => boolean;
  plain?: boolean; // not shown to learners, so it isn't translated
  optional?: boolean; // leave it out when it is empty
}
export interface Section { title: string; help?: string; fields: FieldDef[] }
export interface Kind { id: string; one: string; many: string; about: string; create?: string; view?: (id: string) => string; blank: () => Obj; sections: Section[] }

const fixed = (o: [string, string][]) => () => o.map(([id, title]) => ({ id, title }));
const LEVELS = fixed([["easy", "Easy"], ["medium", "Medium"], ["hard", "Hard"]]);

const title: FieldDef = { k: "title", label: "Title", t: "text" };
const RICH = "Use `code`, **bold**, and an empty line for a new paragraph.";

const EXERCISES: [string, string][] = [
  ["choice", "Choose the answer"], ["output", "What does it print?"], ["blanks", "Fill in the gaps"], ["arrange", "Put the lines in order"], ["error", "Find the mistake"], ["match", "Match the pairs"], ["write", "Write code"],
];
const is = (...types: string[]) => (x: Obj) => types.includes(x.type);

export function newExercise(type: string): Obj {
  const base = { type, prompt: "", explain: "" };
  if (type === "choice") return { ...base, options: ["", ""], answer: 0 };
  if (type === "output") return { ...base, code: "", options: ["", ""], answer: 0 };
  if (type === "blanks") return { ...base, code: "", bank: [], answers: [""] };
  if (type === "arrange") return { ...base, lines: ["", ""] };
  if (type === "error") return { ...base, code: "", answer: 0 };
  if (type === "match") return { ...base, pairs: [["", ""], ["", ""], ["", ""]] };
  return { ...base, starter: "", tests: "", solution: "", hint: "" };
}

const exercise = (course: boolean): FieldDef[] => [
  { k: "type", label: "Type", t: "pick", options: fixed(EXERCISES) },
  { k: "prompt", label: "Question", t: "long" },
  { k: "code", label: "Code", t: "mono", show: is("choice", "output", "blanks", "error"), optional: true, help: "For gaps, write ___ in each place." },
  { k: "options", label: "Answers", t: "options", show: is("choice", "output"), help: "Mark the right one." },
  { k: "answers", label: "What goes in the gaps, in order", t: "monolines", show: is("blanks") },
  { k: "bank", label: "Words to choose from", t: "monolines", show: is("blanks"), help: "The right ones and some wrong ones." },
  { k: "lines", label: "Lines, in the right order", t: "monolines", show: is("arrange") },
  { k: "distractors", label: "Lines that don't belong", t: "monolines", show: is("arrange"), optional: true },
  { k: "expect", label: "What the finished code prints", t: "mono", show: is("blanks", "arrange"), optional: true, help: "The sandbox compares it before publishing." },
  { k: "answer", label: "Line with the mistake", t: "whichline", show: is("error") },
  { k: "raises", label: "Error it causes", t: "text", plain: true, show: is("error"), optional: true, help: "For example NameError. Leave it empty if the code runs but gives a wrong result." },
  { k: "pairs", label: "Pairs", t: "pairs", show: is("match") },
  { k: "starter", label: "Starter code", t: "mono", show: is("write"), optional: true },
  { k: "tests", label: "Tests", t: "mono", show: is("write"), help: "Python. One line per test: check('name', lambda: call, right_answer). _OUTPUT is what the program printed." },
  { k: "solution", label: "Solution", t: "mono", show: is("write"), optional: true, help: course ? "Only for the check before publishing. It isn't kept." : "Learners don't see it. It has to pass the tests." },
  { k: "hint", label: "Hint", t: "long", show: is("write"), optional: true },
  { k: "explain", label: "Explanation after answering", t: "long" },
  ...(course ? [{ k: "topic", label: "Topic, for the learner's weak spots", t: "text" } as FieldDef, { k: "stdin", label: "Typed input", t: "mono", show: is("output"), optional: true } as FieldDef] : []),
];
const TYPE = Object.fromEntries(EXERCISES);
const exerciseName = (x: Obj) => `${TYPE[x.type]}: ${x.prompt}`;

const TESTS: FieldDef = {
  k: "tests", label: "Tests", t: "group", one: "test", name: (x) => x.name, blank: () => ({ name: "", call: "", expected: "", raises: "", hidden: false, maxMs: null, shownCall: "", shownExpected: "" }),
  help: "Learners see the open tests. Hidden ones stop solutions that only fit the examples; you need both.",
  of: [
    { k: "name", label: "Name", t: "text" },
    { k: "call", label: "Python to run after the learner's code", t: "mono", help: "For example add(2, 3), or _OUTPUT.strip() for what the program printed." },
    { k: "expected", label: "Right answer, as Python", t: "mono", show: (x) => !x.raises, help: "For example 5 or 'hello'." },
    { k: "raises", label: "Or the error it must raise", t: "text", plain: true, help: "For example ValueError. Empty for most tests." },
    { k: "hidden", label: "Hidden from learners", t: "check" },
    { k: "maxMs", label: "Time budget in milliseconds", t: "number", help: "Empty for no budget." },
    { k: "shownCall", label: "What learners read as the call", t: "text", plain: true, show: (x) => !x.hidden, help: "Empty: the Python above." },
    { k: "shownExpected", label: "What learners read as the right answer", t: "text", plain: true, show: (x) => !x.hidden, help: "Empty: the Python above." },
  ],
};

const task = (first: FieldDef[], plan: Section[] = []): Section[] => [
  { title: "About", fields: [title, ...first, { k: "description", label: "What to do", t: "long", help: RICH }] },
  ...plan,
  { title: "Details", fields: [
    { k: "requirements", label: "Requirements", t: "lines" },
    { k: "examples", label: "Examples", t: "group", one: "example", name: (x) => x.input, blank: () => ({ input: "", output: "", explain: "" }), of: [
      { k: "input", label: "Input", t: "mono" }, { k: "output", label: "Output", t: "mono" }, { k: "explain", label: "Explanation", t: "long" }] },
    { k: "constraints", label: "Rules", t: "lines" },
    { k: "hints", label: "Hints, from small to big", t: "lines", help: "Three work well. Learners open them one at a time." },
  ] },
  { title: "Code and tests", help: "Before publishing, the sandbox runs your solution against every test, and checks that the starter code doesn't pass already.", fields: [
    { k: "starter", label: "Starter code", t: "code" }, { k: "solution", label: "Solution", t: "code", help: "Learners see it after they solve it." }, TESTS,
    { k: "timeLimit", label: "Time limit in seconds", t: "number" },
    { k: "stdin", label: "Typed input", t: "mono", help: "What input() reads, one answer per line. Empty if the program doesn't ask." },
    { k: "setup", label: "Data the learner can see", t: "mono", help: "Python that runs before the tests, for example a list to work on." },
    { k: "helpers", label: "Helpers only the tests use", t: "mono" },
  ] },
];
const taskBlank = () => ({ title: "", difficulty: "easy", description: "", requirements: [""], examples: [{ input: "", output: "", explain: "" }], constraints: [], starter: "", hints: ["", "", ""], solution: "", setup: "", helpers: "",
  tests: [TESTS.blank!(), { ...TESTS.blank!(), hidden: true }], timeLimit: 5, stdin: "" });
const difficulty: FieldDef = { k: "difficulty", label: "Difficulty", t: "pick", options: LEVELS };

const block = (k: string, label: string, head: string): FieldDef => ({ k, label, t: "group", one: "part", name: (x) => x[head], blank: () => ({ [head]: "", body: "" }), of: [{ k: head, label: "Heading", t: "text" }, { k: "body", label: "Text", t: "long" }] });

export const KINDS: Kind[] = [
  { id: "challenge", one: "Challenge", many: "Challenges", about: "The coding challenges of Practice Missions.", create: "New challenge", view: (id) => `/practice/c/${id}`,
    blank: () => ({ ...taskBlank(), category: "fundamentals", kind: "function" }),
    sections: task([{ k: "category", label: "Practice topic", t: "pick", options: (f) => f.choices.topics }, { k: "kind", label: "Type", t: "pick", options: (f) => f.choices.kinds }, difficulty]) },
  { id: "project", one: "Project", many: "Projects", about: "The bigger builds, with a plan and steps.", create: "New project", view: (id) => `/projects/${id}`,
    blank: () => ({ ...taskBlank(), project: { text: "", area: "", hours: 3, needs: [], objectives: [""], features: [""], steps: [""], expected: "", testing: [""], assessment: [""] } }),
    sections: task([difficulty], [{ title: "Plan", fields: [{ k: "project", label: "", t: "object", of: [
      { k: "text", label: "Short text for the list", t: "long" }, { k: "area", label: "Area, for example Data analysis", t: "text" }, { k: "hours", label: "Hours it takes", t: "number" },
      { k: "needs", label: "Units to finish first", t: "many", options: (f) => f.choices.units },
      { k: "objectives", label: "Objectives", t: "lines" }, { k: "features", label: "Features", t: "lines" }, { k: "steps", label: "Steps to build it", t: "lines" },
      { k: "expected", label: "Expected output", t: "mono" }, { k: "testing", label: "What to test", t: "lines" }, { k: "assessment", label: "Final assessment", t: "lines" }] }] }]) },
  { id: "course", one: "Course", many: "Courses", about: "The worlds of the learning path. Each holds units.", create: "New course", view: (id) => `/path#${id}`,
    blank: () => ({ title: "", text: "", level: "Beginner", icon: "book", requires: [] }),
    sections: [{ title: "About", help: "A new course appears to learners once it has a unit with a lesson.", fields: [title, { k: "text", label: "Description", t: "long" },
      { k: "level", label: "Level", t: "pick", options: fixed([["Beginner", "Beginner"], ["Intermediate", "Intermediate"], ["Advanced", "Advanced"]]) },
      { k: "icon", label: "Picture", t: "icon" }, { k: "requires", label: "Builds on", t: "many", options: (f) => f.choices.courses.slice(0, f.isNew ? undefined : f.choices.courses.findIndex((c) => c.id === f.id)) }] }] },
  { id: "unit", one: "Unit", many: "Units", about: "A unit is a few lessons on one subject, with a checkpoint at the end.", create: "New unit", view: (id) => `/path#${id}`,
    blank: () => ({ title: "", description: "", color: "blue", course: "", requires: [], lessons: [], checkpoint: true }),
    sections: [{ title: "About", help: "A new unit appears to learners once it has a lesson.", fields: [title, { k: "description", label: "Description", t: "long" }, { k: "color", label: "Colour", t: "colour" },
      { k: "course", label: "Course", t: "pick", options: (f) => f.choices.courses },
      { k: "requires", label: "Units to finish first", t: "many", options: (f) => f.choices.units.slice(0, f.isNew ? undefined : f.choices.units.findIndex((u) => u.id === f.id)) },
      { k: "lessons", label: "Order of the lessons", t: "steps", show: (_, f) => !f.isNew, help: "Coding challenges always come after the lessons, and the checkpoint is last." },
      { k: "checkpoint", label: "End with a checkpoint made from its lessons", t: "check", show: (_, f) => f.isNew }] }] },
  { id: "lesson", one: "Lesson", many: "Lessons", about: "The lessons and coding challenges of the learning path.", create: "New lesson", view: (id) => `/lesson/${id}`,
    blank: () => ({ title: "", unit: "", objective: "", explain: [""], example: "", exercises: [newExercise("choice")] }),
    sections: [
      { title: "About", fields: [title, { k: "unit", label: "Unit", t: "pick", options: (f) => f.choices.units, show: (_, f) => f.isNew }, { k: "objective", label: "Objective", t: "long" }] },
      { title: "Explanation", fields: [{ k: "explain", label: "Text, one part per box", t: "lines", help: RICH }, { k: "example", label: "Example", t: "code" }] },
      { title: "Exercises", help: "The sandbox runs the code of new and changed exercises before publishing.", fields: [{ k: "exercises", label: "", t: "group", one: "exercise", name: exerciseName, blank: () => newExercise("choice"), of: exercise(false) }] }] },
  { id: "pylesson", one: "Course lesson", many: "Python course lessons", about: "The 144 lessons of the Python course. They can be edited, but not added or hidden, because its plan is fixed.", view: (id) => `/course/lesson/${id}`, blank: () => ({}),
    sections: [
      { title: "About", fields: [title, { k: "minutes", label: "Minutes it takes", t: "number" }, { k: "objectives", label: "Objectives", t: "lines" }] },
      { title: "Lesson", fields: [{ k: "intro", label: "Introduction", t: "long", help: RICH }, { k: "definition", label: "Definition", t: "long" }, { k: "why", label: "Why it matters", t: "long" }, { k: "how", label: "How it works", t: "long" },
        { k: "syntax", label: "Syntax", t: "object", of: [{ k: "code", label: "Code", t: "mono" }, { k: "notes", label: "Notes", t: "lines" }] }, block("explanation", "Explanation", "heading")] },
      { title: "Examples", fields: [{ k: "examples", label: "", t: "group", one: "example", name: (x) => x.title, blank: () => ({ title: "", code: "", output: "", lines: [], note: "", varies: false }), of: [
        title, { k: "code", label: "Code", t: "mono" }, { k: "stdin", label: "Typed input", t: "mono", optional: true }, { k: "output", label: "Output", t: "mono" }, { k: "varies", label: "The output is different each time", t: "check" },
        { k: "lines", label: "Line by line", t: "lines" }, { k: "note", label: "Note", t: "long" }] }, block("applications", "Where it is used", "title")] },
      { title: "Comparison and mistakes", fields: [{ k: "comparison", label: "Comparison", t: "object", of: [title, { k: "intro", label: "Introduction", t: "long" }, { k: "rows", label: "Table", t: "table" }] },
        { k: "mistakes", label: "Common mistakes", t: "group", one: "mistake", name: (x) => x.title, blank: () => ({ title: "", wrong: "", right: "", why: "" }), of: [title, { k: "wrong", label: "Wrong", t: "mono" }, { k: "right", label: "Right", t: "mono" }, { k: "why", label: "Why", t: "long" }] },
        { k: "best", label: "Best practices", t: "lines" }, { k: "summary", label: "Summary", t: "lines" }] },
      { title: "Quiz", help: "The sandbox runs the code of new and changed questions before publishing.", fields: [{ k: "quiz", label: "", t: "group", one: "question", name: exerciseName, blank: () => ({ ...newExercise("choice"), topic: "" }), of: exercise(true) }] }] },
  { id: "pytask", one: "Course task", many: "Python course tasks", about: "The tasks, tests and module projects of the Python course. They can be edited, but not added or hidden.", view: (id) => `/course/task/${id}`, blank: () => ({}), sections: task([difficulty]) },
  { id: "badge", one: "Achievement", many: "Achievements", about: "Badges, and what earns them. Learners keep the ones they have.", create: "New achievement", view: () => "/achievements",
    blank: () => ({ title: "", description: "", icon: "star", color: "blue", metric: "lessons", target: 10 }),
    sections: [{ title: "About", fields: [title, { k: "description", label: "Description", t: "text" }, { k: "metric", label: "What to count", t: "pick", options: (f) => f.choices.metrics }, { k: "target", label: "Number to reach", t: "number" }, { k: "icon", label: "Picture", t: "icon" }, { k: "color", label: "Colour", t: "colour" }] }] },
];
export const kindOf = (id: string) => KINDS.find((k) => k.id === id);

// The document to send: without rows that were added and left empty.
export function tidy(kind: Kind, doc: Obj): Obj {
  const bare = (x: Obj): boolean => Object.values(x).every((v) => v === "" || v == null || v === false || (Array.isArray(v) && v.length === 0));
  const clean = (fields: FieldDef[], x: Obj): Obj => {
    const out = { ...x };
    for (const f of fields) {
      const v = x[f.k];
      if (f.t === "lines" && v) out[f.k] = v.filter((s: string) => s.trim());
      else if (f.t === "group" && v) out[f.k] = v.filter((o: Obj) => f.k === "tests" || !bare(o)).map((o: Obj) => clean(f.of!, o));
      else if (f.t === "object" && v) out[f.k] = clean(f.of!, v);
    }
    return out;
  };
  return kind.sections.reduce((d, s) => clean(s.fields, d), doc);
}

// Everything in an item that learners read as prose, for the Myanmar texts.
export function prose(kind: Kind, doc: Obj): string[] {
  const out = new Set<string>();
  const add = (s: unknown) => { if (typeof s === "string" && /[A-Za-z]{2}/.test(s) && !/^`[^`]*`$/.test(s.trim())) out.add(s.trim()); };
  const walk = (fields: FieldDef[], x: Obj) => fields.forEach((f) => {
    const v = x?.[f.k];
    if (v == null || f.plain) return;
    if (f.t === "text" || f.t === "long") add(v);
    else if (f.t === "lines") v.forEach(add);
    else if (f.t === "options") { if (x.type === "choice") v.forEach(add); Object.values(x.whys || {}).forEach(add); }
    else if (f.t === "pairs") v.flat().forEach(add);
    else if (f.t === "table") { x.columns?.forEach(add); v.flat().forEach(add); }
    else if (f.t === "object") walk(f.of!, v);
    else if (f.t === "group") v.forEach((o: Obj) => { if (!o.hidden) walk(f.of!, o); });
  });
  kind.sections.forEach((s) => walk(s.fields, doc));
  return [...out];
}
