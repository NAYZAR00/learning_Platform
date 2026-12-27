// A tiny router: real URLs like /learn/math/2, no extra library.
import { useEffect, useState } from "react";

export function usePath() {
  const [path, setPath] = useState(location.pathname);
  useEffect(() => {
    const update = () => setPath(location.pathname);
    addEventListener("popstate", update);
    return () => removeEventListener("popstate", update);
  }, []);
  return path;
}

export function navigate(to) {
  if (to !== location.pathname) {
    history.pushState(null, "", to);
    dispatchEvent(new PopStateEvent("popstate"));
  }
  scrollTo(0, 0);
}

// Like <a>, but changes page without reloading. Cmd/Ctrl-click still opens a new tab.
/** @param {{ to: string, children?: any, onClick?: (e: any) => void, [rest: string]: any }} props */
export function Link({ to, children, onClick, ...rest }) {
  return (
    <a href={to} {...rest} onClick={(e) => {
      onClick?.(e);
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      navigate(to);
    }}>{children}</a>
  );
}
