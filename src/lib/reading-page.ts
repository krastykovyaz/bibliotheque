// Which book, language and page a reading address asks for; null when there is no such page.
import { books } from './books';
import { paginate } from './reader';

export function readingPage(params: { id?: string; code?: string; page?: string }) {
  const book = books.find((b) => b.id === params.id);
  const code = params.code ?? '';
  const parts = book && Object.hasOwn(book.languages, code) ? book.languages[code].readingParts : undefined;
  if (!book || !parts?.length) return null;
  // page 1 has no number in its address; "2", "3", ... are the others
  if (params.page !== undefined && !/^([2-9]|[1-9]\d{1,4})$/.test(params.page)) return null;
  const pageNo = Number(params.page ?? 1);
  if (pageNo > paginate(parts).pages.length) return null;
  return { book, code, pageNo };
}
