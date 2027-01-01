// The record tiles and the page of one piece: their buttons drive the site's one player and show what it does.
import { player, clock, type State, type Track } from './player';
import { offline } from './offline';

offline();

const buttons = () => [...document.querySelectorAll<HTMLButtonElement>('.record .play')];
const track = (b: HTMLButtonElement): Track => ({ src: b.dataset.src!, name: b.dataset.name!, who: b.dataset.who!, performer: b.dataset.performer ?? '', path: b.dataset.path });
// What plays next: on the page of one piece all of them, on the shelf the records as they stand when Play is pressed.
const queue = (): Track[] => {
  const all = document.querySelector<HTMLElement>('[data-queue]');
  if (all) return JSON.parse(all.dataset.queue!);
  const place = (b: HTMLElement) => Number(b.closest('li')!.style.order) || 0; // as sorted, the other pages of the list included
  return buttons().sort((a, b) => place(a) - place(b)).map(track);
};
let dragging = false;

const stop = player.subscribe((s: State) => {
  for (const play of buttons()) {
    const record = play.closest('.record')!;
    const mine = play.dataset.src === s.src;
    const seek = record.querySelector<HTMLElement>('.seek')!;
    play.dataset.ico = mine && s.playing ? 'pause' : 'play';
    record.classList.toggle('playing', mine && s.playing);
    seek.hidden = !mine;
    if (!mine) continue;
    if (!dragging) seek.querySelector('input')!.value = String(s.duration ? Math.round((s.time / s.duration) * 1000) : 0);
    seek.querySelector('.time')!.textContent = `${clock(s.time)} / ${clock(s.duration)}`;
  }
});
addEventListener('pagehide', stop);

document.addEventListener('input', (e) => {
  const el = e.target as HTMLInputElement;
  if (!el.matches('.record .seek input')) return;
  dragging = true;
  player.seek(Number(el.value) / 1000);
});
document.addEventListener('change', (e) => { if ((e.target as HTMLElement).matches('.record .seek input')) dragging = false; });
document.addEventListener('click', (e) => {
  const el = e.target as HTMLElement;
  const play = el.closest<HTMLButtonElement>('.record .play');
  if (play) play.dataset.src === player.state().src ? player.toggle() : player.play(queue(), play.dataset.src!);
  else if (el.closest('[data-all]')) { const list = queue(); if (list.length) player.play(list, list[0].src, true); }
});
