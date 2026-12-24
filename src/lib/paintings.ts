// Each painting has its own page; its address is made from the English title.
import list from '../../data/paintings.json';

const slug = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const seen = new Map<string, number>();
export const paintings = list.map((p) => {
  const base = slug(p.title_en), n = (seen.get(base) ?? 0) + 1;
  seen.set(base, n);
  return { ...p, id: n > 1 ? `${base}-${n}` : base };
});
