// Offline support for the installed app. Pages: the network first, the saved copy when there is none.
// Pictures, styles and scripts: the saved copy first. Video, PDFs and the server routes are left to the network.
// A recording the reader saved (src/scripts/offline.ts) is played from the saved copy; other audio from the network.
const VERSION = 'v4';
const MUSIC = 'music-v1'; // saved by the reader, kept across versions
const SHELL = 'shell-v1';
const PAGES = 'pages-' + VERSION;
const FILES = 'files-' + VERSION;
const BASE = new URL('./', self.location).pathname;

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(PAGES).then((c) => c.addAll([BASE, BASE + 'ru/', BASE + 'zh/'])).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => ![PAGES, FILES, MUSIC, SHELL].includes(k)).map((k) => caches.delete(k))))
      .then(() => self.clients.claim()),
  );
});

// keeps a phone's storage small: the oldest entries go first
async function trim(name, max) {
  const c = await caches.open(name);
  const keys = await c.keys();
  await Promise.all(keys.slice(0, Math.max(0, keys.length - max)).map((k) => c.delete(k)));
}

async function keep(name, max, request, response) {
  const c = await caches.open(name);
  await c.put(request, response);
  await trim(name, max);
}

// A media element asks for parts of a file, so the saved copy is cut the same way.
async function play(request) {
  const hit = await (await caches.open(MUSIC)).match(request.url);
  if (!hit) return fetch(request);
  const blob = await hit.blob();
  const range = /bytes=(\d*)-(\d*)/.exec(request.headers.get('range') || '');
  const headers = { 'Content-Type': hit.headers.get('Content-Type') || 'audio/mpeg', 'Accept-Ranges': 'bytes' };
  if (!range) return new Response(blob, { headers: { ...headers, 'Content-Length': String(blob.size) } });
  const start = range[1] ? Number(range[1]) : Math.max(0, blob.size - Number(range[2]));
  const end = range[1] && range[2] ? Math.min(Number(range[2]), blob.size - 1) : blob.size - 1;
  return new Response(blob.slice(start, end + 1), {
    status: 206,
    headers: { ...headers, 'Content-Length': String(end - start + 1), 'Content-Range': `bytes ${start}-${end}/${blob.size}` },
  });
}

self.addEventListener('fetch', (e) => {
  const { request } = e;
  const url = new URL(request.url);
  if (request.method === 'GET' && request.destination === 'audio') { e.respondWith(play(request)); return; }
  if (request.method !== 'GET' || url.origin !== self.location.origin || request.headers.has('range')) return;
  const path = url.pathname.slice(BASE.length);
  if (/^((ru|zh)\/)?(api|settings|grandlivre)(\/|$)/.test(path)) return;

  if (request.mode === 'navigate') {
    e.respondWith(
      fetch(request)
        .then((r) => {
          if (r.ok) e.waitUntil(keep(PAGES, 80, request, r.clone()));
          return r;
        })
        .catch(async () => (await caches.match(request, { ignoreSearch: true })) || (await caches.match(BASE + (/^(ru|zh)(\/|$)/.test(path) ? path.slice(0, 2) + '/' : ''))) || Response.error()),
    );
  } else if (/\.(css|js|woff2|webp|jpg|png|svg|webmanifest)$/.test(url.pathname)) {
    e.respondWith(
      caches.match(request).then((hit) => hit || fetch(request).then((r) => {
        if (r.ok) e.waitUntil(keep(FILES, 250, request, r.clone()));
        return r;
      })),
    );
  }
});
