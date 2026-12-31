// Old posters, for children and for grown-ups. We keep only the words and where each picture is.
import childrens from '../../data/children_posters.json';
import grown from '../../data/posters.json';

export interface Poster { id: string; title_ru: string; title_en: string; year: number | string; image: string; commons_page: string; license?: string; hook_ru?: string; hook_en?: string; story_ru?: string; story_en?: string; by?: string; by_ru?: string }
// Found by a program on the server and not yet looked through by eye; the file may be absent.
const found = Object.values(import.meta.glob<{ children: Poster[]; adults: Poster[] }>('../../data/poster_candidates.json', { eager: true, import: 'default' }))[0];
export const childrenPosters = [...(childrens as Poster[]), ...(found?.children ?? [])];
export const grownPosters = [...(grown as Poster[]), ...(found?.adults ?? [])];
// Old photographs, shown with the same cards and pages.
const shots = Object.values(import.meta.glob<{ children: Poster[]; adults: Poster[] }>('../../data/photos.json', { eager: true, import: 'default' }))[0];
export const childrenPhotos = shots?.children ?? [];
export const grownPhotos = shots?.adults ?? [];
export const photos = [...childrenPhotos, ...grownPhotos];
// Old postage stamps, the same way.
const stampFile = Object.values(import.meta.glob<{ children: Poster[]; adults: Poster[] }>('../../data/stamps.json', { eager: true, import: 'default' }))[0];
export const childrenStamps = stampFile?.children ?? [];
export const grownStamps = stampFile?.adults ?? [];
export const stamps = [...childrenStamps, ...grownStamps];
// Old illustrated postcards, the same way.
const cardFile = Object.values(import.meta.glob<{ children: Poster[]; adults: Poster[] }>('../../data/postcards.json', { eager: true, import: 'default' }))[0];
export const childrenPostcards = cardFile?.children ?? [];
export const grownPostcards = cardFile?.adults ?? [];
export const postcards = [...childrenPostcards, ...grownPostcards];
// Léon Bakst's ballet designs, the same way. One list: they are on the Art shelf only.
export const ballet = Object.values(import.meta.glob<Poster[]>('../../data/ballet.json', { eager: true, import: 'default' }))[0] ?? [];
export const posters = [...childrenPosters, ...grownPosters];
