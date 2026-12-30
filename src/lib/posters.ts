// Old posters, for children and for grown-ups. We keep only the words and where each picture is.
import childrens from '../../data/children_posters.json';
import grown from '../../data/posters.json';

export interface Poster { id: string; title_ru: string; title_en: string; year: number | string; image: string; commons_page: string; license?: string; hook_ru?: string; hook_en?: string; story_ru?: string; story_en?: string }
// Found by a program on the server and not yet looked through by eye; the file may be absent.
const found = Object.values(import.meta.glob<{ children: Poster[]; adults: Poster[] }>('../../data/poster_candidates.json', { eager: true, import: 'default' }))[0];
export const childrenPosters = [...(childrens as Poster[]), ...(found?.children ?? [])];
export const grownPosters = [...(grown as Poster[]), ...(found?.adults ?? [])];
export const posters = [...childrenPosters, ...grownPosters];
