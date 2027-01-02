// Favourites: a heart on the cards and on the pages of books, paintings and music. Kept in this browser only.
export interface Favorite { path: string; title: string; sub: string; img: string }
const KEY = 'favorites';
const ru = document.documentElement.lang === 'ru';
const zh = document.documentElement.lang.startsWith('zh');
const base = document.documentElement.dataset.base || '/';
const ITEM = /(?:^|\/)((?:book|paintings|music|posters|photos|stamps|postcards|ballet)\/[^/]+\/)$/;

export const favorites = (): Favorite[] => {
  try { return JSON.parse(localStorage.getItem(KEY) ?? '[]'); } catch { return []; }
};
const CHANGED = 'favorites-changed';
export const favoriteUrl = (f: Favorite) => `${base}${ru ? 'ru/' : zh ? 'zh/' : ''}${f.path}`;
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
    if (zh) { b.title = on ? '取消收藏' : '收藏'; b.setAttribute('aria-label', `${b.title}：${item.title}`); }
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
  b.title = ru ? 'Поделиться' : zh ? '分享' : 'Share';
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
      done.textContent = ru ? 'Ссылка скопирована' : zh ? '链接已复制' : 'Link copied';
      b.after(done);
      setTimeout(() => done.remove(), 2500);
    } catch { /* the sheet was closed */ }
  });
  return b;
}

// "give as a present": the gift page of this kind, with the work already chosen
function gift(path: string, title: string) {
  const [kind, id] = path.split('/');
  const a = document.createElement('a');
  a.className = 'fav gift';
  a.dataset.ico = 'gift';
  a.href = `${base}${ru ? 'ru/' : zh ? 'zh/' : ''}gift/${kind === 'book' ? '?book=' : kind === 'paintings' ? 'painting/?w=' : kind === 'posters' ? 'poster/?w=' : kind === 'photos' ? 'photo/?w=' : kind === 'stamps' ? 'stamp/?w=' : kind === 'postcards' ? 'postcard/?w=' : kind === 'ballet' ? 'poster/?w=' : 'music/?w='}${id}`;
  a.title = ru ? 'Подарить' : zh ? '赠送' : 'Give as a present';
  a.setAttribute('aria-label', `${a.title}: ${title}`);
  return a;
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

// on book, music and picture cards the actions (heart, save, share) hide behind three dots
function menus() {
  const ru = document.documentElement.lang.startsWith('ru');
  for (const li of document.querySelectorAll<HTMLElement>('.grid > li')) {
    const links = [...li.querySelectorAll<HTMLAnchorElement>('a[href]')];
    const paths = links.map((a) => itemPath(a.href));
    const path = paths.find((p) => p && /^(book|music|paintings|posters|photos|stamps|postcards|ballet)\//.test(p));
    if (!path || li.querySelector('.dots')) continue;
    const items = li.querySelectorAll<HTMLElement>(':scope > .fav, :scope > .save');
    if (!items.length) continue;
    const dots = document.createElement('button');
    dots.type = 'button';
    dots.className = 'dots';
    dots.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></svg>';
    dots.setAttribute('aria-label', ru ? 'Действия' : zh ? '操作' : 'Actions');
    const menu = document.createElement('div');
    menu.className = 'dots-menu';
    // heart, save, gift, share
    menu.append(...[...items, gift(path, li.dataset.title ?? '')].sort((a, b) => rank(a) - rank(b)));
    const open = (on: boolean) => { menu.hidden = !on; dots.setAttribute('aria-expanded', String(on)); };
    dots.addEventListener('click', (e) => { e.preventDefault(); e.stopPropagation(); open(menu.hidden); });
    document.addEventListener('click', (e) => { if (!menu.hidden && !li.contains(e.target as Node)) open(false); });
    li.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { open(false); dots.focus(); } });
    open(false);
    li.append(dots, menu);
  }
}
const rank = (el: HTMLElement) => ['save', 'gift', 'share'].findIndex((c) => el.classList.contains(c)) + 1;

// after every script has run, so that the save button of the music cards is there too
if (document.readyState === 'complete') menus(); else addEventListener('DOMContentLoaded', menus);
