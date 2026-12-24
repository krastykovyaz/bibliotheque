// Is this browser connected to Grandlivre? The static pages ask, so the player knows whether to remember what was heard.
import type { APIRoute } from 'astro';
import { getDeps, readSid } from '../../server/context.ts';

export const prerender = false;

export const GET: APIRoute = ({ cookies }) => {
  const deps = getDeps();
  const sid = deps && readSid(cookies, deps);
  const connected = !!(deps && sid && deps.store.status(sid) === 'connected');
  return new Response(JSON.stringify({ connected }), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
};
