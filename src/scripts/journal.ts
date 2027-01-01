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
// Moving the list to another device: the browser packs it into a text that is copied there by hand. Nothing is sent.
export async function pack(): Promise<string> {
  const zipped = new Blob([JSON.stringify(journal())]).stream().pipeThrough(new CompressionStream('gzip'));
  let bytes = '';
  for (const b of new Uint8Array(await new Response(zipped).arrayBuffer())) bytes += String.fromCharCode(b);
  return 'BIB1:' + btoa(bytes);
}
// Adds what another device packed. Returns how many presents were new, or -1 for a text that is not a list.
export async function unpack(text: string): Promise<number> {
  try {
    const bytes = Uint8Array.from(atob(text.replace(/\s+/g, '').replace(/^BIB1:/, '')), (c) => c.charCodeAt(0));
    const list: unknown = await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
    if (!Array.isArray(list)) return -1;
    const have = journal();
    const known = new Set(have.map((g) => g.url));
    const added = (list as Gift[]).filter((g) => g && typeof g.url === 'string' && g.url.startsWith(location.origin + '/') && !known.has(g.url))
      .map((g) => ({ url: g.url, title: String(g.title ?? ''), to: String(g.to ?? ''), at: Number(g.at) || Date.now() }));
    localStorage.setItem(KEY, JSON.stringify([...have, ...added].slice(0, 1000)));
    return added.length;
  } catch { return -1; }
}
// A gift is written down when its link is taken: copied, looked at or downloaded as a card.
document.addEventListener('click', (e) => {
  if (!(e.target instanceof Element) || !e.target.closest('[data-copy], [data-send], [data-see], [data-postcard], [data-download]')) return;
  const url = document.querySelector<HTMLInputElement>('[data-link]')?.value;
  if (!url) return;
  const title = document.querySelector('.gift-chosen figcaption, [data-chosen-name]')?.textContent?.trim() ?? '';
  const to = document.querySelector<HTMLInputElement>('input[name="to"], [data-in="to"]')?.value.trim() ?? '';
  try { localStorage.setItem(KEY, JSON.stringify([{ url, title, to, at: Date.now() }, ...journal().filter((g) => g.url !== url)].slice(0, 1000))); } catch {}
});
