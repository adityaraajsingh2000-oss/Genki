// Every beat hangs on a WORD, never on a second. A new voice take only replaces words.json.
import words from "./words.json";
import boyWords from "./boy/words.json";
export type Word = { w: string; s: number; e: number };
const n = (s: string) => s.toLowerCase().replace(/[^a-z']/g, "");
export const makeCues = (W: Word[]) => {
  const L = W.map((x) => n(x.w));
  /** frame where word `k` of `phrase` starts (30 fps) */
  const at = (phrase: string, k = 0) => {
    const q = phrase.split(/\s+/).map(n);
    for (let i = 0; i + q.length <= L.length; i++) if (q.every((x, j) => L[i + j] === x)) return Math.round(W[i + k].s * 30);
    throw new Error("cue not found: " + phrase);
  };
  return { at, WORDS: W, DURATION: Math.ceil(W[W.length - 1].e * 30) + 12 };
};
export const { at, WORDS, DURATION } = makeCues(words as Word[]);
export const BOY = makeCues(boyWords as Word[]);
