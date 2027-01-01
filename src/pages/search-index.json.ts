// Everything the search can find, as one small file the browser takes when someone starts to search.
// Each row: [kind, path, title en, title ru, by en, by ru, picture en, picture ru or '', extra words]
import type { APIRoute } from 'astro';
import { books, coverIn } from '../lib/books';
import { childAuthors } from '../lib/children';
import { asset } from '../lib/i18n';
import { music, colour } from '../lib/music';
import { paintings } from '../lib/paintings';
import { audioOf } from '../lib/audio';
import { posters, photos, stamps, postcards, ballet, childrenPosters, childrenPhotos, childrenStamps, childrenPostcards, type Poster } from '../lib/posters';

export const GET: APIRoute = async () => {
  const kids = 'children детям дети';
  const rows: string[][] = [];
  for (const b of books) {
    const en = asset(coverIn(b, 'en')), ru = asset(coverIn(b, 'ru'));
    const read = (await audioOf(b)).length > 0;
    rows.push(['book', `/book/${b.id}/`, b.languages.en.title, (b.languages.ru ?? b.languages.en).title, b.author.en, b.author.ru ?? b.author.en, en, ru === en ? '' : ru, [b.year, b.kids && kids, read && 'audio audiobook аудио аудиокнига'].filter(Boolean).join(' ')]);
  }
  for (const w of music) rows.push(['music', `/music/${w.id}/`, w.title_en, w.title_ru, w.composer_en, w.composer_ru, colour(w), '', `${w.performer ?? ''} ${w.year ?? ''}`]);
  for (const p of paintings) rows.push(['painting', `/paintings/${p.id}/`, p.title_en, p.title_ru, p.artist_en, p.artist_ru, p.image, '', String(p.year ?? '')]);
  const old = (kind: string, section: string, list: Poster[], young: Poster[]) => {
    const set = new Set(young);
    for (const p of list) rows.push([kind, `/${section}/${p.id}/`, p.title_en, p.title_ru, p.by ?? '', p.by_ru ?? '', p.image, '', `${p.year || ''}${set.has(p) ? ` ${kids}` : ''}`]);
  };
  old('poster', 'posters', posters, childrenPosters);
  old('photo', 'photos', photos, childrenPhotos);
  old('stamp', 'stamps', stamps, childrenStamps);
  old('postcard', 'postcards', postcards, childrenPostcards);
  old('poster', 'ballet', ballet, []);
  // children's stories that are not on the shelf: the Russian original elsewhere
  const norm = (x: string) => x.toLowerCase().replace(/^the\s+/, '').replace(/[^a-zа-яё0-9]+/g, ' ').trim();
  const have = new Set(books.flatMap((b) => Object.values(b.languages).map((l) => norm(l.title))));
  for (const a of childAuthors) for (const w of a.works) if (w.url && !w.book && !have.has(norm(w.titleEn)) && !have.has(norm(w.titleRu))) rows.push(['story', w.url, w.titleEn, w.titleRu, a.nameEn, a.nameRu, '', '', kids]);
  return new Response(JSON.stringify(rows), { headers: { 'Content-Type': 'application/json' } });
};
