import { LANGS, lang, setLang, untranslated } from "./index.js";

// English | မြန်မာ. Changing it reloads the page in the other language.
export function LangSwitch({ className = "" }) {
  return (
    <div role="group" aria-label="Language" className={`lang-switch ${className}`}>
      {LANGS.map((l) => (
        <button key={l.id} type="button" lang={l.id} translate="no" aria-pressed={l.id === lang}
          onClick={() => l.id !== lang && setLang(l.id)}>{l.label}</button>
      ))}
    </div>
  );
}

// Shown above lesson text that has no Myanmar translation yet.
export function EnglishNote({ text, className = "" }) {
  if (!untranslated(text)) return null;
  return <p className={`lang-note ${className}`}>This text isn't in Myanmar yet, so it's shown in English.</p>;
}
