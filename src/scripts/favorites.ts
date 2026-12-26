// Favourites: a heart on the cards and on the pages of books, paintings and music. Kept in this browser only.
export interface Favorite { path: string; title: string; sub: string; img: string }
const KEY = 'favorites';
const ru = document.documentElement.lang === 'ru';
const base = document.documentElement.dataset.base || '/';
const ITEM = /(?:^|\/)((?:book|paintings|music)\/[^/]+\/)$/;

export const favorites = (): Favorite[] => {
  try { return JSON.parse(localStorage.getItem(KEY) ?? '[]'); } catch { return []; }
};
const CHANGED = 'favorites-changed';
export const favoriteUrl = (f: Favorite) => `${base}${ru ? 'ru/' : ''}${f.path}`;
export const itemPath = (href: string) => new URL(href, location.href).pathname.match(ITEM)?.[1];

function toggle(item: Favorite) {
  const list = favorites();
  const rest = list.filter((f) => f.path !== item.path);
  try { localStorage.setItem(KEY, JSON.stringify(rest.length === list.length ? [item, ...list] : rest)); } catch { /* not remembered */ }
  dispatchEvent(new Event(CHANGED));
}

export function heart(item: Favorite, after?: () => void) {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'fav';
  const draw = () => {
    const on = favorites().some((f) => f.path === item.path);
    b.setAttribute('aria-pressed', String(on));
    b.dataset.ico = on ? 'heart-on' : 'heart';
    b.setAttribute('aria-label', `${ru ? (on ? 'Убрать из избранного' : 'В избранное') : on ? 'Remove from favourites' : 'Add to favourites'}: ${item.title}`);
    b.title = ru ? (on ? 'Убрать из избранного' : 'В избранное') : on ? 'Remove from favourites' : 'Add to favourites';
  };
  b.addEventListener('click', (e) => { e.preventDefault(); e.stopPropagation(); toggle(item); draw(); after?.(); });
  draw();
  // the same piece may have a heart on its card and in the player, also across the frame
  addEventListener(CHANGED, draw);
  addEventListener('storage', draw);
  return b;
}

// one "share" button: the phone's own sheet, or else the link is copied; the preview comes from the page itself
export function share(item: Favorite) {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'fav share';
  b.dataset.ico = 'share';
  b.title = ru ? 'Поделиться' : 'Share';
  b.setAttribute('aria-label', `${b.title}: ${item.title}`);
  b.addEventListener('click', async (e) => {
    e.preventDefault(); e.stopPropagation();
    const url = new URL(favoriteUrl(item), location.origin).href;
    try {
      if (navigator.share) { await navigator.share({ title: item.title, url }); return; }
      await navigator.clipboard.writeText(url);
      const done = document.createElement('span');
      done.className = 'copied';
      done.setAttribute('role', 'status');
      done.textContent = ru ? 'Ссылка скопирована' : 'Link copied';
      b.after(done);
      setTimeout(() => done.remove(), 2500);
    } catch { /* the sheet was closed */ }
  });
  return b;
}

const text = (root: ParentNode, selector: string) => root.querySelector(selector)?.textContent?.trim() ?? '';

// the cards on the shelves
for (const li of document.querySelectorAll<HTMLElement>('.grid > li')) {
  const path = [...li.querySelectorAll<HTMLAnchorElement>('a[href]')].map((a) => itemPath(a.href)).find(Boolean);
  if (!path) continue;
  li.classList.add('has-fav');
  const item = { path, title: li.dataset.title ?? text(li, 'h2, h3'), sub: li.dataset.author ?? '', img: li.querySelector('img')?.getAttribute('src') ?? '' };
  li.append(heart(item), share(item));
}

// the page of one book, painting or piece
const here = itemPath(location.href);
const title = document.querySelector('main h1');
if (here && title) {
  const img = document.querySelector('main img')?.getAttribute('src') ?? '';
  const sub = document.title.split(/[,·|]/)[1]?.trim() ?? '';
  const line = document.createElement('p');
  line.className = 'fav-line';
  const item = { path: here, title: title.textContent!.trim(), sub, img };
  line.append(heart(item), share(item));
  title.after(line);
}
