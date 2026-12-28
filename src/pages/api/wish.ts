// POST /api/wish  {"q": "<a search that found nothing>"}
// Keeps what readers looked for and did not find: the words, a count and the days. No cookies, no address,
// no browser name. Answers whether the author is still under copyright, and until when.
// Read the list with: node scripts/site-stats.mjs
import type { APIRoute } from 'astro';
import { readFileSync } from 'node:fs';
import { mkdir, rename, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fold, protectedBy } from '../../lib/rights';

export const prerender = false;

const FILE = process.env.WISHES_FILE || path.resolve('.data/wishes.json');
// ceilings, so a script cannot fill the file
const MAX_ENTRIES = 1000;
const PER_MINUTE = 30;
let minute = 0, inMinute = 0;
const BOTS = /bot|crawl|spider|slurp|headless|preview|facebookexternal|curl|wget|python|monitor/i;
// letters, digits and the marks a title has; no "@", no links, no long numbers (mail addresses, phones)
const PLAIN = /^[\p{L}\p{M}\p{N} .,:!?'’"«»()-]{3,60}$/u;

type Wishes = Record<string, { q: string; count: number; first: string; last: string }>;
let wishes: Wishes = {};
try {
  wishes = JSON.parse(readFileSync(FILE, 'utf8'));
} catch {
  // no file yet
}

async function save() {
  try {
    await mkdir(path.dirname(FILE), { recursive: true });
    await writeFile(`${FILE}.tmp`, JSON.stringify(wishes));
    await rename(`${FILE}.tmp`, FILE);
  } catch (e) {
    console.error('wish not saved:', (e as Error).message);
  }
}

export const POST: APIRoute = async ({ request }) => {
  const no = new Response(null, { status: 204 });
  if (BOTS.test(request.headers.get('user-agent') || '')) return no;
  let q = '', quiet = false;
  try {
    const text = await request.text();
    if (text.length > 300) return no;
    const body = JSON.parse(text);
    q = String(body.q ?? '').replace(/\s+/g, ' ').trim();
    quiet = body.quiet === true;
  } catch {
    return no;
  }
  if (!PLAIN.test(q) || /\d{5}|www\.|\.(com|ru|org)\b/i.test(q)) return no;
  const now = Math.floor(Date.now() / 60_000);
  if (now !== minute) [minute, inMinute] = [now, 0];
  if (++inMinute > PER_MINUTE) return no;
  const key = fold(q);
  const day = new Date().toISOString().slice(0, 10);
  if (!quiet && (wishes[key] || Object.keys(wishes).length < MAX_ENTRIES)) {
    const w = (wishes[key] ??= { q, count: 0, first: day, last: day });
    w.count++;
    w.last = day;
    await save();
  }
  const a = protectedBy(q);
  return Response.json(a ? { protected: { en: a.en, ru: a.ru, from: a.from } } : {});
};
