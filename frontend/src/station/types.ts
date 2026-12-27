// The parts of the Go API's answers that the station reads.
export interface Badge { id: string; title: string; description: string; icon: string; color: string; earnedAt: string | null }
export interface Mission { id: string; title: string; icon: string; progress: number; target: number; done: boolean; xp: number }

export interface Me {
  today: string; name: string; level: number; xp: number; levelStart: number; levelNext: number;
  streak: { current: number; longest: number; activeToday: boolean; freezes: number };
  dailyGoal: { target: number; today: number };
  weekly: { target: number; xp: number };
  days: { date: string; xp: number }[];
  completed: string[]; open: string[]; current: string | null; lessonsDone: number; unitsDone: number; totalSteps: number;
  missions: Mission[]; badges: Badge[];
}

export interface UnitLesson { id: string; title: string; kind: "lesson" | "challenge" | "checkpoint"; xp: number }
export interface Unit { id: string; number: number; title: string; description: string; lessons: UnitLesson[] }
export interface UnitCourse { units: Unit[]; stages: Stage[] }
export interface Stage { id: string; title: string; level: string; icon: string; text: string; requires: string[]; units: string[]; practice: string[] }

export interface PyLessonRef { id: string; number: number; title: string; minutes: number }
export interface PyCourse {
  course: { modules: { id: string; number: number; title: string; topics: string[]; lessons: PyLessonRef[] }[] };
  modules: Record<string, { unlocked: boolean; lessonsPassed: number; lessons: number; completed: boolean }>;
  lessons: Record<string, { unlocked: boolean; quizPassed: boolean }>;
}

export interface PracticeItem { id: string; title: string; category: string; difficulty: "easy" | "medium" | "hard"; kind: string; xp: number }
export interface PracticeMission {
  id: string; title: string; text: string; total: number; solved: number; status: "new" | "started" | "done";
  locked: boolean; needs?: { id: string; title: string; count: number; have: number; stageTitle: string };
  chestXP: number; chest: "locked" | "ready" | "open"; openedAt?: string;
}
export interface WeeklyMission { id: string; title: string; progress: number; target: number; done: boolean; xp: number }
export interface Earned { xp?: number; badges?: Badge[]; levelUp?: boolean; streak?: number }
export interface Practice {
  missions: PracticeMission[]; runner: boolean;
  categories: { id: string; title: string }[];
  kinds: Record<string, string>;
  challenges: PracticeItem[];
  stats: { solved: { total?: number }; available: { total: number }; statuses: Record<string, { status: string } | undefined>; streak: number; missions: WeeklyMission[] };
}

export interface QuickQuestion { id: string; type: "choice" | "output"; prompt: string; code?: string; options: string[]; answer: number; whys?: Record<string, string>; explain?: string }
export interface ChatMessage { role: "user" | "tutor"; text: string }
export interface ChatEvent { text?: string; done?: boolean; left?: number; error?: string; discard?: boolean }

export interface Suggestion { kind: "review" | "lesson" | "course" | "practice"; title: string; where: string; to: string; reason: string }
export interface Insights { weak: Suggestion[]; recommend: Suggestion[] }
