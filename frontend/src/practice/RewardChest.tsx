import { Icon } from "../academy/icons.jsx";
import type { PracticeMission } from "../station/types";
import { useShot } from "./useShot";

export function ChestArt({ state, size }: { state: PracticeMission["chest"]; size: number }) {
  const shot = useShot(state, (s) => s.chestShot(state));
  return (
    <span className={`chest-art is-${state}`} style={{ width: size, height: size }} aria-hidden="true">
      {shot ? <img src={shot} alt="" width={size} height={size} /> : shot === "" && <Icon name="chest" size={size * 0.6} />}
    </span>
  );
}

// The treasure at the end of a mission: locked, waiting to be opened, or open.
export function RewardChest({ m, busy, onOpen }: { m: PracticeMission; busy: boolean; onOpen: () => void }) {
  const left = m.total - m.solved;
  if (m.chest === "ready") {
    return (
      <button type="button" className="chest is-ready" onClick={onOpen} disabled={busy} aria-label={`Open the treasure chest of ${m.title}`}>
        <ChestArt state="ready" size={72} />
        <span className="min-w-0 text-left"><span className="block font-semibold">{busy ? "Opening…" : "Open the chest"}</span><span className="block text-sm">+{m.chestXP} XP inside</span></span>
      </button>
    );
  }
  return (
    <div className="chest">
      <ChestArt state={m.chest} size={72} />
      {m.chest === "open"
        ? <p className="min-w-0"><span className="flex items-center gap-1.5 font-semibold text-green-ink"><Icon name="check" size={17} strokeWidth={2.8} /><span>Reward collected</span></span><span className="block text-sm text-mute">+{m.chestXP} XP bonus</span></p>
        : <p className="min-w-0"><span className="block font-medium">+{m.chestXP} XP bonus</span><span className="block text-sm text-mute">{left === 1 ? "Solve 1 more to unlock" : `Solve ${left} more to unlock`}</span></p>}
    </div>
  );
}
