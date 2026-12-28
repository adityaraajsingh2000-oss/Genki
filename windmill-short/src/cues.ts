// Every beat hangs on a WORD, never on a second. A new voice take only replaces words.json.
import words from "./words.json";
export type Word = { w: string; s: number; e: number };
export const WORDS = words as Word[];
const n = (s: string) => s.toLowerCase().replace(/[^a-z']/g, "");
const L = WORDS.map((x) => n(x.w));
/** frame where word `k` of `phrase` starts (30 fps) */
export const at = (phrase: string, k = 0) => {
  const q = phrase.split(/\s+/).map(n);
  for (let i = 0; i + q.length <= L.length; i++) if (q.every((x, j) => L[i + j] === x)) return Math.round(WORDS[i + k].s * 30);
  throw new Error("cue not found: " + phrase);
};
export const DURATION = Math.ceil(WORDS[WORDS.length - 1].e * 30) + 12;
