// Which books have a recording that anyone can listen to now. Asked once while the site is built; a book page asks
// again in the browser, so a recording made public later shows there at once and on the cards after the next build.
import { books, type Book } from './books';
import { isPublicVideo } from './youtube-status';

const ids = (l: Book['languages'][string]) => (l.parts?.length ? l.parts.map((x) => x.videoId) : [l.videoId]).filter((id) => id !== 'PLACEHOLDER');
const wanted = [...new Set(books.flatMap((b) => Object.values(b.languages).flatMap(ids)))];
let asked: Promise<Set<string>> | undefined;
async function ask() {
  const open = new Set<string>(), queue = [...wanted];
  // a few at a time, so that YouTube does not refuse
  await Promise.all(Array.from({ length: 6 }, async () => { for (let id; (id = queue.shift()); ) if (await isPublicVideo(id)) open.add(id); }));
  return open;
}
/** The languages a book can be listened to in. */
export async function audioOf(book: Book): Promise<string[]> {
  const open = await (asked ??= ask());
  return Object.entries(book.languages).filter(([, l]) => ids(l).some((id) => open.has(id))).map(([code]) => code);
}
