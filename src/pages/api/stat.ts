// POST /api/stat  {"p": "<page path>", "c": "<button>", "f": "<where from>", "n": 1 for a first visit}; all but p optional
// The site's own visit counter: daily totals only. No cookies, and no IP address, browser name or other
// trace of the visitor is stored. Every key is built here from a known page and a known button, so the
// file cannot be filled with arbitrary text. Read it with: node scripts/site-stats.mjs
import type { APIRoute } from 'astro';
import { readFileSync } from 'node:fs';
import { mkdir, rename, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { books } from '../../lib/books';
import { music } from '../../lib/music';
import { paintings } from '../../lib/paintings';
import { posters, photos, stamps, postcards, ballet } from '../../lib/posters';

export const prerender = false;

// .data is the one folder the site service may write to; it survives deploys.
const FILE = process.env.STATS_FILE || path.resolve('.data/stats.json');
const BOOKS = new Set<string>(books.map((b) => b.id));
const PAGES = new Set(['', 'children', 'paintings', 'posters', 'photos', 'stamps', 'postcards', 'ballet', 'music', 'favorites', 'gift', 'about', 'settings']);
// the pages of one painting, one poster and one piece of music
const PIECES: Record<string, Set<string>> = { paintings: new Set(paintings.map((p) => p.id)), posters: new Set(posters.map((p) => p.id)), photos: new Set(photos.map((p) => p.id)), stamps: new Set(stamps.map((p) => p.id)), postcards: new Set(postcards.map((p) => p.id)), ballet: new Set(ballet.map((p) => p.id)), music: new Set(music.map((w) => w.id)) };
const KINDS: Record<string, string> = { paintings: 'painting', posters: 'poster', photos: 'photo', stamps: 'stamp', postcards: 'postcard', ballet: 'ballet design', music: 'piece' };
// a ceiling on what one minute can add, so a script cannot run the numbers up without limit
const PER_MINUTE = 300;
let minute = 0, inMinute = 0;
const CLICKS = new Set(['cover', 'season-read', 'season-gift', 'read', 'preview', 'download-open', 'pdf-screen', 'pdf-a4', 'pdf-booklet', 'listen', 'music-play', 'give', 'gift-copy', 'gift-share', 'gift-see', 'gift-postcard', 'gift-download', 'gift-open', 'stayed', 'scrolled']);
// the links handed out (?ref=...); what their visitors do is also totalled apart
const SOURCES = new Set(['flyer-en', 'flyer-ru', 'vk', 'yt-en']);
const BOTS = /bot|crawl|spider|slurp|headless|preview|facebookexternal|curl|wget|python|monitor/i;

type Days = Record<string, Record<string, number>>;
let days: Days = {};
try {
  days = JSON.parse(readFileSync(FILE, 'utf8'));
} catch {
  // no file yet
}

let timer: NodeJS.Timeout | undefined;
function save() {
  timer ??= setTimeout(async () => {
    timer = undefined;
    try {
      await mkdir(path.dirname(FILE), { recursive: true });
      await writeFile(`${FILE}.tmp`, JSON.stringify(days));
      await rename(`${FILE}.tmp`, FILE);
    } catch (e) {
      console.error('stats not saved:', (e as Error).message);
    }
  }, 5000);
}

// "/ru/book/<id>/" -> ["book", "<id>", "ru"]; unknown pages give null
function page(p: string): [string, string, string] | null {
  const s = p.split('/').filter(Boolean);
  const ui = s[0] === 'ru' || s[0] === 'zh' ? s.shift()! : 'en';
  if ((s[0] === 'book' || s[0] === 'read') && BOOKS.has(s[1])) return [s[0], s[1], ui];
  // gifts of music and of a painting are counted apart from gifts of a book
  if (s.length === 2 && s[0] === 'gift' && ['music', 'painting', 'poster', 'photo', 'stamp', 'postcard'].includes(s[1])) return [`gift-${s[1]}`, '', ui];
  if (s.length === 2 && PIECES[s[0]]?.has(s[1])) return [KINDS[s[0]], s[1], ui];
  // the children's shelves of paintings, posters and music
  if (s.length === 2 && s[0] === 'children' && PIECES[s[1]]) return [`children-${s[1]}`, '', ui];
  if (s.length <= 1 && PAGES.has(s[0] ?? '')) return [s[0] || 'home', '', ui];
  return null;
}

export const POST: APIRoute = async ({ request }) => {
  const done = new Response(null, { status: 204 });
  if (BOTS.test(request.headers.get('user-agent') || '')) return done;
  let body: { p?: unknown; c?: unknown; b?: unknown; f?: unknown; n?: unknown };
  try {
    const text = await request.text();
    if (text.length > 300) return done;
    body = JSON.parse(text);
  } catch {
    return done;
  }
  const at = page(String(body.p ?? ''));
  if (!at) return done;
  const [kind, id, ui] = at;
  let key: string;
  if (body.c === undefined) key = `view|${kind}|${id}|${ui}`;
  else if (CLICKS.has(String(body.c))) key = `click|${String(body.c)}|${BOOKS.has(String(body.b)) ? body.b : kind.startsWith('gift-') ? kind : id}|${ui}`;
  else return done;
  const now = Math.floor(Date.now() / 60_000);
  if (now !== minute) [minute, inMinute] = [now, 0];
  if (++inMinute > PER_MINUTE) return done;
  const day = (days[new Date().toISOString().slice(0, 10)] ??= {});
  const from = SOURCES.has(String(body.f)) ? String(body.f) : 'other';
  const keys = [key];
  if (from !== 'other') keys.push(`from|${from}|${body.c === undefined ? `view ${kind}` : String(body.c)}`);
  if (body.n === 1 && body.c === undefined) keys.push(`new|${from}`);
  for (const k of keys) day[k] = (day[k] ?? 0) + 1;
  save();
  return done;
};
