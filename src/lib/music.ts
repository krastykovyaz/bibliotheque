// Each piece of music has its own page; its address is made from the English title.
import list from '../../data/music.json';

const slug = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const seen = new Map<string, number>();
export const music = (list as any[]).map((w) => {
  const base = slug(w.title_en), n = (seen.get(base) ?? 0) + 1;
  seen.set(base, n);
  return { ...w, id: n > 1 ? `${base}-${n}` : base };
});

// the name of the link to the recording's own page: most are on Wikimedia Commons, the old 78 rpm discs on the Internet Archive
export const fileLabel = (w: any, ru: boolean) => String(w.commons_page).startsWith('https://archive.org/')
  ? (ru ? 'Запись в Архиве Интернета' : 'The recording on the Internet Archive')
  : (ru ? 'Запись на Викискладе' : 'The recording on Wikimedia Commons');

// the colour of the record's label, one for each composer
const colours = ['#2f4a68', '#3d3153', '#8a5a12', '#2f5d45', '#8c3a42'];
const composers = [...new Set(music.map((w) => w.composer_en))];
export const colour = (w: any) => colours[composers.indexOf(w.composer_en) % colours.length];
export const track = (w: any, ru: boolean) => ({ src: w.audio_url as string, name: (ru ? w.title_ru : w.title_en) as string, who: (ru ? w.composer_ru : w.composer_en) as string, performer: (w.performer ?? '') as string, path: `music/${w.id}/` });
