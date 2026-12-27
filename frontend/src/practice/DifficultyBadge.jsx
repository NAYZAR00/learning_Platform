export const DIFF = {
  easy: { label: "Easy", chip: "bg-green-soft text-green-ink", bar: "bg-green" },
  medium: { label: "Medium", chip: "bg-yellow-soft text-yellow-ink", bar: "bg-yellow" },
  hard: { label: "Hard", chip: "bg-red-soft text-red-ink", bar: "bg-red" },
};

/** @param {{ d: "easy" | "medium" | "hard", className?: string }} props */
export function DifficultyBadge({ d, className = "" }) {
  return <span className={`shrink-0 rounded-lg px-2 py-0.5 text-sm ${DIFF[d].chip} ${className}`}>{DIFF[d].label}</span>;
}
