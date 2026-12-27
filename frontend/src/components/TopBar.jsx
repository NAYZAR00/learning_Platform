import { Link } from "../router.jsx";

const SITE = [
  { to: "/roadmap", label: "Overview", id: "roadmap" },
  { to: "/learn/found/0", label: "Tutorials", id: "learn" },
  { to: "/challenges", label: "Classic challenges", id: "challenges" },
];

// The AI roadmap's own menu, under the site's top bar. `children`: a button on the right.
export default function TopBar({ active, children }) {
  return (
    <div className="tbar">
      <nav className="tlinks" aria-label="AI roadmap">
        {SITE.map((l) => (
          <Link key={l.to} to={l.to} className={l.id === active ? "on" : ""} aria-current={l.id === active ? "true" : undefined}>{l.label}</Link>
        ))}
      </nav>
      {children}
    </div>
  );
}
