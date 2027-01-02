// Which figure a present is wrapped in: the matryoshka (Booka) or one of the others (the lucky cat, the Nutcracker…).
// The giver chooses it next to "What to give"; the choice travels in the gift link after "#" as h=<figure>, so the
// recipient sees the same figure.
interface Words { noun?: string; push: string; with?: string; acc?: string; nom?: string; next?: string; three?: string }
interface Figure { still: string; beckon: string; ms: number; back: boolean; words: Words }
const col = document.querySelector<HTMLElement>('.gift-col')!;
const pick = col.querySelector<HTMLElement>('[data-wrap]')!;
const doll = pick.dataset.doll!;
const figures: Record<string, Figure> = JSON.parse(pick.dataset.heroes!);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const got = new URLSearchParams(location.hash.slice(1));
const stored = () => { try { return localStorage.getItem('gift-wrap') ?? localStorage.getItem('booka-hero'); } catch { return null; } };
// a received link decides for itself; otherwise the last choice, or the helper chosen in the settings
let kind = (got.has('b') || got.has('p') ? got.get('h') : stored()) ?? '';
const figure = () => figures[kind];

// A pushed figure moves once. A new address for every push starts the moving picture from its beginning; both
// buttons of one figure share it.
const moves = new Map<string, Promise<Blob>>();
const load = (f: Figure) => moves.get(f.beckon) ?? moves.set(f.beckon, fetch(f.beckon).then((r) => r.blob())).get(f.beckon)!;
new MutationObserver((changes) => {
  for (const { target } of changes) {
    const el = target as HTMLElement, f = figure();
    if (!f || calm || !el.matches('[data-nest].open')) continue;
    if (el.dataset.beckoned) continue;
    el.dataset.beckoned = '1';
    load(f).then(async (blob) => {
      const url = URL.createObjectURL(blob);
      // the moving picture is made ready first, so the figure never blinks out of sight while it is swapped
      const ready = new Image();
      ready.src = url;
      await ready.decode().catch(() => {});
      const imgs = el.querySelectorAll<HTMLImageElement>('.half img');
      imgs.forEach((img) => (img.src = url));
      if (f.back) setTimeout(() => imgs.forEach((img) => (img.src = f.still)), f.ms); // a looping picture is stopped after one turn
    });
  }
}).observe(col, { subtree: true, attributes: true, attributeFilter: ['class'] });

const russian = document.documentElement.lang === 'ru';
const chinese = document.documentElement.lang.startsWith('zh');
function words(): [RegExp, string][] {
  const w = figure()?.words;
  if (!w) return [];
  if (chinese) return [[/打开套娃/g, w.push], [/套娃/g, w.noun!]];
  return russian
    ? [[/Открыть матрёшку/g, w.push], [/в матрёшке/g, w.with!], [/Следующая матрёшка/g, w.next!], [/три матрёшки/g, w.three!], [/матрёшку/g, w.acc!], [/матрёшка/g, w.nom!]]
    : [[/Open the matryoshka/g, w.push], [/in a matryoshka/g, `with the ${w.noun}`], [/matryoshka/g, w.noun!]];
}
const original = new WeakMap<Node, string>();
const say = (text: string) => words().reduce((t, [from, to]) => t.replace(from, to), text);
// only the page's own words are renamed, never what the giver has written
const OWN = 'h1, [data-intro], [data-hint], [data-next], [data-open], [data-open-doll]';

export function dress() {
  const f = figure();
  col.className = col.className.replace(/\bw-\S+/g, '').trim();
  col.classList.toggle('cat-wrap', !!f); // "cat-wrap": any figure that is one whole picture
  if (f) col.classList.add(`w-${kind}`);
  if (f && !calm) load(f);
  col.querySelectorAll<HTMLImageElement>('.half img, .seal img').forEach((img) => (img.src = f ? f.still : doll));
  col.querySelectorAll<HTMLElement>('[data-doll-src]').forEach((el) => (el.dataset.dollSrc = f ? f.still : doll));
  col.querySelectorAll(OWN).forEach((el) => el.childNodes.forEach((node) => {
    if (node.nodeType !== Node.TEXT_NODE) return;
    if (!original.has(node)) original.set(node, node.textContent!);
    node.textContent = say(original.get(node)!);
  }));
  col.querySelectorAll<HTMLElement>('[data-doll][aria-label]').forEach((el) => {
    el.dataset.label ??= el.getAttribute('aria-label')!;
    el.setAttribute('aria-label', say(el.dataset.label));
  });
}

export const wrapParam = (p: URLSearchParams) => { if (figure()) p.set('h', kind); return p; };

// The link to send. A messenger draws its preview from the address alone and never sees what follows "#", so a
// lucky-cat present lives at /cat/gift/…, a copy of the page with the cat on its preview.
export function giftLink(p: URLSearchParams) {
  const path = location.pathname.replace('/cat/gift', '/gift');
  return `${location.origin}${kind === 'cat' && figure() ? path.replace('/gift', '/cat/gift') : path}#${wrapParam(p)}`;
}

// call once with the page's own redraw, which rebuilds the gift link
export function wrapper(redraw: () => void) {
  pick.querySelectorAll<HTMLInputElement>('input').forEach((input) => {
    input.checked = input.value === (figure() ? kind : 'booka');
    input.addEventListener('change', (e) => {
      e.stopPropagation();
      kind = input.value;
      try { localStorage.setItem('gift-wrap', input.value); } catch {}
      dress();
      redraw();
    });
  });
  pick.addEventListener('input', (e) => e.stopPropagation());
  dress();
  redraw();
}

// From one lucky cat to the next: the one before is not shown at all. Only the next, smaller cat appears, far
// back, and jumps forward to its place.
export function catJump(old: HTMLElement | null, nest: HTMLElement) {
  old?.remove();
  // the cat is there from the first instant: the frame is never empty
  nest.animate([
    { transform: 'translateY(-90px) scale(0.55)', easing: 'ease-out' },
    { transform: 'translateY(-125px) scale(0.8)', offset: 0.45, easing: 'ease-in' },
    { transform: 'translateY(0) scale(1.08, 0.92)', offset: 0.82 },
    { transform: 'none' },
  ], { duration: 1500, fill: 'backwards' });
}
