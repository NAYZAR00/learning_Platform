import { useEffect, useRef } from "react";
import Editor, { loader, type OnMount } from "@monaco-editor/react";
import * as monaco from "monaco-editor/esm/vs/editor/editor.api";
import "monaco-editor/esm/vs/basic-languages/python/python.contribution";
// The parts of the editor learners use: finding, folding, comments, brackets, suggestions.
import "monaco-editor/esm/vs/editor/contrib/bracketMatching/browser/bracketMatching";
import "monaco-editor/esm/vs/editor/contrib/comment/browser/comment";
import "monaco-editor/esm/vs/editor/contrib/find/browser/findController";
import "monaco-editor/esm/vs/editor/contrib/folding/browser/folding";
import "monaco-editor/esm/vs/editor/contrib/indentation/browser/indentation";
import "monaco-editor/esm/vs/editor/contrib/linesOperations/browser/linesOperations";
import "monaco-editor/esm/vs/editor/contrib/multicursor/browser/multicursor";
import "monaco-editor/esm/vs/editor/contrib/suggest/browser/suggestController";
import "monaco-editor/esm/vs/editor/contrib/toggleTabFocusMode/browser/toggleTabFocusMode";
import EditorWorker from "monaco-editor/esm/vs/editor/editor.worker?worker";

// Served from our own site, not from a CDN.
self.MonacoEnvironment = { getWorker: () => new EditorWorker() };
loader.config({ monaco });

monaco.editor.defineTheme("academy", {
  base: "vs-dark", inherit: true,
  rules: [
    { token: "comment", foreground: "8AA0C4", fontStyle: "italic" }, { token: "string", foreground: "9FE870" }, { token: "string.escape", foreground: "FFC857" },
    { token: "number", foreground: "FFC857" }, { token: "keyword", foreground: "FF8FD8" }, { token: "identifier", foreground: "E8EDF5" }, { token: "delimiter", foreground: "9FD8FF" },
  ],
  colors: {
    "editor.background": "#1E293B", "editor.foreground": "#E8EDF5", "editorLineNumber.foreground": "#94A3B8", "editorLineNumber.activeForeground": "#93B4F5",
    "editorCursor.foreground": "#93B4F5", "editor.selectionBackground": "#3B5488", "editor.lineHighlightBackground": "#263449", "editor.lineHighlightBorder": "#00000000",
    "editorIndentGuide.background1": "#334155", "editorWidget.background": "#1E293B", "editorWidget.border": "#475569",
  },
});

const WORDS = "and as assert break class continue def del elif else except False finally for from global if import in is lambda None nonlocal not or pass raise return True try while with yield".split(" ");
const CALLS = "abs all any bool dict enumerate filter float format input int isinstance len list map max min open print range reversed round set sorted str sum super tuple type zip".split(" ");
monaco.languages.registerCompletionItemProvider("python", {
  provideCompletionItems(model, pos) {
    const w = model.getWordUntilPosition(pos);
    const range = new monaco.Range(pos.lineNumber, w.startColumn, pos.lineNumber, w.endColumn);
    const { Keyword, Function } = monaco.languages.CompletionItemKind;
    return { suggestions: [...WORDS.map((label) => ({ label, kind: Keyword, insertText: label, range })), ...CALLS.map((label) => ({ label, kind: Function, insertText: label, range }))] };
  },
});

interface Props { value: string; onChange: (v: string) => void; onRun?: () => void; onSubmit?: () => void; label?: string; minLines?: number }

// Ctrl/Cmd+Enter runs, Ctrl/Cmd+Shift+Enter submits. Ctrl+M lets Tab leave the
// editor. It grows with the code, so the page keeps one scroll bar.
export default function MonacoEditor({ value, onChange, onRun, onSubmit, label = "Code editor", minLines = 14 }: Props) {
  const act = useRef({ onRun, onSubmit });
  act.current = { onRun, onSubmit };
  const ed = useRef<monaco.editor.IStandaloneCodeEditor | null>(null);
  const rows = Math.min(40, Math.max(minLines, value.split("\n").length + 1));
  const mount: OnMount = (editor) => {
    ed.current = editor as unknown as monaco.editor.IStandaloneCodeEditor;
    editor.addAction({ id: "academy-run", label: "Run", keybindings: [monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter], run: () => (act.current.onRun ?? act.current.onSubmit)?.() });
    editor.addAction({ id: "academy-submit", label: "Submit", keybindings: [monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter], run: () => act.current.onSubmit?.() });
  };
  useEffect(() => { ed.current?.updateOptions({ ariaLabel: label }); }, [label]);
  return (
    <div className="overflow-hidden rounded-2xl border border-line bg-code focus-within:ring-2 focus-within:ring-blue" translate="no" style={{ height: rows * 22 + 28 }}>
      <Editor language="python" theme="academy" value={value} onChange={(v) => onChange(v ?? "")} onMount={mount} loading={null}
        options={{
          ariaLabel: label, fontSize: 14, lineHeight: 22, fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace", tabSize: 4, insertSpaces: true, detectIndentation: false,
          minimap: { enabled: false }, scrollBeyondLastLine: false, automaticLayout: true, padding: { top: 14, bottom: 14 }, overviewRulerLanes: 0, lineNumbersMinChars: 3, wordWrap: "off",
          contextmenu: false, fixedOverflowWidgets: true, scrollbar: { alwaysConsumeMouseWheel: false, verticalScrollbarSize: 8, horizontalScrollbarSize: 8 }, renderLineHighlightOnlyWhenFocus: true,
        }} />
    </div>
  );
}
