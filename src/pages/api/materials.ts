// GET /api/materials?lang=en|ru&type=music|cover|book-pdf|video|painting&q=<words>
// The list of the site's materials for other people's programs and agents. Open to any origin, no key, no cookies.
import type { APIRoute } from 'astro';
import { materials, SITE_NAME } from '../../lib/materials';

export const prerender = false;

export const GET: APIRoute = ({ url, site }) => {
  const lang = url.searchParams.get('lang') === 'ru' ? 'ru' : 'en';
  const type = url.searchParams.get('type');
  const q = url.searchParams.get('q')?.trim().toLowerCase().slice(0, 100);
  const origin = (site ?? url).href;
  const items = materials(lang, origin).filter((m) => (!type || m.type === type) && (!q || `${m.title} ${m.author}`.toLowerCase().includes(q)));
  const terms = lang === 'ru'
    ? `Берите для своих целей, в том числе для рекламы, и ставьте рядом строку из поля credit со ссылкой на ${SITE_NAME}. У чужих материалов действует их лицензия из поля license. Нельзя выдавать материал за свой и намекать, что ${SITE_NAME} или авторы поддерживают ваш товар.`
    : `Use for your own purposes, advertising included, and put the line from "credit", with a link to ${SITE_NAME}, next to your work. Material made by others keeps the licence in "license". Do not present it as your own or suggest that ${SITE_NAME} or the authors endorse your product.`;
  return new Response(JSON.stringify({ site: SITE_NAME, terms, count: items.length, items }), {
    headers: { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*', 'cache-control': 'public, max-age=3600' },
  });
};
