// Offline support for the installed app. Pages: the network first, the saved copy when there is none.
// Pictures, styles and scripts: the saved copy first. Audio, video, PDFs and the server routes are left to the network.
const VERSION = 'v1';
const PAGES = 'pages-' + VERSION;
const FILES = 'files-' + VERSION;
const BASE = new URL('./', self.location).pathname;

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(PAGES).then((c) => c.addAll([BASE, BASE + 'ru/'])).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== PAGES && k !== FILES).map((k) => caches.delete(k))))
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

self.addEventListener('fetch', (e) => {
  const { request } = e;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== self.location.origin || request.headers.has('range')) return;
  const path = url.pathname.slice(BASE.length);
  if (/^(ru\/)?(api|settings|grandlivre)(\/|$)/.test(path)) return;

  if (request.mode === 'navigate') {
    e.respondWith(
      fetch(request)
        .then((r) => {
          if (r.ok) e.waitUntil(keep(PAGES, 80, request, r.clone()));
          return r;
        })
        .catch(async () => (await caches.match(request, { ignoreSearch: true })) || (await caches.match(BASE + (path.startsWith('ru') ? 'ru/' : ''))) || Response.error()),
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
