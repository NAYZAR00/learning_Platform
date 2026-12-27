import React from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import Boundary from "./Boundary.jsx";
import "./academy/academy.css";
import "./legacy.css";
import "./i18n/i18n.css";
import { loadLanguage } from "./i18n/index.js";

// If a translation file fails to load, the site still opens in English.
loadLanguage().catch(() => {}).then(() => createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <Boundary><App /></Boundary>
  </React.StrictMode>
));
