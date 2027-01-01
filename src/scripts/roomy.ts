// A long greeting does not fit the fixed shape of the card: the frame then grows with it.
export function roomy(message: Element) {
  const text = message.textContent ?? '';
  const long = text.length > 70 || text.split('\n').length > 2;
  message.closest('.scene')?.classList.toggle('free', long);
}

// The line under the greeting. Left out when the greeting already ends with the sender's name ("love,\nAkemi"),
// so the name is not written twice.
export function signature(message: string, from: string) {
  if (!from) return '';
  const name = from.trim().toLowerCase();
  const end = message.toLowerCase().replace(/[\s.!♥❤️]+$/u, '');
  const signed = end.endsWith(name) && /(^|[\n,—–-])[ \t]*$/.test(end.slice(0, -name.length));
  return signed ? '' : `— ${from}`;
}
