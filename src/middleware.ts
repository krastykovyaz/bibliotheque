// The Chinese pages are the same views as the English and Russian ones. What a view says only in English and Russian
// is put into Chinese here, from the word lists in data/zh/words.json (lib/zh.ts), before the page is sent or saved.
// ZH_MISSING=<file> while building writes down the texts that have no Chinese yet.
import { appendFileSync } from 'node:fs';
import { defineMiddleware } from 'astro:middleware';
import { toZh } from './lib/zh';

const TOKEN = /<!--[\s\S]*?-->|<(script|style)\b[\s\S]*?<\/\1>|<\/?[a-zA-Z](?:"[^"]*"|'[^']*'|[^'">])*>/g;
const VOID = /^(area|base|br|col|embed|hr|img|input|link|meta|source|track|wbr)$/i;
const SHOWN = /^(alt|title|aria-label|placeholder|content)$/;
const decode = (s: string) => s.replace(/&(amp|lt|gt|quot|nbsp|#39|#x27|#34|#38);/g, (_, e) => ({ amp: '&', lt: '<', gt: '>', quot: '"', nbsp: ' ', '#39': "'", '#x27': "'", '#34': '"', '#38': '&' })[e as string]!);
const encode = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

const missing = process.env.ZH_MISSING, told = new Set<string>();
function put(text: string, note: boolean): string | undefined {
  const zh = toZh(text);
  if (zh === undefined && missing && note && /[a-z]{2}/i.test(text) && !/\p{sc=Han}/u.test(text) && !/^(https?:|\/)/.test(text) && !told.has(text)) {
    told.add(text);
    appendFileSync(missing, JSON.stringify(text.replace(/\s+/g, ' ').trim()) + '\n');
  }
  return zh;
}
const deep = (x: unknown): unknown => typeof x === 'string' ? put(x, x.includes(' ') && !x.includes('/')) ?? x
  : Array.isArray(x) ? x.map(deep)
  : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, deep(v)])) : x;

function attributes(tag: string) {
  return tag.replace(/(\s)([\w:-]+)="([^"]*)"/g, (all, space, name, raw) => {
    if (!SHOWN.test(name) && !name.startsWith('data-')) return all;
    const value = decode(raw);
    if (/^[[{]/.test(value) && name.startsWith('data-')) {
      try { return `${space}${name}="${encode(JSON.stringify(deep(JSON.parse(value))))}"`; } catch { /* not a list */ }
    }
    const zh = put(value, SHOWN.test(name) || (value.includes(' ') && !value.includes('/')));
    return zh === undefined ? all : `${space}${name}="${encode(zh)}"`;
  });
}

export function chinese(html: string) {
  let out = '', at = 0;
  const open: { name: string; keep: boolean }[] = []; // keep: a text in another language, left as it is
  const keep = () => open.at(-1)?.keep ?? false;
  const say = (text: string) => {
    if (!text.trim() || keep()) return text;
    const zh = put(decode(text), true);
    return zh === undefined ? text : text.match(/^\s*/)![0] + encode(zh) + text.match(/\s*$/)![0];
  };
  for (const m of html.matchAll(TOKEN)) {
    out += say(html.slice(at, m.index));
    at = m.index + m[0].length;
    const tag = m[0], name = tag.match(/^<\/?([a-zA-Z][\w-]*)/)?.[1];
    if (!name || m[1]) { out += tag; continue; }
    if (tag[1] === '/') {
      const i = open.findLastIndex((o) => o.name === name);
      if (i >= 0) open.length = i;
      out += tag;
      continue;
    }
    const lang = tag.match(/\slang="([^"]*)"/)?.[1];
    const other = lang ? !lang.startsWith('zh') : keep();
    out += other ? tag : attributes(tag);
    if (!VOID.test(name) && !tag.endsWith('/>')) open.push({ name, keep: other });
  }
  return out + say(html.slice(at));
}

export const onRequest = defineMiddleware(async (context, next) => {
  const response = await next();
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  if (!`${context.url.pathname}/`.startsWith(`${base}/zh/`) || !response.headers.get('content-type')?.includes('text/html')) return response;
  const headers = new Headers(response.headers);
  headers.delete('content-length');
  return new Response(chinese(await response.text()), { status: response.status, headers });
});
