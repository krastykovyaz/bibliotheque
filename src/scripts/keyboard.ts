// iPhone: after the keyboard closes, things pinned to the bottom (the tab bar) can stay
// where the keyboard's top edge was until the page is scrolled. A one-point scroll puts them back.
const typing = () => !!document.activeElement?.matches('input:not([type=radio], [type=checkbox]), textarea, [contenteditable="true"]');
const settle = () => setTimeout(() => {
  if (typing()) return;
  const x = scrollX, y = scrollY;
  scrollTo({ left: x, top: y > 0 ? y - 1 : 1, behavior: 'instant' });
  scrollTo({ left: x, top: y, behavior: 'instant' });
}, 350);
addEventListener('focusout', settle);
addEventListener('pageshow', settle);
