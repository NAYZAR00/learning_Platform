import { Component } from "react";
import { Mascot } from "./academy/brand.jsx";

// Catches a part of the page that fails to load or draw. That happens when the
// site was rebuilt while this page was open: its old files are gone, and only
// a reload brings the new ones. `fallback` replaces the message below.
export default class Boundary extends Component {
  state = { failed: false };
  static getDerivedStateFromError() { return { failed: true }; }
  render() {
    if (!this.state.failed) return this.props.children;
    return this.props.fallback ?? (
      <div className="academy grid min-h-screen place-items-center p-6 text-center">
        <div className="flex flex-col items-center gap-4" role="alert">
          <Mascot size={140} mood="sleepy" />
          <h1 className="text-2xl font-bold">This page didn't load</h1>
          <p className="max-w-md text-mute">The site may have been updated while it was open. Reload to get the latest version. Your saved progress is safe.</p>
          <button className="btn btn-primary" onClick={() => location.reload()}>Reload page</button>
        </div>
      </div>
    );
  }
}
