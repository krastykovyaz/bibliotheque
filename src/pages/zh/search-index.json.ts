// The search list with Chinese titles and names in place of the English ones; the English words still find a thing.
import type { APIRoute } from 'astro';
import { GET as all } from '../search-index.json';
import { books } from '../../lib/books';
import { toZh } from '../../lib/zh';

export const GET: APIRoute = async (context) => {
  const rows: string[][] = await (await all(context)).json();
  const own = new Map(books.map((b) => [`/book/${b.id}/`, b]));
  for (const r of rows) {
    const b = own.get(r[1]);
    r[8] = `${r[8]} ${r[2]} ${r[4]}`;
    r[2] = b?.languages.zh?.title ?? toZh(r[2]) ?? r[2];
    r[4] = b?.author.zh ?? toZh(r[4]) ?? r[4];
  }
  return new Response(JSON.stringify(rows), { headers: { 'Content-Type': 'application/json' } });
};
