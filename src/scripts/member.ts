// Is the reader connected to Grandlivre? Asked once a page; false when the answer does not come.
export const member: Promise<boolean> = fetch((document.documentElement.dataset.base || '/') + 'api/me')
  .then((r) => r.json())
  .then((me) => !!me.connected)
  .catch(() => false);
