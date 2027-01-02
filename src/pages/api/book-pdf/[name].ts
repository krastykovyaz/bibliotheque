// Passes a book's reading PDF through from the GitHub release, so the gift page can add a dedication page to it in the
// browser (GitHub does not let another site's script read the file). Streamed: nothing is kept on the server.
import type { APIRoute } from 'astro';
import raw from '../../../../data/books.json';
import zhBooks from '../../../../data/zh/books.json';
import { pdfLink } from '../../../lib/i18n';

export const prerender = false;

// Only the books on the shelf: "<id>-<lang>" (reading edition) and "<id>-<lang>-booklet" (to print and fold).
const files = new Map<string, string>(
  (raw as any[]).flatMap((b) => Object.entries<any>(b.languages).flatMap(([code, l]) => [
    ...(l.pdf ? [[`${b.id}-${code}`, l.pdf] as [string, string]] : []),
    ...(l.bookletDuplex ? [[`${b.id}-${code}-booklet`, l.bookletDuplex] as [string, string]] : []),
  ])),
);
for (const id of Object.keys(zhBooks)) files.set(`${id}-zh`, `/pdf/${id}-zh.pdf`);

export const GET: APIRoute = async ({ params }) => {
  const path = files.get(params.name ?? '');
  if (!path) return new Response('Not found', { status: 404 });
  const file = await fetch(pdfLink(path));
  if (!file.ok || !file.body) return new Response('The book file is not available', { status: 502 });
  const headers: Record<string, string> = { 'content-type': 'application/pdf', 'cache-control': 'public, max-age=3600' };
  const length = file.headers.get('content-length');
  if (length) headers['content-length'] = length;
  return new Response(file.body, { headers });
};
