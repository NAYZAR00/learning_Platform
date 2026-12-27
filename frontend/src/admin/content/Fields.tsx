import { useId, useRef, useState, type ReactNode } from "react";
import { CodeEditor, Rich } from "../../academy/code.jsx";
import { ICONS, Icon } from "../../academy/icons.jsx";
import { tr } from "../../i18n/index.js";
import { UNIT } from "../../academy/ui.jsx";
import { newExercise, type FieldDef, type FormState, type Obj } from "./schema";

// Draws a form from its description. Every change makes a new object, so the
// page can tell what was edited.

type Set = (v: any) => void;
const COLOURS: [string, string][] = [["green", "Green"], ["blue", "Blue"], ["orange", "Orange"], ["red", "Red"], ["yellow", "Yellow"]];

export function Fields({ fields, value, onChange, form }: { fields: FieldDef[]; value: Obj; onChange: Set; form: FormState }) {
  const set = (k: string, v: any, drop?: boolean) => {
    const next = { ...value, [k]: v };
    if (drop) delete next[k];
    onChange(next);
  };
  return (
    <div className="flex flex-col gap-5">
      {fields.filter((f) => !f.show || f.show(value, form)).map((f) => (
        <One key={f.k} f={f} value={value} form={form} onChange={onChange} set={(v) => {
          if (f.k === "type") return onChange({ ...newExercise(v), prompt: value.prompt, explain: value.explain || "", ...("topic" in value && { topic: value.topic }), ...("id" in value && { id: value.id }) });
          set(f.k, v, f.optional && (v === "" || v?.length === 0));
        }} />
      ))}
    </div>
  );
}

function One({ f, value, set, onChange, form }: { f: FieldDef; value: Obj; set: Set; onChange: Set; form: FormState }) {
  const id = useId(), v = value[f.k], help = f.help && `${id}-help`;
  const own = { id, "aria-describedby": help || undefined, className: "field w-full" };
  const label = (el: ReactNode) => <div><label htmlFor={id} className="font-medium">{f.label}</label>{f.help && <p id={help} className="text-[15px] text-mute">{f.help}</p>}<div className="mt-1.5">{el}</div></div>;
  const group = (el: ReactNode) => <fieldset className="min-w-0" aria-describedby={help || undefined}>{f.label && <legend className="font-medium">{f.label}</legend>}{f.help && <p id={help} className="text-[15px] text-mute">{f.help}</p>}<div className={f.label ? "mt-1.5" : ""}>{el}</div></fieldset>;
  switch (f.t) {
    case "text": return label(<input {...own} value={v ?? ""} onChange={(e) => set(e.target.value)} />);
    case "number": return label(<input {...own} type="number" step="any" min={0} className="field w-40" value={v ?? ""} onChange={(e) => set(e.target.value === "" ? null : Number(e.target.value))} />);
    case "long": return <Long f={f} id={id} help={help} v={v ?? ""} set={set} />;
    case "mono": return label(<Mono id={id} help={help} v={v ?? ""} set={set} />);
    case "code": return group(<CodeEditor label={f.label} value={v ?? ""} onChange={set} />);
    case "check": return <label className="flex min-h-11 cursor-pointer items-center gap-3"><input type="checkbox" className="size-5 accent-primary" checked={!!v} onChange={(e) => set(e.target.checked)} /><span>{f.label}</span></label>;
    case "pick": {
      const options = f.options!(form);
      return label(<select {...own} value={v ?? ""} onChange={(e) => set(e.target.value)}>{!options.some((o) => o.id === v) && <option value="">Choose…</option>}{options.map((o) => <option key={o.id} value={o.id}>{o.title}</option>)}</select>);
    }
    case "many": {
      const options = f.options!(form), on: string[] = v || [];
      return group(options.length === 0 ? <p className="text-mute">There's nothing to choose yet.</p> : <div className="grid gap-x-6 sm:grid-cols-2">{options.map((o) => (
        <label key={o.id} className="flex min-h-11 cursor-pointer items-center gap-3"><input type="checkbox" className="size-5 shrink-0 accent-primary" checked={on.includes(o.id)} onChange={(e) => set(options.map((x) => x.id).filter((x) => (x === o.id ? e.target.checked : on.includes(x))))} /><span>{o.title}</span></label>))}</div>);
    }
    case "icon": return group(<div className="flex flex-wrap gap-1.5">{(ICONS as string[]).map((n) => <label key={n} className="pick-icon"><input type="radio" name={id} className="sr-only" checked={v === n} onChange={() => set(n)} aria-label={n} /><Icon name={n} size={22} /></label>)}</div>);
    case "colour": return group(<div className="flex flex-wrap gap-1.5">{COLOURS.map(([c, name]) => <label key={c} className="pick-icon is-wide"><input type="radio" name={id} className="sr-only" checked={v === c} onChange={() => set(c)} /><span className="size-4 rounded-full" style={{ background: (UNIT as Obj)[c].hex }} /><span>{name}</span></label>)}</div>);
    case "lines": case "monolines": return group(<Lines items={v || []} set={set} mono={f.t === "monolines"} label={f.label} />);
    case "steps": return group(<Steps ids={v || []} set={set} form={form} />);
    case "object": return group(<div className={f.label ? "rounded-xl border border-line p-4" : ""}><Fields fields={f.of!} value={v || {}} onChange={set} form={form} /></div>);
    case "group": return group(<Group f={f} items={v || []} set={set} form={form} />);
    case "options": return group(<Options x={value} onChange={onChange} />);
    case "whichline": return label(<select {...own} value={v ?? 0} onChange={(e) => set(Number(e.target.value))}>{String(value.code || "").split("\n").map((l, i) => <option key={i} value={i}>{`${i + 1}: ${l}`}</option>)}</select>);
    case "pairs": return group(<Pairs items={v || []} set={set} />);
    case "table": return group(<Table x={value} onChange={onChange} />);
  }
}

const rows = (s: string, least: number) => Math.min(24, Math.max(least, s.split("\n").reduce((n, l) => n + 1 + Math.floor(l.length / 85), 0)));

function Long({ f, id, help, v, set }: { f: FieldDef; id: string; help?: string; v: string; set: Set }) {
  const [look, setLook] = useState(false);
  return (
    <div>
      <div className="flex items-end justify-between gap-3">
        <div><label htmlFor={id} className="font-medium">{f.label}</label>{f.help && <p id={help} className="text-[15px] text-mute">{f.help}</p>}</div>
        {(v.trim() || look) && <button type="button" className="link min-h-11 shrink-0 px-1 text-[15px]" aria-pressed={look} onClick={() => setLook(!look)}>{look ? "Hide the preview" : "See a preview"}</button>}
      </div>
      <textarea id={id} aria-describedby={help} className="field mt-1.5 block w-full" rows={rows(v, 2)} value={v} onChange={(e) => set(e.target.value)} />
      {look && <div className="mt-2 rounded-xl border border-line p-4" translate="no"><Rich text={v} /></div>}
    </div>
  );
}

function Mono({ id, help, v, set, label, least = 2 }: { id?: string; help?: string; v: string; set: Set; label?: string; least?: number }) {
  return <textarea id={id} aria-label={label} aria-describedby={help} translate="no" className="field mono-box block w-full" rows={Math.min(24, Math.max(least, v.split("\n").length))} wrap="off" spellCheck={false} autoCapitalize="off" autoCorrect="off" value={v} onChange={(e) => set(e.target.value)} />;
}

// Moving and removing for any list. what names the row for screen readers.
function Tools({ i, n, move, remove, what }: { i: number; n: number; move: (to: number) => void; remove?: () => void; what: string }) {
  return (
    <span className="flex shrink-0">
      <button type="button" className="icon-btn" disabled={i === 0} onClick={() => move(i - 1)} aria-label={`Move up: ${what}`}><Icon name="arrowDown" size={18} className="rotate-180" /></button>
      <button type="button" className="icon-btn" disabled={i === n - 1} onClick={() => move(i + 1)} aria-label={`Move down: ${what}`}><Icon name="arrowDown" size={18} /></button>
      {remove && <button type="button" className="icon-btn" onClick={remove} aria-label={`Delete: ${what}`}><Icon name="x" size={18} /></button>}
    </span>
  );
}
const moved = <T,>(a: T[], i: number, to: number) => { const b = [...a]; b.splice(to, 0, ...b.splice(i, 1)); return b; };
const AddButton = ({ onClick, children }: { onClick: () => void; children: ReactNode }) => <button type="button" className="btn btn-white min-h-10 self-start px-4" onClick={onClick}>{children}</button>;

function Lines({ items, set, mono, label }: { items: string[]; set: Set; mono: boolean; label: string }) {
  const put = (i: number, s: string) => set(items.map((x, k) => (k === i ? s : x)));
  return (
    <div className="flex flex-col gap-2">
      {items.map((s, i) => (
        <div key={i} className="flex items-start gap-1">
          {mono ? <Mono v={s} set={(x) => put(i, x)} label={`${tr(label)} ${i + 1}`} least={1} /> : <textarea className="field block w-full" rows={rows(s, 1)} aria-label={`${tr(label)} ${i + 1}`} value={s} onChange={(e) => put(i, e.target.value)} />}
          <Tools i={i} n={items.length} move={(to) => set(moved(items, i, to))} remove={() => set(items.filter((_, k) => k !== i))} what={`${tr(label)} ${i + 1}`} />
        </div>
      ))}
      <AddButton onClick={() => set([...items, ""])}>Add another line</AddButton>
    </div>
  );
}

// A list of objects. Each opens on its own, so long lists stay readable.
function Group({ f, items, set, form }: { f: FieldDef; items: Obj[]; set: Set; form: FormState }) {
  const next = useRef(items.length), [ids, setIds] = useState(() => items.map((_, i) => i));
  const [open, setOpen] = useState<number | null>(null);
  return (
    <div className="flex flex-col gap-2">
      {items.length > 0 && <ol className="divide-y divide-line rounded-xl border border-line">
        {items.map((x, i) => {
          const on = open === ids[i], name = (f.name?.(x) || "").split("\n")[0].slice(0, 90) || `New ${f.one}`;
          return (
            <li key={ids[i]}>
              <div className="flex items-center gap-1 pr-1">
                <button type="button" aria-expanded={on} onClick={() => setOpen(on ? null : ids[i])} className="flex min-h-12 min-w-0 flex-1 items-center gap-3 px-4 py-2 text-left">
                  <Icon name="chevron" size={16} className={`shrink-0 text-mute transition-transform ${on ? "-rotate-90" : "rotate-90"}`} />
                  <span className="min-w-0 flex-1 truncate"><span className="text-mute tabular-nums">{i + 1}.</span> <span translate="no">{name}</span></span>
                  {x.hidden && <span className="chip shrink-0 bg-locked text-ink">Hidden</span>}
                </button>
                <Tools i={i} n={items.length} what={name} move={(to) => { set(moved(items, i, to)); setIds(moved(ids, i, to)); }} remove={() => { set(items.filter((_, k) => k !== i)); setIds(ids.filter((_, k) => k !== i)); }} />
              </div>
              {on && <div className="border-t border-line p-4"><Fields fields={f.of!} value={x} form={form} onChange={(v) => set(items.map((o, k) => (k === i ? v : o)))} /></div>}
            </li>
          );
        })}
      </ol>}
      <AddButton onClick={() => { const n = next.current++; set([...items, f.blank!()]); setIds([...ids, n]); setOpen(n); }}>{`Add: ${f.one}`}</AddButton>
    </div>
  );
}

function Options({ x, onChange }: { x: Obj; onChange: Set }) {
  const name = useId(), options: string[] = x.options || [], course = "topic" in x;
  const why = (i: number): string => x.whys?.[i] || "";
  // Rows carry their text, whether they are right and why they are wrong; then it is written back by position.
  const put = (list: { s: string; right: boolean; why: string }[]) => {
    const next: Obj = { ...x, options: list.map((r) => r.s), answer: Math.max(0, list.findIndex((r) => r.right)) };
    if (course) next.whys = Object.fromEntries(list.map((r, i) => [i, r.why] as const).filter(([i, w]) => w && i !== next.answer));
    onChange(next);
  };
  const list = options.map((s, i) => ({ s, right: x.answer === i, why: why(i) }));
  return (
    <div className="flex flex-col gap-2">
      {list.map((r, i) => (
        <div key={i} className="flex items-start gap-1">
          <label className="grid size-11 shrink-0 cursor-pointer place-items-center"><input type="radio" name={name} className="size-5 accent-primary" checked={r.right} onChange={() => put(list.map((o, k) => ({ ...o, right: k === i })))} aria-label={`Answer ${i + 1} is right`} /></label>
          <div className="min-w-0 flex-1">
            <Mono v={r.s} label={`Answer ${i + 1}`} least={1} set={(s) => put(list.map((o, k) => (k === i ? { ...o, s } : o)))} />
            {course && !r.right && <input className="field mt-1 w-full" value={r.why} placeholder="Why this is wrong" aria-label={`Why answer ${i + 1} is wrong`} onChange={(e) => put(list.map((o, k) => (k === i ? { ...o, why: e.target.value } : o)))} />}
          </div>
          <Tools i={i} n={list.length} what={`Answer ${i + 1}`} move={(to) => put(moved(list, i, to))} remove={list.length > 2 ? () => put(list.filter((_, k) => k !== i)) : undefined} />
        </div>
      ))}
      <AddButton onClick={() => put([...list, { s: "", right: false, why: "" }])}>Add an answer</AddButton>
    </div>
  );
}

function Pairs({ items, set }: { items: [string, string][]; set: Set }) {
  const put = (i: number, side: number, s: string) => set(items.map((p, k) => (k === i ? (side ? [p[0], s] : [s, p[1]]) : p)));
  return (
    <div className="flex flex-col gap-2">
      {items.map((p, i) => (
        <div key={i} className="flex items-start gap-1">
          <div className="grid min-w-0 flex-1 gap-1 sm:grid-cols-2">{[0, 1].map((side) => <input key={side} className="field w-full" aria-label={`Pair ${i + 1}, ${side ? "right" : "left"}`} value={p[side]} onChange={(e) => put(i, side, e.target.value)} />)}</div>
          <Tools i={i} n={items.length} what={`Pair ${i + 1}`} move={(to) => set(moved(items, i, to))} remove={items.length > 3 ? () => set(items.filter((_, k) => k !== i)) : undefined} />
        </div>
      ))}
      <AddButton onClick={() => set([...items, ["", ""]])}>Add a pair</AddButton>
    </div>
  );
}

function Table({ x, onChange }: { x: Obj; onChange: Set }) {
  const columns: string[] = x.columns || [], body: string[][] = x.rows || [];
  const cell = (r: number, c: number, s: string) => onChange(r < 0 ? { ...x, columns: columns.map((v, k) => (k === c ? s : v)) } : { ...x, rows: body.map((row, i) => (i === r ? row.map((v, k) => (k === c ? s : v)) : row)) });
  return (
    <div className="flex flex-col gap-2">
      <div className="overflow-x-auto"><table className="w-full min-w-[560px]"><tbody>
        {[columns, ...body].map((row, n) => <tr key={n}>{row.map((v, c) => <td key={c} className="p-0.5 align-top"><textarea rows={rows(v, 1)} className={`field block w-full ${n ? "" : "font-semibold"}`} aria-label={n ? `Row ${n}, column ${c + 1}` : `Heading ${c + 1}`} value={v} onChange={(e) => cell(n - 1, c, e.target.value)} /></td>)}
          <td className="w-11 align-top">{n > 0 && <button type="button" className="icon-btn" aria-label={`Delete: row ${n}`} onClick={() => onChange({ ...x, rows: body.filter((_, k) => k !== n - 1) })}><Icon name="x" size={18} /></button>}</td></tr>)}
      </tbody></table></div>
      <AddButton onClick={() => onChange({ ...x, rows: [...body, columns.map(() => "")] })}>Add a row</AddButton>
    </div>
  );
}

function Steps({ ids, set, form }: { ids: string[]; set: Set; form: FormState }) {
  const steps = form.choices.steps.filter((s) => s.group === form.id);
  const all = [...ids.filter((x) => steps.some((s) => s.id === x)), ...steps.map((s) => s.id).filter((x) => !ids.includes(x))];
  if (all.length === 0) return <p className="text-mute">No lessons yet. Make one under Lessons and choose this unit.</p>;
  return <ol className="divide-y divide-line rounded-xl border border-line">{all.map((x, i) => {
    const title = steps.find((s) => s.id === x)!.title;
    return <li key={x} className="flex items-center gap-2 py-1 pr-1 pl-4"><span className="min-w-0 flex-1">{title}</span><Tools i={i} n={all.length} what={title} move={(to) => set(moved(all, i, to))} /></li>;
  })}</ol>;
}
