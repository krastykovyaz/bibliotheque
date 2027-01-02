// "Save for offline": the recording is kept in this browser (Cache API), and public/sw.js plays it from there.
// One recording at a time, only the one the reader taps (no "save all": user, 2026-12-26).
const MUSIC = 'music-v1';   // the same names as in public/sw.js
const SHELL = 'shell-v1';
const CHANGED = 'music-saved';

export const canSave = () => 'caches' in window && 'serviceWorker' in navigator;

const has = async (src: string) => !!(await (await caches.open(MUSIC)).match(src));
// a small round sign: an arrow down, a tick once saved, a turning ring while it loads
const icon = (d: string) => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
const ARROW = icon('M12 4v11M7 11l5 5 5-5M5 20h14'), TICK = icon('M5 12.5l4.5 4.5L19 7.5'), RING = icon('M12 4a8 8 0 1 1-8 8'), WRONG = icon('M12 6v8M12 18h.01');
const text = () => (document.documentElement.lang.startsWith('ru')
  ? { save: 'Сохранить, чтобы слушать без интернета', busy: 'Сохраняю…', failed: 'Не вышло сохранить, нажмите ещё раз', remove: 'Сохранено. Нажмите, чтобы удалить' }
  : document.documentElement.lang.startsWith('zh')
  ? { save: '保存，离线收听', busy: '正在保存……', failed: '没有保存成功，再点一次', remove: '已保存，点击移除' }
  : { save: 'Save to listen without internet', busy: 'Saving…', failed: 'Not saved, tap to try again', remove: 'Saved. Tap to remove' });

// the page itself and its scripts and styles, so that it opens without internet
async function keepPage() {
  const files = [...document.querySelectorAll<HTMLScriptElement | HTMLLinkElement>('script[src], link[rel="stylesheet"]')]
    .map((el) => ('src' in el ? el.src : el.href)).filter((u) => u.startsWith(location.origin));
  const shell = await caches.open(SHELL);
  await Promise.all([location.pathname, ...files].map((u) => shell.add(u).catch(() => {})));
}

/** A save button for whatever recording `src()` names at the moment; call redraw() when that changes. */
export function saveButton(src: () => string) {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'save';
  const label = (sign: string, title: string) => { b.innerHTML = sign; b.title = title; b.setAttribute('aria-label', title); };
  const redraw = async () => {
    const s = src();
    const saved = !!s && (await has(s));
    if (s !== src()) return;
    b.classList.remove('busy');
    b.classList.toggle('kept', saved);
    label(saved ? TICK : ARROW, saved ? text().remove : text().save);
  };
  b.addEventListener('click', async (e) => {
    e.preventDefault(); e.stopPropagation();
    const s = src();
    if (!s || b.classList.contains('busy')) return;
    if (await has(s)) await (await caches.open(MUSIC)).delete(s);
    else {
      b.classList.add('busy');
      label(RING, text().busy);
      navigator.storage?.persist?.().catch(() => {});
      keepPage().catch(() => {});
      try {
        const response = await fetch(s, { mode: 'cors' });
        if (response.status !== 200) throw new Error(`HTTP ${response.status}`);
        await (await caches.open(MUSIC)).put(s, response);
      } catch {
        if (s === src()) { b.classList.remove('busy'); label(WRONG, text().failed); }
        return;
      }
    }
    await redraw();
    dispatchEvent(new Event(CHANGED));
  });
  addEventListener(CHANGED, () => void redraw());
  void redraw();
  return { button: b, redraw };
}

// the records on the music shelf and on the page of one piece: the sign sits beside the heart
export function offline() {
  if (!canSave()) return;
  for (const play of document.querySelectorAll<HTMLButtonElement>('.record .play')) {
    const { button } = saveButton(() => play.dataset.src!);
    const card = play.closest('.grid > li');
    const line = document.querySelector('.piece .fav-line');
    if (card) card.append(button); else if (line) line.append(button); else play.before(button);
  }
}
