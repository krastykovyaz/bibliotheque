// Everything on the site that other people may take for their own videos and posts, with its licence and credit line.
// Built from the same data as the pages, so there is nothing to copy by hand. Served at /api/materials; the address is given on the settings page.
import { books, coverIn, authorIn, inLang } from './books';
import { music } from './music';
import { paintings } from './paintings';
import { asset, pageUrl, pdfLink, type UiLang } from './i18n';

export const SITE_NAME = 'Bibliothèque';
const CC_BY = { name: 'CC BY 4.0', url: 'https://creativecommons.org/licenses/by/4.0/' };

export interface Material {
  type: 'music' | 'cover' | 'book-pdf' | 'video' | 'painting';
  id: string;
  title: string;
  author: string;
  file: string; // direct link to the file (for a video: the page to link or embed)
  page: string; // its page on this site
  license: string;
  licenseUrl?: string;
  /** The line to put next to your work. */
  credit: string;
  /** Changed versions of this material must be shared under the same licence. */
  shareAlike?: boolean;
  download: boolean;
}

export function materials(lang: UiLang, origin: string): Material[] {
  const ru = lang === 'ru';
  const abs = (p: string) => new URL(p, origin).href;
  const home = abs(pageUrl(lang, '/'));
  const mine = `${SITE_NAME}, ${home}`;
  const out: Material[] = [];

  for (const w of music as any[]) {
    // the recordings are other people's: their licence and credit stay, the site is added as a request
    const [, name, url] = /^(.*?)(?:\s*\((https?:[^)]+)\))?$/.exec(w.license) ?? [];
    out.push({
      type: 'music', id: w.id, title: ru ? w.title_ru : w.title_en, author: ru ? w.composer_ru : w.composer_en,
      file: w.audio_url, page: abs(pageUrl(lang, `/music/${w.id}/`)),
      license: name, licenseUrl: url ?? w.commons_page,
      credit: `${w.attribution} ${ru ? 'Найдено на' : 'Found on'} ${mine}`,
      shareAlike: /BY-SA/.test(name), download: true,
    });
  }
  for (const b of books) {
    const l = inLang(b, lang);
    const base = { id: b.id, title: l.title, author: authorIn(b, lang), page: abs(pageUrl(lang, `/book/${b.id}/`)), license: CC_BY.name, licenseUrl: CC_BY.url };
    out.push({ ...base, type: 'cover', file: abs(asset(coverIn(b, lang))), credit: `${ru ? 'Обложка' : 'Cover'}: ${mine}, CC BY 4.0`, download: true });
    const own = b.languages[lang];
    if (own?.pdf) out.push({ ...base, type: 'book-pdf', file: abs(pdfLink(own.pdf)), credit: `${mine}, CC BY 4.0`, download: true });
    if (own && own.videoId !== 'PLACEHOLDER') out.push({ ...base, type: 'video', file: own.youtube, license: ru ? 'Только ссылка или встраивание (правила YouTube)' : 'Link or embed only (YouTube terms)', licenseUrl: 'https://www.youtube.com/t/terms', credit: mine, download: false });
  }
  for (const p of paintings as any[]) {
    out.push({
      type: 'painting', id: p.id, title: ru ? p.title_ru : p.title_en, author: ru ? p.artist_ru : p.artist_en,
      file: p.image, page: abs(pageUrl(lang, `/paintings/${p.id}/`)),
      license: ru ? 'Общественное достояние' : 'Public domain',
      licenseUrl: p.commons_page,
      credit: `${ru ? p.artist_ru : p.artist_en}, «${ru ? p.title_ru : p.title_en}», Wikimedia Commons. ${ru ? 'Найдено на' : 'Found on'} ${mine}`,
      download: true,
    });
  }
  return out;
}
