import { Blocks, Boxes, Braces, Repeat2, Route, SquareFunction, TerminalSquare, type LucideIcon } from "lucide-react";

// The seven topics on the home page. Each opens part of the Python
// course and has its own colour, icon and hologram (scene/Holograms.tsx).
export type ModuleId = "basics" | "variables" | "control" | "functions" | "oop" | "structures" | "algorithms";

export interface StationModule {
  id: ModuleId;
  title: string;
  short: string;
  text: string;
  color: string; // of the shape in the 3D scene
  icon: LucideIcon;
  course: string[]; // course modules, in order
  topic: string; // topic in Coding Practice
  sample: string; // one line of Python shown with the topic
}

export const MODULES: StationModule[] = [
  { id: "basics", title: "Python basics", short: "Basics", color: "#3E7BE0", icon: TerminalSquare, course: ["py-m01"], topic: "fundamentals",
    text: "Meet Python, set it up, and run your first program.", sample: 'print("Hello, world!")' },
  { id: "variables", title: "Variables and data types", short: "Variables", color: "#3FA3C9", icon: Boxes, course: ["py-m02", "py-m03"], topic: "types",
    text: "Store numbers, text and true or false values, and change one into another.", sample: 'name, age = "Ada", 36' },
  { id: "control", title: "Conditions and loops", short: "Loops", color: "#2F9E6C", icon: Repeat2, course: ["py-m06", "py-m07"], topic: "loops",
    text: "Let your program choose a path and repeat work for you.", sample: "for n in range(3):" },
  { id: "functions", title: "Functions", short: "Functions", color: "#D0689A", icon: SquareFunction, course: ["py-m09"], topic: "functions",
    text: "Wrap steps in a name so you can use them again and again.", sample: "def double(x): return x * 2" },
  { id: "oop", title: "Object-oriented programming", short: "OOP", color: "#8B74D9", icon: Blocks, course: ["py-m13"], topic: "oop",
    text: "Design your own types that keep data and actions together.", sample: "class Robot:" },
  { id: "structures", title: "Data structures", short: "Data", color: "#DB7B2E", icon: Braces, course: ["py-m08"], topic: "collections",
    text: "Organise data in lists, tuples, sets and dictionaries.", sample: 'xp = {"ada": 120}' },
  { id: "algorithms", title: "Algorithms", short: "Algorithms", color: "#D39A1B", icon: Route, course: ["py-m15"], topic: "algorithms",
    text: "Search, sort and measure how fast your code really is.", sample: "low, high = 0, len(nums) - 1" },
];
