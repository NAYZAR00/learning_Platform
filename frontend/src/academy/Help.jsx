import { Icon } from "./icons.jsx";
import { CloseButton, Dialog } from "./kit.jsx";

// Learn, practise, challenge, build: what each part of the site is for.
const WAYS = [
  { to: "/path", icon: "map", title: "Learning paths", text: "Short lessons with exercises, from your first line of Python to AI. Start here if you're new to programming." },
  { to: "/course", icon: "book", title: "Courses", text: "Python in sixteen modules, in depth: reading, quizzes, exams, projects and certificates. Also a roadmap for AI." },
  { to: "/playground", icon: "terminal", title: "Python playground", text: "An empty editor for trying things out. Nothing is marked." },
  { to: "/practice", icon: "code", title: "Challenges", text: "Write real code and check it against tests. Good once you know the basics." },
  { to: "/projects", icon: "cube", title: "Projects", text: "Whole programs close to real work. The ones you finish make up your portfolio." },
];

export const WORDS = [
  ["bolt", "text-yellow", "XP", "Points for finishing lessons, quizzes and challenges. They raise your level."],
  ["flame", "text-orange", "Streak", "How many days in a row you have learned something."],
  ["snow", "text-blue", "Streak freeze", "Covers a day you miss, so your streak survives. You get one every seven days of streak and can hold two."],
  ["heart", "text-red", "Hearts", "A wrong answer costs one. They come back every 30 minutes, or when you practise a lesson you've finished."],
  ["target", "text-green", "Daily missions", "Three tasks each day for extra XP: a lesson, some practice and a short quiz."],
];

export default function Help({ onClose }) {
  return (
    <Dialog onClose={onClose} labelledby="help-h">
      <div className="sticky top-0 flex items-center justify-between bg-card py-3 pr-3 pl-6">
        <h2 id="help-h" className="text-xl">How it works</h2><CloseButton onClick={onClose} />
      </div>
      <div className="px-6 pb-6">
        <h3 className="text-[17px]">Where to learn</h3>
        <dl className="mt-3 flex flex-col gap-3">
          {WAYS.map((w) => <Entry key={w.to} icon={w.icon} cls="text-primary" title={w.title} text={w.text} />)}
        </dl>
        <h3 className="mt-7 text-[17px]">What the numbers mean</h3>
        <dl className="mt-3 flex flex-col gap-3">
          {WORDS.map(([icon, cls, title, text]) => <Entry key={title} icon={icon} cls={cls} title={title} text={text} />)}
        </dl>
        <h3 className="mt-7 text-[17px]">When you're stuck</h3>
        <p className="mt-2 text-mute">Press "Ask Pip" in a lesson or challenge. Pip gives hints and explains errors, but won't hand you the answer.</p>
      </div>
    </Dialog>
  );
}

const Entry = ({ icon, cls, title, text }) => (
  <div className="flex gap-3">
    <Icon name={icon} size={22} className={`mt-0.5 shrink-0 ${cls}`} />
    <div><dt className="font-semibold">{title}</dt><dd className="text-mute">{text}</dd></div>
  </div>
);
