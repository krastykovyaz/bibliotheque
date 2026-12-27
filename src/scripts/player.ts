// One music player for the whole site. While it plays, links open in a frame that covers the page above the player,
// so the page that holds the sound is never left. A page inside that frame talks to the player of the page around it.
import { member as isMember } from './member';
import { favoriteUrl, heart, share } from './favorites';
import { canSave, saveButton } from './offline';

export interface Track { src: string; name: string; who: string; performer: string; path?: string }
export interface State { src: string; playing: boolean; time: number; duration: number }
export interface Player {
  // card: show the player bar at once; a record played on its own page does without it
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

  // a heart, "save for offline" and "share" for the recording on show, beside the seek bar
  const marks = document.createElement('span');
  marks.className = 'deck-marks';
  q('.deck-seek').append(marks);
  const keep = canSave() ? saveButton(() => queue[at]?.src ?? '') : null;
  const mark = () => {
    const t = queue[at];
    const item = t?.path ? { path: t.path, title: t.name, sub: t.who, img: '' } : null;
    marks.replaceChildren(item ? heart(item) : '', keep?.button ?? '', item ? share(item) : '');
    void keep?.redraw();
  };

  // --- for a reader connected to Grandlivre: shuffle does not repeat, and the music goes on from where it stopped ---
  // (kept in this browser; nothing about what was heard is sent anywhere)
  const MEMORY = 'player-memory';
  interface Memory { src: string; time: number; heard: string[]; shuffle: boolean }
  let member = false, saved = 0;
  const memory = (): Memory => {
    try { return { src: '', time: 0, heard: [], shuffle: false, ...JSON.parse(localStorage.getItem(MEMORY) ?? '{}') }; } catch { return { src: '', time: 0, heard: [], shuffle: false }; }
  };
  const remember = (part: Partial<Memory>) => {
    if (!member) return;
    try { localStorage.setItem(MEMORY, JSON.stringify({ ...memory(), ...part })); } catch { /* not remembered */ }
  };
  const keepPlace = () => { if (at >= 0 && audio.currentTime > 0) remember({ src: queue[at].src, time: audio.currentTime }); };
  isMember.then((yes) => {
    member = yes;
    if (member) shuffle.setAttribute('aria-pressed', String(memory().shuffle));
  });

  const state = (): State => ({ src: queue[at]?.src ?? '', playing: at >= 0 && !audio.paused, time: audio.currentTime, duration: audio.duration });
  const tell = () => {
    const s = state();
    main.dataset.ico = s.playing ? 'pause' : 'play';
    deck.classList.toggle('playing', s.playing);
    if (!dragging) bar.value = String(s.duration ? Math.round((s.time / s.duration) * 1000) : 0);
    time.textContent = `${clock(s.time)} / ${clock(s.duration)}`;
    // a page that has been left in the frame can no longer be drawn on
    for (const render of listeners) try { render(s); } catch { listeners.delete(render); }
  };
  for (const e of ['play', 'pause', 'timeupdate', 'loadedmetadata']) audio.addEventListener(e, tell);
  audio.addEventListener('playing', () => (failures = 0));
  audio.addEventListener('timeupdate', () => { if (Math.abs(audio.currentTime - saved) >= 5) { saved = audio.currentTime; keepPlace(); } });
  audio.addEventListener('pause', keepPlace);
  addEventListener('pagehide', keepPlace);

  function start(i: number, keepBack = true) {
    if (keepBack && at >= 0 && i !== at) heard.push(at);
    at = i;
    if (wanted || frame) reveal();
    const track = queue[at];
    // the names lead to the page of this recording
    for (const [where, words] of [['[data-now]', track.name], ['[data-who]', track.who], ['[data-performer]', track.performer]]) {
      if (!track.path) { q(where).textContent = words; continue; }
      const a = document.createElement('a');
      a.href = favoriteUrl({ path: track.path, title: track.name, sub: track.who, img: '' });
      a.textContent = words;
      q(where).replaceChildren(a);
    }
    q('[data-label]').textContent = track.who;
    deck.title = `${track.name} · ${track.who}`;
    mark();
    const before = memory();
    audio.src = track.src;
    // the recording that was broken off goes on from the same second
    if (member && before.src === track.src && before.time > 5) audio.addEventListener('loadedmetadata', () => {
      if (audio.src.endsWith(track.src) || audio.currentSrc.endsWith(track.src)) { if (before.time < audio.duration - 5) audio.currentTime = before.time; }
    }, { once: true });
    remember({ src: track.src, time: before.src === track.src ? before.time : 0, heard: [...new Set([...before.heard, track.src])] });
    audio.play().catch(tell);
    if ('mediaSession' in navigator) navigator.mediaSession.metadata = new MediaMetadata({ title: track.name, artist: track.who });
    tell();
  }
  function reveal() {
    if (!deck.hidden) return;
    deck.hidden = false;
    document.body.classList.add('has-deck'); // the bar at the top: the page and the frame move down by its height
  }
  function next() {
    if (!queue.length) return;
    let i = at + 1;
    if (shuffle.getAttribute('aria-pressed') === 'true' && queue.length > 1) {
      let fresh = queue.map((_, n) => n).filter((n) => n !== at);
      if (member) {
        const played = new Set(memory().heard);
        const unheard = fresh.filter((n) => !played.has(queue[n].src));
        if (unheard.length) fresh = unheard;
        else remember({ heard: [] }); // all have been heard: a new round
      }
      i = fresh[Math.floor(Math.random() * fresh.length)];
    }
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
  shuffle.addEventListener('click', () => {
    const on = shuffle.getAttribute('aria-pressed') !== 'true';
    shuffle.setAttribute('aria-pressed', String(on));
    remember({ shuffle: on });
  });
  bar.addEventListener('input', () => { dragging = true; seek(Number(bar.value) / 1000); });
  bar.addEventListener('change', () => (dragging = false));
  q('[data-close]').addEventListener('click', () => {
    keepPlace();
    audio.pause();
    at = -1;
    wanted = false;
    deck.hidden = true;
    document.body.classList.remove('has-deck');
    tell();
    if (frame) location.reload(); // the address is already that of the page on show
  });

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
    play(list, src, card = false) {
      queue = list; wanted ||= card; heard.length = 0;
      // "play all": a connected reader goes on with the recording heard last
      const last = card && member ? list.findIndex((t) => t.src === memory().src) : -1;
      const i = last >= 0 ? last : list.findIndex((t) => t.src === src);
      if (i >= 0) { at = -1; start(i, false); }
    },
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
