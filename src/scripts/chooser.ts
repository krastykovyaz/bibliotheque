// Choosing a present by its picture: twelve at a time, a search that forgives mistakes, and the chosen one alone
// once it is picked. "Not sure what to give?" narrows the same pictures down (event "gift-suggest" with the ids).
import { finder } from '../lib/find';
export interface Choice { id: string; title: string; by: string; img?: string; c?: string }

export function chooser(items: Choice[], current: () => string, pick: (id: string) => void, chosen: boolean) {
  const root = document.querySelector<HTMLElement>('[data-chooser]')!;
  const q = <T extends HTMLElement = HTMLElement>(s: string) => root.querySelector<T>(s)!;
  const list = q('[data-chooser-list]'), find = q<HTMLInputElement>('[data-chooser-find]'), more = q<HTMLButtonElement>('[data-chooser-more]'), again = q<HTMLButtonElement>('[data-chooser-again]');
  const search = finder(items, (x) => [x.title, x.by]);
  const STEP = 12;
  let shown = STEP, suggested: Choice[] | undefined;

  function draw() {
    const all = find.value.trim() ? search(find.value) : suggested ?? items;
    list.replaceChildren(...all.slice(0, shown).map((x) => {
      const li = document.createElement('li'), b = document.createElement('button'), name = document.createElement('span');
      b.type = 'button';
      b.title = b.ariaLabel = `${x.title}, ${x.by}`;
      b.setAttribute('aria-pressed', String(x.id === current()));
      let pic: HTMLElement;
      if (x.img) {
        const img = new Image();
        Object.assign(img, { loading: 'lazy', decoding: 'async', alt: '', referrerPolicy: 'no-referrer', src: x.img });
        pic = img;
      } else {
        pic = document.createElement('i');
        pic.style.setProperty('--c', x.c ?? '');
      }
      name.textContent = x.title;
      b.append(pic, name);
      b.addEventListener('click', () => { pick(x.id); open(false); root.scrollIntoView({ block: 'start', behavior: 'smooth' }); again.focus({ preventScroll: true }); });
      li.append(b);
      return li;
    }));
    more.hidden = all.length <= shown;
    q('[data-chooser-none]').hidden = all.length > 0;
  }
  function open(on: boolean) {
    q('[data-chooser-open]').hidden = !on;
    q('[data-chooser-chosen]').hidden = on;
    again.hidden = on;
    if (on) draw();
  }
  find.addEventListener('input', (e) => { e.stopPropagation(); shown = STEP; draw(); });
  find.addEventListener('keydown', (e) => { if (e.key === 'Enter') e.preventDefault(); });
  more.addEventListener('click', () => { const at = shown; shown += STEP; draw(); list.children[at]?.querySelector('button')?.focus({ preventScroll: true }); });
  again.addEventListener('click', () => { open(true); find.focus({ preventScroll: true }); });
  addEventListener('gift-suggest', (e) => {
    const ids = (e as CustomEvent<string[]>).detail;
    suggested = ids.length ? ids.map((id) => items.find((x) => x.id === id)).filter((x) => x !== undefined) : undefined;
    find.value = '';
    shown = STEP;
    draw();
  });
  open(!chosen);
}
