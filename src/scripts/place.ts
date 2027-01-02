// For a reader connected to Grandlivre: a book opens where it was left. Kept in this browser, nothing is sent.
import { member } from './member';

interface Place { page: number; para: number }
const KEY = 'reading-places';
const READ = /^(.*\/read\/[^/]+\/[^/]+\/)(?:(\d+)\/)?$/;
const ru = document.documentElement.lang === 'ru', zh = document.documentElement.lang.startsWith('zh');

const places = (): Record<string, Place> => {
  try { return JSON.parse(localStorage.getItem(KEY) ?? '{}'); } catch { return {}; }
};
// one place for a book in one text language, whichever language the interface is in
const bookKey = (path: string) => path.match(/\/read\/([^/]+\/[^/]+)\//)![1];
const address = (base: string, p: Place) => `${base}${p.page > 1 ? `${p.page}/` : ''}#resume`;

function reading(base: string, key: string, page: number) {
  const paragraphs = [...document.querySelectorAll<HTMLElement>('.reader-text p')];
  const top = () => (document.body.classList.contains('has-deck') ? document.querySelector('[data-deck]')!.getBoundingClientRect().bottom : 0);
  const before = places()[key];
  const save = () => {
    const para = Math.max(0, paragraphs.findIndex((p) => p.getBoundingClientRect().bottom > top() + 10));
    try { localStorage.setItem(KEY, JSON.stringify({ ...places(), [key]: { page, para } })); } catch { /* not remembered */ }
  };

  if (location.hash === '#resume' && before?.page === page) paragraphs[before.para]?.scrollIntoView({ block: 'start' });
  else if (page === 1 && before && before.page > 1) {
    // came to the first page another way: offer the place, and keep it until the reader goes elsewhere
    const link = document.createElement('a');
    link.className = 'btn';
    link.href = address(base, before);
    link.textContent = ru ? `Продолжить со страницы ${before.page} →` : zh ? `从第 ${before.page} 页继续 →` : `Continue from page ${before.page} →`;
    const line = document.createElement('p');
    line.append(link);
    document.querySelector('.reader-nav')!.before(line);
    return;
  }
  if (!(location.hash === '#resume')) save();
  let wait = 0;
  addEventListener('scroll', () => { clearTimeout(wait); wait = window.setTimeout(save, 400); }, { passive: true });
  addEventListener('pagehide', save);
}

member.then((yes) => {
  if (!yes) return;
  const here = location.pathname.match(READ);
  if (here && document.querySelector('.reader')) {
    reading(here[1], bookKey(here[1]), Number(here[2] ?? 1));
    return;
  }
  // elsewhere (the page of a book): "read online" leads to where it was left
  for (const a of document.querySelectorAll<HTMLAnchorElement>('a[href*="/read/"]')) {
    const link = new URL(a.href).pathname.match(READ);
    const place = link && !link[2] ? places()[bookKey(link[1])] : undefined;
    if (!place || (place.page === 1 && place.para === 0)) continue;
    a.href = address(link![1], place);
    a.textContent = ru ? `Продолжить чтение (стр. ${place.page})` : zh ? `继续阅读（第 ${place.page} 页）` : `Continue reading (p. ${place.page})`;
  }
});
