// A small built-in guide to Python's errors, so an error can be explained at
// once, without the AI tutor.
export interface Explained { type: string; line: number | null; means: string; fix: string; raw: string }

const GUIDE: Record<string, [string, string]> = {
  SyntaxError: ["Python couldn't read this code, so it never started running.", "Look at the marked line and the one above it for a missing colon, quote or bracket."],
  IndentationError: ["The spaces at the start of a line don't match the block it belongs to.", "Indent the lines inside if, for, while and def by four spaces, and keep them equal."],
  TabError: ["The code mixes tabs and spaces.", "Use four spaces for every indent."],
  NameError: ["Python doesn't know this name yet.", "Check the spelling and capitals, and give the variable a value before you use it. Text needs quotes."],
  UnboundLocalError: ["A function uses a variable before giving it a value.", "Set the variable at the top of the function, or pass it in as a parameter."],
  TypeError: ["A value has the wrong type for this operation.", "Check the types with type(). Turn a number into text with str(), or text into a number with int()."],
  ValueError: ["The type is right, but the value can't be used here.", "Look at the value itself. For example, int() only accepts text that contains a whole number."],
  IndexError: ["The position is past the end of the list or text.", "Positions start at 0, so the last one is len(items) - 1."],
  KeyError: ["The dictionary has no such key.", "Check the key's spelling, or use .get() to allow for a missing key."],
  AttributeError: ["This value has no method or attribute with that name.", "Check the spelling and the value's type. A value of None often causes this."],
  ZeroDivisionError: ["The code divides by zero.", "Check that the number below the line isn't 0 before you divide."],
  ModuleNotFoundError: ["Python can't find the module you want to import.", "Check the module's spelling, and install it if it isn't part of Python."],
  ImportError: ["The module exists, but it doesn't have what you want to import.", "Check the spelling of the name after import."],
  FileNotFoundError: ["There is no file at that path.", "Check the file name and the folder your program runs in."],
  RecursionError: ["A function kept calling itself without stopping.", "Add a case that returns without calling the function again, and make sure it is reached."],
  EOFError: ["input() had nothing left to read.", "Give the program a line of input for each input() call."],
  AssertionError: ["A check in the code was false.", "Compare the value you got with the value the check expects."],
};

export function explainError(text: string): Explained | null {
  const all = [...text.matchAll(/^\s*(?:[\w.]+\.)?([A-Z]\w*(?:Error|Exception|Interrupt|StopIteration))\b(?::.*)?$/gm)];
  const last = all[all.length - 1];
  if (!last) return null;
  const lines = [...text.matchAll(/line (\d+)/g)];
  const [means, fix] = GUIDE[last[1]] || ["The program stopped because of an error that isn't in the built-in guide.", "Read the last line of the message, then ask Pip about it."];
  return { type: last[1], line: lines.length ? Number(lines[lines.length - 1][1]) : null, means, fix, raw: last[0].trim() };
}
