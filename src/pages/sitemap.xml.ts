// The list of the site's pages for search engines, written at build time.
import type { APIRoute } from 'astro';
import { books } from '../lib/books';
import { pageUrl } from '../lib/i18n';
import { music } from '../lib/music';
import { paintings } from '../lib/paintings';
import { posters, photos, stamps, postcards, ballet } from '../lib/posters';

export const GET: APIRoute = ({ site }) => {
  const paths = [
    '/', '/books/', '/children/', '/children/paintings/', '/children/posters/', '/children/music/', '/paintings/', '/posters/', '/music/', '/gift/', '/about/',
    ...books.map((b) => `/book/${b.id}/`),
    ...paintings.map((p) => `/paintings/${p.id}/`),
    '/photos/', '/children/photos/',
    ...photos.map((p) => `/photos/${p.id}/`),
    '/stamps/', '/children/stamps/',
    ...stamps.map((p) => `/stamps/${p.id}/`),
    '/postcards/', '/children/postcards/',
    ...postcards.map((p) => `/postcards/${p.id}/`),
    ...(ballet.length ? ['/ballet/'] : []),
    ...ballet.map((p) => `/ballet/${p.id}/`),
    ...posters.map((p) => `/posters/${p.id}/`),
    ...music.map((w) => `/music/${w.id}/`),
  ];
  const urls = paths.flatMap((p) => (['en', 'ru', 'zh'] as const).map((l) => `<url><loc>${new URL(pageUrl(l, p), site).href}</loc></url>`));
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join('\n')}\n</urlset>\n`, { headers: { 'Content-Type': 'application/xml' } });
};
