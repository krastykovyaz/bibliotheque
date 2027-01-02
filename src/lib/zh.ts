// The Chinese books and words: data/zh/books.json, data/zh/words.json and data/texts/<id>-zh.txt.
import { readFileSync } from 'node:fs';
import type { BookLanguage, ReadingPart } from './books';

const json = (file: string) => JSON.parse(readFileSync(`data/zh/${file}`, 'utf8'));
const own: Record<string, { title: string; author: string; description: string }> = json('books.json');

/** The Chinese version of a book, when there is one. `read` turns a text file into parts. */
export function zhLanguage(id: string, read: (file: string) => ReadingPart[]): { author: string; language: BookLanguage } | undefined {
  const m = own[id];
  if (!m) return;
  const text = `texts/${id}-zh.txt`;
  const language = { title: m.title, description: m.description, youtube: '', videoId: 'PLACEHOLDER', pdf: `/pdf/${id}-zh.pdf`, text };
  Object.defineProperty(language, 'readingParts', { enumerable: true, get: () => read(text) });
  return { author: m.author, language };
}

// ---- the words of the pages: English -> Chinese. "{1}" in a key stands for anything ("All {1} books").
const words: Record<string, string> = json('words.json');
const flat = (s: string) => s.replace(/\s+/g, ' ').trim();
const exact = new Map(Object.entries(words).map(([k, v]) => [flat(k), v]));
const patterns = [...exact].filter(([k]) => k.includes('{1}')).map(([k, v]) => ({
  test: new RegExp(`^${k.replace(/[.*+?^$()|[\]\\]/g, '\\$&').replace(/\{\d\}/g, '(.+?)')}$`, 'su'), to: v,
}));

/** A text of the English page in Chinese, or undefined when it has not been translated. */
export function toZh(text: string): string | undefined {
  const s = flat(text);
  if (!s) return;
  const whole = exact.get(s);
  if (whole !== undefined) return whole;
  for (const p of patterns) {
    const m = s.match(p.test);
    if (m) return p.to.replace(/\{(\d)\}/g, (_, n) => toZh(m[n]) ?? m[n]);
  }
  const dated = s.match(/^(.+)(, | · )(\d{4}(?:[–-]\d{2,4})?)$/su);
  if (dated) { const name = toZh(dated[1]); if (name !== undefined) return name + (dated[2] === ', ' ? '，' : ' · ') + dated[3]; }
  // "Title · Author", "Title, Author | Site": piece by piece
  for (const by of [' | ', ' · ', ': ', ', ']) {
    if (!s.includes(by)) continue;
    const parts = s.split(by), done = parts.map(toZh);
    if (done.some((x) => x !== undefined)) return parts.map((x, i) => done[i] ?? x).join(by === ', ' ? '，' : by === ': ' ? '：' : by);
  }
  // signs around the words: "All music →"
  const core = s.match(/^([^\p{L}\p{N}“]*)(.+?)([^\p{L}\p{N}.!?”)…]*)$/su);
  if (core && (core[1] || core[3])) { const inner = toZh(core[2]); if (inner !== undefined) return core[1] + inner + core[3]; }
}
