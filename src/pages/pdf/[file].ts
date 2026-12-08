// The server keeps no PDFs (small disk): an old direct link to /pdf/<name>.pdf is sent on to the file in the git repository.
import type { APIRoute } from 'astro';
import { pdfLink } from '../../lib/i18n';

export const prerender = false;

export const GET: APIRoute = ({ params, redirect }) => {
  const file = params.file ?? '';
  return /^[a-z0-9._-]+\.pdf$/i.test(file) ? redirect(pdfLink('/pdf/' + file), 302) : new Response('Not found', { status: 404 });
};
