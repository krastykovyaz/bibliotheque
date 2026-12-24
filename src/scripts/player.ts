// One music player for the whole site. While it plays, links open in a frame that covers the page above the player,
// so the page that holds the sound is never left. A page inside that frame talks to the player of the page around it.
export interface Track { src: string; name: string; who: string; performer: string }
export interface State { src: string; playing: boolean; time: number; duration: number }
export interface Player {
  // card: show the floating player at once; a record played on its own page does without it
  play(queue: Track[], src: string, card?: boolean): void;
  toggle(): void;
  seek(part: number): void;
  state(): State;
  subscribe(render: (s: State) => void): () => void;
}
declare global { interface Window { musicPlayer?: Player } }

export const clock = (t: number) => (Number.isFinite(t) ? `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}` : '…');

function around(): Player | undefined {
  try { return window.parent !== window ? window.parent.musicPlayer : undefined; } catch { return undefined; }
}

function create(): Player {
  const deck = document.querySelector<HTMLElement>('[data-deck]')!;
  const q = <T extends HTMLElement = HTMLElement>(s: string) => deck.querySelector<T>(s)!;
  const main = q<HTMLButtonElement>('[data-toggle]'), shuffle = q<HTMLButtonElement>('[data-shuffle]');
  const bar = q<HTMLInputElement>('input'), time = q('.time');
  const audio = new Audio();
  const listeners = new Set<(s: State) => void>();
  const heard: number[] = []; // for "previous"
  let queue: Track[] = [], at = -1, failures = 0, dragging = false, wanted = false;
  let frame: HTMLIFrameElement | null = null;

  const state = (): State => ({ src: queue[at]?.src ?? '', playing: at >= 0 && !audio.paused, time: audio.currentTime, duration: audio.duration });
  const tell = () => {
    const s = state();
    main.textContent = s.playing ? '❚❚' : '▶';
    deck.classList.toggle('playing', s.playing);
    if (!dragging) bar.value = String(s.duration ? Math.round((s.time / s.duration) * 1000) : 0);
    time.textContent = `${clock(s.time)} / ${clock(s.duration)}`;
    // a page that has been left in the frame can no longer be drawn on
    for (const render of listeners) try { render(s); } catch { listeners.delete(render); }
  };
  for (const e of ['play', 'pause', 'timeupdate', 'loadedmetadata']) audio.addEventListener(e, tell);
  audio.addEventListener('playing', () => (failures = 0));

  function start(i: number, remember = true) {
    if (remember && at >= 0 && i !== at) heard.push(at);
    at = i;
    if (wanted || frame) reveal();
    const track = queue[at];
    q('[data-now]').textContent = track.name;
    q('[data-who]').textContent = track.who;
    q('[data-label]').textContent = track.who;
    q('[data-performer]').textContent = track.performer;
    deck.title = `${track.name} · ${track.who}`;
    audio.src = queue[at].src;
    audio.play().catch(tell);
    if ('mediaSession' in navigator) navigator.mediaSession.metadata = new MediaMetadata({ title: track.name, artist: track.who });
    tell();
  }
  function reveal() {
    if (!deck.hidden) return;
    deck.hidden = false;
    restore();
  }
  function next() {
    if (!queue.length) return;
    let i = at + 1;
    if (shuffle.getAttribute('aria-pressed') === 'true' && queue.length > 1) do i = Math.floor(Math.random() * queue.length); while (i === at);
    start(i % queue.length); // after the last one, the first again
  }
  function previous() {
    if (audio.currentTime > 3) { audio.currentTime = 0; return; } // first back to the beginning of this one
    if (queue.length) start(heard.pop() ?? (at - 1 + queue.length) % queue.length, false);
  }
  const toggle = () => void (audio.paused ? audio.play().catch(tell) : audio.pause());
  const seek = (part: number) => { if (audio.duration) audio.currentTime = part * audio.duration; };

  audio.addEventListener('ended', next);
  // a recording that does not load is passed over, but not for ever
  audio.addEventListener('error', () => { if (++failures < queue.length) next(); });
  if ('mediaSession' in navigator) {
    navigator.mediaSession.setActionHandler('nexttrack', next);
    navigator.mediaSession.setActionHandler('previoustrack', previous);
  }
  main.addEventListener('click', toggle);
  q('[data-next-track]').addEventListener('click', next);
  q('[data-prev]').addEventListener('click', previous);
  shuffle.addEventListener('click', () => shuffle.setAttribute('aria-pressed', String(shuffle.getAttribute('aria-pressed') !== 'true')));
  bar.addEventListener('input', () => { dragging = true; seek(Number(bar.value) / 1000); });
  bar.addEventListener('change', () => (dragging = false));
  q('[data-close]').addEventListener('click', () => {
    audio.pause();
    at = -1;
    wanted = false;
    deck.hidden = true;
    tell();
    if (frame) location.reload(); // the address is already that of the page on show
  });

  // --- pulled by its corner the card grows: the whole title, the performer, and the composer on the record ---
  const corner = q('[data-corner]');
  const SMALL = 272, BIG = 310; // its own width, and the width from which the large record is shown
  function size(width: number) {
    // never wider than the screen, nor so large that the buttons would leave it at the bottom
    const most = Math.max(SMALL, Math.min(480, innerWidth - 8, (innerHeight - 210) / 0.55));
    const w = Math.round(Math.max(SMALL, Math.min(width, most)));
    deck.style.width = w > SMALL ? `${w}px` : '';
    deck.classList.toggle('big', w >= BIG);
  }
  let pull: { x: number; y: number; width: number } | null = null;
  corner.addEventListener('pointerdown', (e) => {
    e.stopPropagation(); // pulling the corner is not moving the card
    const box = deck.getBoundingClientRect();
    place(box.left, box.top);
    pull = { x: e.clientX, y: e.clientY, width: box.width };
    corner.setPointerCapture(e.pointerId);
  });
  corner.addEventListener('pointermove', (e) => {
    if (!pull) return;
    // sideways or downwards, whichever is further: at the right edge of the screen only "down" is left
    const dx = e.clientX - pull.x, dy = e.clientY - pull.y;
    size(pull.width + (Math.abs(dx) > Math.abs(dy) ? dx : dy));
    place(deck.offsetLeft, deck.offsetTop);
  });
  for (const end of ['pointerup', 'pointercancel']) corner.addEventListener(end, (e) => {
    e.stopPropagation();
    if (!pull) return;
    pull = null;
    try {
      localStorage.setItem('deck-width', String(deck.offsetWidth));
      localStorage.setItem(KEY, JSON.stringify({ x: deck.offsetLeft, y: deck.offsetTop }));
    } catch { /* not remembered */ }
  });

  // --- dragging the card out of the way; the place is remembered in this browser ---
  const KEY = 'deck-place';
  function place(left: number, top: number) {
    const x = Math.max(4, Math.min(left, innerWidth - deck.offsetWidth - 4));
    const y = Math.max(4, Math.min(top, innerHeight - deck.offsetHeight - 4));
    Object.assign(deck.style, { left: `${x}px`, top: `${y}px`, right: 'auto' });
  }
  function restore() {
    try {
      size(Number(localStorage.getItem('deck-width')) || SMALL);
      const at = JSON.parse(localStorage.getItem(KEY) ?? 'null');
      if (at) place(at.x, at.y);
    } catch { /* private window: the card stays in its usual corner */ }
  }
  let grip: { x: number; y: number } | null = null;
  deck.addEventListener('pointerdown', (e) => {
    if ((e.target as HTMLElement).closest('button, input, [data-corner]')) return;
    const box = deck.getBoundingClientRect();
    grip = { x: e.clientX - box.left, y: e.clientY - box.top };
    deck.setPointerCapture(e.pointerId);
    deck.classList.add('dragged');
  });
  deck.addEventListener('pointermove', (e) => { if (grip) place(e.clientX - grip.x, e.clientY - grip.y); });
  for (const end of ['pointerup', 'pointercancel']) deck.addEventListener(end, () => {
    if (!grip) return;
    grip = null;
    deck.classList.remove('dragged');
    const box = deck.getBoundingClientRect();
    try { localStorage.setItem(KEY, JSON.stringify({ x: box.left, y: box.top })); } catch { /* not remembered */ }
  });
  addEventListener('resize', () => { if (!deck.hidden && deck.style.left) place(deck.offsetLeft, deck.offsetTop); });

  // --- moving about the site while the music plays ---
  // a record paused on its own page, with no card up, does not hold the page
  const going = () => at >= 0 && (!deck.hidden || !audio.paused);
  function show(url: string) {
    reveal(); // away from the records, the card is the only way to stop the music
    if (frame) { frame.contentWindow!.location.assign(url); return; }
    history.pushState({ shell: true }, '', url);
    frame = document.createElement('iframe');
    frame.className = 'shell-frame';
    frame.title = document.title;
    frame.addEventListener('load', () => {
      const inner = frame?.contentWindow;
      if (!inner || inner.location.href === 'about:blank') return;
      history.replaceState({ shell: true }, '', inner.location.href);
      document.title = inner.document.title;
    });
    frame.src = url;
    document.body.append(frame);
    document.body.classList.add('in-shell');
  }
  // back to where the music was started
  addEventListener('popstate', () => { if (frame && !history.state?.shell) location.reload(); });

  document.addEventListener('click', (e) => {
    if (!going() || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = (e.target as HTMLElement).closest<HTMLAnchorElement>('a[href]');
    if (!a || a.target || a.hasAttribute('download')) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin) { a.target = '_blank'; a.rel = 'noopener noreferrer'; return; }
    if (url.pathname === location.pathname && url.hash) return;
    e.preventDefault();
    show(url.href);
  });
  document.addEventListener('submit', (e) => {
    const form = e.target as HTMLFormElement;
    if (!going() || e.defaultPrevented || form.method !== 'get' || !form.action) return;
    const url = new URL(form.action);
    url.search = String(new URLSearchParams(new FormData(form) as any));
    e.preventDefault();
    show(url.href);
  });

  return {
    play(list, src, card = false) { queue = list; wanted ||= card; heard.length = 0; const i = list.findIndex((t) => t.src === src); if (i >= 0) { at = -1; start(i, false); } },
    toggle,
    seek,
    state,
    subscribe(render) { listeners.add(render); render(state()); return () => void listeners.delete(render); },
  };
}

const outer = around();
export const player: Player = outer ?? create();
window.musicPlayer = player;
// In the frame, a link to another site opens its own tab: most sites refuse to be shown inside a frame.
if (outer) document.addEventListener('click', (e) => {
  const a = (e.target as HTMLElement).closest<HTMLAnchorElement>('a[href]');
  if (a && new URL(a.href, location.href).origin !== location.origin) { a.target = '_blank'; a.rel = 'noopener noreferrer'; }
});
