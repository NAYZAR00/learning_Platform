import { useState } from "react";
import { Confirm } from "../academy/kit.jsx";

const TIPS = [
  ["Build before you feel ready", "Start each stage's project halfway through it. Getting stuck shows you which topics to revisit."],
  ["Code along, never just watch", "Pause videos and retype the code. Then change one thing and predict what happens before running it."],
  ["Math on demand", "You need intuition first, proofs later. Return to the math stage whenever a formula in deep learning stops you."],
  ["Show your work", "Put every project on GitHub with a short README: the problem, your approach, the result and what you would try next."],
];

export default function Tips({ onReset }) {
  const [ask, setAsk] = useState(false);

  return (
    <section className="band" id="tips"><div className="wrap">
      <h2>How to make it stick</h2>
      <div className="tips">
        {TIPS.map(([h, p]) => <div key={h}><h3>{h}</h3><p>{p}</p></div>)}
      </div>
      <p style={{ marginTop: 20 }}>
        <button className="btn" type="button" onClick={() => setAsk(true)}>Reset my progress</button>
      </p>
      {ask && (
        <Confirm title="Clear your roadmap progress?" stay="Keep my progress" go="Clear all ticks" onStay={() => setAsk(false)} onGo={() => { setAsk(false); onReset(); }}>
          Every tick on the AI roadmap is removed. This can't be undone. Your lessons, XP and streak stay.
        </Confirm>
      )}
    </div></section>
  );
}
