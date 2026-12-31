// The gift journal: the gifts made in this browser, newest first. Kept in localStorage only, nothing is sent.
export interface Gift { url: string; title: string; to: string; at: number }
const KEY = 'gift-journal';
export function journal(): Gift[] {
  try { const list = JSON.parse(localStorage.getItem(KEY) ?? '[]'); return Array.isArray(list) ? list : []; } catch { return []; }
}
// A present the person decided not to give is taken off the list.
export function drop(url: string) {
  try { localStorage.setItem(KEY, JSON.stringify(journal().filter((g) => g.url !== url))); } catch {}
}
// A gift is written down when its link is taken: copied, looked at or downloaded as a card.
document.addEventListener('click', (e) => {
  if (!(e.target instanceof Element) || !e.target.closest('[data-copy], [data-see], [data-postcard], [data-download]')) return;
  const url = document.querySelector<HTMLInputElement>('[data-link]')?.value;
  if (!url) return;
  const title = document.querySelector('.gift-chosen figcaption')?.textContent?.trim() ?? '';
  const to = document.querySelector<HTMLInputElement>('input[name="to"]')?.value.trim() ?? '';
  try { localStorage.setItem(KEY, JSON.stringify([{ url, title, to, at: Date.now() }, ...journal().filter((g) => g.url !== url)].slice(0, 1000))); } catch {}
});
