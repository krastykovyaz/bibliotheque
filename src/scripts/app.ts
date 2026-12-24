// The installable app: registers the offline worker (built site only, so development never serves stale pages).
if (import.meta.env.PROD && 'serviceWorker' in navigator && window.top === window) {
  addEventListener('load', () => {
    navigator.serviceWorker.register((document.documentElement.dataset.base || '/') + 'sw.js').catch(() => {});
  });
}
