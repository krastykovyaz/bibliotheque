// Tells our own counter (src/pages/api/stat.ts) which page was opened and which button was pressed.
// No cookies. A browser that opened any page with ?nostats=1 is not counted (?nostats=0 counts it again).
const base = document.documentElement.dataset.base ?? '/';
const off = () => {
  try {
    const q = new URLSearchParams(location.search).get('nostats');
    if (q === '1') localStorage.setItem('nostats', '1');
    if (q === '0') localStorage.removeItem('nostats');
    return localStorage.getItem('nostats') === '1';
  } catch {
    return false;
  }
};

if (!off() && !navigator.webdriver) {
  const here = () => '/' + location.pathname.slice(base.length).replace(/^\//, '');
  // Where this visit came from (a flyer or the VK post), kept only while the tab is open, and whether
  // this browser is here for the first time. Neither is an identifier: they only pick which total grows.
  let f: string | undefined, n: 1 | undefined;
  try {
    const ref = new URLSearchParams(location.search).get('ref');
    if (ref) sessionStorage.setItem('from', ref);
    f = sessionStorage.getItem('from') ?? undefined;
    if (!localStorage.getItem('seen')) n = 1;
    localStorage.setItem('seen', '1');
  } catch {
    // storage is closed: the visit is counted without them
  }
  const send = (c?: string, b?: string, first?: 1) =>
    navigator.sendBeacon?.(`${base}api/stat`, new Blob([JSON.stringify({ p: here(), c, b, f, n: first })], { type: 'application/json' }));
  send(undefined, undefined, n);
  // a gift link that someone opened: only the fact and the book, never the names or words in the link
  if (/\/gift\//.test(here())) {
    const got = new URLSearchParams(location.hash.slice(1));
    if (got.get('b') || got.get('p')) send('gift-open', got.get('b') ?? undefined);
  }

  // For a visit from a flyer or a post: did the reader stay on the page (10 seconds in view) and
  // scroll past the first screen, or leave at once? Again only totals.
  if (f) {
    let seen = 0;
    const tick = setInterval(() => {
      if (document.visibilityState === 'visible' && ++seen === 10) { clearInterval(tick); send('stayed'); }
    }, 1000);
    const far = () => {
      if (scrollY < innerHeight / 2) return;
      removeEventListener('scroll', far);
      send('scrolled');
    };
    addEventListener('scroll', far, { passive: true });
  }

  // the first rule that matches names the button
  const rules: [string, string][] = [
    ['[data-season] a[href*="/gift/"]', 'season-gift'],
    ['[data-season] a', 'season-read'],
    ['a.card-link', 'cover'],
    ['a[download][href*="booklet"]', 'pdf-booklet'],
    ['a[download][href*="-a4"]', 'pdf-a4'],
    ['a[download]', 'pdf-screen'],
    ['.download summary', 'download-open'],
    ['details summary.btn', 'preview'],
    ['[data-play], a.watch-btn', 'listen'],
    ['button.play', 'music-play'],
    ['[data-copy]', 'gift-copy'],
    ['[data-send]', 'gift-share'],
    ['[data-see]', 'gift-see'],
    ['[data-postcard]', 'gift-postcard'],
    ['[data-download]', 'gift-download'],
    ['[data-save]', 'gift-download'],
    ['main a[href*="/gift/?book="]', 'give'],
    ['main a[href*="/read/"]', 'read'],
  ];
  document.addEventListener(
    'click',
    (e) => {
      const el = e.target as Element;
      const hit = rules.find(([sel]) => el.closest(sel));
      if (!hit) return;
      // on the front page and the gift page the book is not in the address
      const href = el.closest('a')?.getAttribute('href') ?? '';
      const book = href.match(/\/book\/([a-z0-9-]+)\//)?.[1] ?? href.match(/[?&]book=([a-z0-9-]+)/)?.[1] ?? document.querySelector<HTMLInputElement>('[data-gift] [name="b"]')?.value;
      send(hit[1], book);
    },
    true,
  );
}
