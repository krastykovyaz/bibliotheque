// The server keeps no PDFs (small disk): an old direct link to /pdf/<name>.pdf is sent on to the file in the git repository.
import type { APIRoute } from 'astro';
import { pdfLink } from '../../lib/i18n';

export const prerender = false;

export const GET: APIRoute = ({ params, redirect }) => {
  const name = params.name ?? '';
  return /^[a-z0-9._-]+$/i.test(name) ? redirect(pdfLink(`/pdf/${name}.pdf`), 302) : new Response('Not found', { status: 404 });
};
