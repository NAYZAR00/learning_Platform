import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";
import { fileURLToPath } from "node:url";

// In development, Vite runs on :5173 and forwards /api calls to the Go server on :8080.
export default defineConfig({
  // Our JSX runtime translates the text of each element (see src/i18n/index.js).
  plugins: [react({ jsxImportSource: "@i18n" }), tailwindcss()],
  resolve: {
    alias: { "@i18n": fileURLToPath(new URL("./src/i18n/runtime", import.meta.url)) },
  },
  server: {
    port: 5173,
    proxy: { "/api": "http://127.0.0.1:8080" },
  },
});
