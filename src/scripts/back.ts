// The sender's preview ("See what they will get") carries "mine" in its address; the copied link does not. So only
// the sender gets a way back to the form, filled with what they wrote, to change it and copy a new link.
export function backToForm() {
  const p = new URLSearchParams(location.hash.slice(1));
  if (!p.has('mine')) return;
  p.delete('mine');
  p.set('edit', '1');
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'btn btn-secondary back-to-form';
  b.textContent = '←';
  b.title = document.documentElement.lang === 'ru' ? 'Изменить' : document.documentElement.lang.startsWith('zh') ? '返回修改' : 'Go back and change';
  b.setAttribute('aria-label', b.title);
  b.addEventListener('click', () => { history.replaceState(null, '', `#${p}`); location.reload(); });
  // on the heading's row; added after the page has finished writing the heading, which would otherwise remove it
  queueMicrotask(() => {
    const h = document.querySelector('h1')!;
    // the book page shows no heading to a recipient: there the arrow stands on its own row
    if (h.hidden) return h.before(b);
    h.classList.add('with-back');
    h.append(b);
  });
}
