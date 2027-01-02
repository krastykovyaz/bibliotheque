// The search behind the whole site: words in any order, in either language, with spelling mistakes forgiven.
// Used in the browser (scripts/search.ts, scripts/chooser.ts) and tested in tests/find.test.ts.

/** Lower case, no accents, "ё" = "е", "й" = "и": "Bibliotheque" finds "Bibliothèque". */
export const fold = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
export const words = (s: string) => fold(s).match(/[\p{L}\p{N}]+/gu) ?? [];

const LAT = "qwertyuiop[]asdfghjkl;'zxcvbnm,.`", CYR = 'йцукенгшщзхъфывапролджэячсмитьбюё';
/** The same keys on the other keyboard: "xt[jd" is "чехов". */
export const otherKeys = (s: string) => [...s.toLowerCase()].map((c) => {
  const i = LAT.indexOf(c), j = CYR.indexOf(c);
  return i >= 0 ? CYR[i] : j >= 0 ? LAT[j] : c;
}).join('');

/** How many slips (a wrong, missing, extra letter or two swapped ones) lie between two words; stops counting at max + 1. */
export function slips(a: string, b: string, max: number): number {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let before: number[] = [], last = Array.from({ length: b.length + 1 }, (_, j) => j);
  for (let i = 1; i <= a.length; i++) {
    const row = [i];
    for (let j = 1; j <= b.length; j++) {
      row[j] = Math.min(last[j] + 1, row[j - 1] + 1, last[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) row[j] = Math.min(row[j], before[j - 2] + 1);
    }
    if (Math.min(...row) > max) return max + 1;
    [before, last] = [last, row];
  }
  return last[b.length];
}

// how well one typed word fits one word of an item: 0 is not at all
function fit(q: string, w: string): number {
  if (q === w) return 10;
  if (w.startsWith(q)) return 7;
  if ((q.length >= 3 || /\p{sc=Han}/u.test(q)) && w.includes(q)) return 4; // Chinese is written without spaces
  const max = q.length >= 8 ? 2 : q.length >= 4 ? 1 : 0;
  if (!max || w.length < 3) return 0;
  const n = slips(q, w, max);
  if (n <= max) return 3 - n * 0.5;
  // still typing: a mistake at the start of a longer word
  return w.length > q.length && q.length >= 5 && slips(q, w.slice(0, q.length), 1) <= 1 ? 1.5 : 0;
}

const SMALL = new Set(['the', 'a', 'an', 'of', 'and', 'in', 'on', 'by', 'to', 'и', 'в', 'на', 'с', 'о', 'у', 'к']);

/** Builds a search over a list. `text` gives the fields of an item, the most important first; `boost` lifts some items. */
export function finder<T>(items: T[], text: (item: T) => string[], boost: (item: T) => number = () => 1) {
  // every different word is compared once, however many items have it
  const where = new Map<string, Map<number, number>>();
  items.forEach((item, i) => text(item).forEach((field, f) => {
    for (const w of words(field)) {
      const at = where.get(w) ?? where.set(w, new Map()).get(w)!;
      at.set(i, Math.max(at.get(i) ?? 0, f === 0 ? 1.3 : f === 1 ? 1.2 : 0.8));
    }
  }));
  const look = (query: string) => {
    let ask = words(query);
    const big = ask.filter((w) => !SMALL.has(w));
    if (big.length) ask = big;
    if (!ask.length) return [];
    let total: Map<number, { score: number; sure: boolean }> | undefined;
    for (const q of ask) {
      const here = new Map<number, number>();
      for (const [w, at] of where) {
        const f = fit(q, w);
        if (f) for (const [i, weight] of at) here.set(i, Math.max(here.get(i) ?? 0, f * weight));
      }
      const next = new Map<number, { score: number; sure: boolean }>();
      for (const [i, s] of here) {
        const had = total ? total.get(i) : { score: 0, sure: true };
        if (had) next.set(i, { score: had.score + s, sure: had.sure && s >= 3.9 });
      }
      total = next;
    }
    let list = [...total!].map(([i, x]) => ({ i, sure: x.sure, score: x.score * boost(items[i]) })).sort((a, b) => b.score - a.score || a.i - b.i);
    // guesses are shown only when there are few sure answers
    const sure = list.filter((x) => x.sure);
    if (sure.length >= 3) list = sure;
    return list.map((x) => items[x.i]);
  };
  return (query: string): T[] => {
    const found = look(query);
    return found.length ? found : look(otherKeys(query));
  };
}
