// One search for the whole site. The box in the header shows the best answers while someone types; Enter opens the
// search page with all of them. The list of what there is (/search-index.json) is taken only when someone starts to search.
import { finder } from '../lib/find';

type Row = [kind: string, path: string, en: string, ru: string, byEn: string, byRu: string, img: string, imgRu: string, more: string];
const form = document.querySelector<HTMLFormElement>('.header-search');
const input = document.querySelector<HTMLInputElement>('#book-search');
const page = document.querySelector<HTMLElement>('[data-search-page]');
const ru = document.documentElement.lang === 'ru', zh = document.documentElement.lang.startsWith('zh');
const base = document.documentElement.dataset.base ?? '/';
const KINDS: Record<string, [one: string, many: string]> = ru
  ? { book: ['Книга', 'Книги'], music: ['Музыка', 'Музыка'], painting: ['Картина', 'Картины'], poster: ['Плакат', 'Плакаты'], photo: ['Фото', 'Фото'], stamp: ['Марка', 'Марки'], postcard: ['Открытка', 'Открытки'], story: ['Оригинал', 'Оригиналы'] }
  : zh ? { book: ['图书', '图书'], music: ['音乐', '音乐'], painting: ['绘画', '绘画'], poster: ['海报', '海报'], photo: ['照片', '照片'], stamp: ['邮票', '邮票'], postcard: ['明信片', '明信片'], story: ['俄文原作', '俄文原作'] }
  : { book: ['Book', 'Books'], music: ['Music', 'Music'], painting: ['Painting', 'Paintings'], poster: ['Poster', 'Posters'], photo: ['Photo', 'Photos'], stamp: ['Stamp', 'Stamps'], postcard: ['Postcard', 'Postcards'], story: ['Original in Russian', 'Originals in Russian'] };

let index: Promise<(q: string) => Row[]> | undefined;
const load = () => (index ??= fetch(`${base}${zh ? 'zh/' : ''}search-index.json`).then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
  .then((rows: Row[]) => finder(rows, (r) => [`${r[2]} ${r[3]}`, `${r[4]} ${r[5]}`, `${r[8]} ${KINDS[r[0]].join(' ')}`], (r) => (r[0] === 'book' ? 1.3 : r[0] === 'music' ? 1.1 : 1)))
  .catch((e) => { index = undefined; throw e; }));

const href = (r: Row) => (r[0] === 'story' ? r[1] : `${base}${ru ? 'ru/' : zh ? 'zh/' : ''}${r[1].slice(1)}`);
const title = (r: Row) => (ru ? r[3] : r[2]);
const by = (r: Row) => (ru ? r[5] : r[4]);
function picture(r: Row) {
  if (r[0] === 'music') {
    const disc = document.createElement('span');
    disc.className = 'found-disc';
    disc.style.setProperty('--c', r[6]);
    return disc;
  }
  const img = new Image();
  img.loading = 'lazy';
  img.decoding = 'async';
  img.alt = '';
  img.referrerPolicy = 'no-referrer';
  if (r[6]) img.src = (ru && r[7]) || r[6];
  return img;
}
function answer(r: Row) {
  const a = document.createElement('a');
  a.href = href(r);
  if (r[0] === 'story') { a.target = '_blank'; a.rel = 'noopener noreferrer'; }
  const text = document.createElement('span'), name = document.createElement('b'), who = document.createElement('small');
  name.textContent = title(r);
  who.textContent = [KINDS[r[0]][0], by(r)].filter(Boolean).join(' · ');
  text.append(name, who);
  a.append(picture(r), text);
  return a;
}

// Opening the box: on a phone it takes the whole row, on a wider screen it grows out to the logo.
if (form && input) {
  const row = form.closest<HTMLElement>('.header-row')!;
  input.addEventListener('focus', () => {
    load().catch(() => {});
    const f = form.getBoundingClientRect(), l = row.querySelector('.logo')!.getBoundingClientRect(), r = row.getBoundingClientRect();
    const left = innerWidth < 720 ? r.left + parseFloat(getComputedStyle(row).paddingLeft) : l.right + 10;
    form.style.setProperty('--search-w', `${Math.round(Math.max(f.width, f.right - left))}px`);
  });
}

// ---- while typing, on every page except the search page
if (form && input && !page) {
  const drop = document.createElement('div');
  drop.className = 'found-drop';
  drop.hidden = true;
  form.append(drop);
  let turn = 0;
  const show = async () => {
    const mine = ++turn, q = input.value.trim();
    if (q.length < 2) { drop.hidden = true; return; }
    const find = await load().catch(() => undefined);
    if (mine !== turn || !find) return;
    const list = find(q);
    const all = document.createElement(list.length ? 'a' : 'p');
    all.className = 'found-all';
    all.textContent = list.length ? (ru ? `Все результаты: ${list.length}` : zh ? `全部结果：${list.length}` : `All results: ${list.length}`) : ru ? 'Ничего не найдено' : zh ? '什么也没找到' : 'Nothing found';
    if (list.length) (all as HTMLAnchorElement).href = `${form.action}?q=${encodeURIComponent(q)}`;
    drop.replaceChildren(...list.slice(0, 6).map(answer), all);
    drop.hidden = false;
  };
  input.addEventListener('input', show);
  input.addEventListener('focus', () => { if (input.value) show(); });
  form.addEventListener('focusout', (e) => { if (!form.contains(e.relatedTarget as Node)) drop.hidden = true; });
  // a press on an answer must not close the list before it is followed
  drop.addEventListener('mousedown', (e) => e.preventDefault());
  form.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { drop.hidden = true; input.blur(); return; }
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp' || drop.hidden) return;
    e.preventDefault();
    const stops = [input, ...drop.querySelectorAll<HTMLElement>('a')];
    const i = stops.indexOf(document.activeElement as HTMLInputElement);
    stops[(i + (e.key === 'ArrowDown' ? 1 : -1) + stops.length) % stops.length].focus();
  });
}

// ---- the search page
if (input && page) {
  const box = page.querySelector<HTMLInputElement>('[data-search-box]')!;
  const grid = page.querySelector<HTMLElement>('[data-search-results]')!;
  const chips = page.querySelector<HTMLElement>('[data-search-kinds]')!;
  const status = page.querySelector<HTMLElement>('[data-search-status]')!;
  const empty = page.querySelector<HTMLElement>('[data-search-empty]')!;
  const more = page.querySelector<HTMLButtonElement>('[data-search-more]')!;
  const STEP = 24;
  let found: Row[] = [], kind = '', shown = STEP, turn = 0;

  const draw = () => {
    const list = kind ? found.filter((r) => r[0] === kind) : found;
    grid.replaceChildren(...list.slice(0, shown).map((r) => { const li = document.createElement('li'); li.append(answer(r)); return li; }));
    more.hidden = list.length <= shown;
    for (const b of chips.querySelectorAll('button')) b.setAttribute('aria-pressed', String(b.dataset.kind === kind));
  };
  const kinds = () => {
    const have = Object.keys(KINDS).filter((k) => found.some((r) => r[0] === k));
    if (!have.includes(kind)) kind = '';
    const chip = (k: string, text: string, n: number) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'chip';
      b.dataset.kind = k;
      b.textContent = `${text} ${n}`;
      b.addEventListener('click', () => { kind = k; shown = STEP; draw(); });
      return b;
    };
    chips.replaceChildren(...(have.length > 1 ? [chip('', ru ? 'Всё' : zh ? '全部' : 'All', found.length), ...have.map((k) => chip(k, KINDS[k][1], found.filter((r) => r[0] === k).length))] : []));
  };
  more.addEventListener('click', () => {
    const at = shown;
    shown += STEP;
    draw();
    grid.children[at]?.querySelector('a')?.focus({ preventScroll: true });
  });

  // Nothing found: once the typing stops, the request is noted and the reader is told what will happen.
  const wish = page.querySelector<HTMLElement>('[data-wish]')!;
  const asked = new Set<string>();
  let timer: ReturnType<typeof setTimeout> | undefined;
  const clean = () => box.value.replace(/\s+/g, ' ').trim();
  page.querySelector('[data-wish-close]')!.addEventListener('click', () => (wish.hidden = true));
  box.closest('form')!.append(wish);
  const ask = async () => {
    const q = clean();
    if (q.length < 3 || asked.has(q.toLowerCase())) return;
    asked.add(q.toLowerCase());
    let quiet = false;
    try { quiet = localStorage.getItem('nostats') === '1'; } catch { /* storage is closed */ }
    const res = await fetch(`${base}api/wish`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ q, quiet }) }).catch(() => null);
    // no answer, a refused text, or the reader has typed on: say nothing
    if (res?.status !== 200 || clean() !== q) return;
    const p = ((await res.json()) as { protected?: { en: string; ru: string; from: number } }).protected;
    wish.querySelector('[data-wish-title]')!.textContent = (wish.dataset.title ?? '').replace('{q}', () => q);
    wish.querySelector('[data-wish-text]')!.textContent = p ? (wish.dataset.protected ?? '').replace('{author}', ru ? p.ru : p.en).replace('{year}', String(p.from)) : (wish.dataset.free ?? '');
    wish.hidden = false;
  };

  const run = async () => {
    const mine = ++turn, q = clean();
    clearTimeout(timer);
    wish.hidden = true;
    const url = new URL(location.href);
    if (q) url.searchParams.set('q', q);
    else url.searchParams.delete('q');
    history.replaceState(null, '', url);
    let find: ((q: string) => Row[]) | undefined;
    try { find = await load(); } catch { status.textContent = status.dataset.failed!; return; }
    if (mine !== turn) return;
    found = find(q);
    shown = STEP;
    kinds();
    draw();
    status.textContent = q ? (status.dataset.template ?? '').replace('{n}', String(found.length)) : '';
    empty.hidden = !q || found.length > 0;
    if (q && !found.length) timer = setTimeout(ask, 1500);
  };
  box.addEventListener('input', run);
  box.closest('form')!.addEventListener('submit', (e) => { e.preventDefault(); box.blur(); });
  box.value = new URL(location.href).searchParams.get('q') ?? '';
  if (box.value) run();
  else box.focus();
}
