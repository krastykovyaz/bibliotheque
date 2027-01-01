// The EN / RU switch in the header keeps what is in the address (a search, a gift, a page of a list).
// A Russian browser on an English page is offered the Russian one, once.
const KEY = 'ui-lang';
const chosen = () => { try { return localStorage.getItem(KEY); } catch { return 'unknown'; } };
const remember = (lang: string) => { try { localStorage.setItem(KEY, lang); } catch { /* not remembered */ } };
for (const a of document.querySelectorAll<HTMLAnchorElement>('[data-to-lang]')) {
  a.addEventListener('click', () => {
    remember(a.dataset.toLang!);
    const q = new URLSearchParams(location.search);
    q.delete('lang');
    const url = new URL(a.href);
    url.search = q.toString();
    url.hash = location.hash;
    a.href = url.href;
  });
}
const offer = document.querySelector<HTMLElement>('[data-lang-offer]');
if (offer && !chosen() && /^ru\b/i.test(navigator.language)) {
  offer.hidden = false;
  offer.querySelector('[data-lang-no]')!.addEventListener('click', () => { remember('en'); offer.hidden = true; });
}
