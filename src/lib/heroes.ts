// The figures a visitor can choose besides Booka the matryoshka: as the helper in the corner (settings) and as the
// wrapper of a present (gift pages). Each is one whole picture that is never taken apart: `still` is the figure at
// rest, `wave` plays while the helper is touched, `beckon` plays once when a present is pushed. Boxes for the
// eyelids and the mouth are in percent of the picture (230 by 285).
import { asset } from './i18n';

interface Box { l: number; t: number; w: number; h: number; c: string }
export interface Hero {
  id: string;
  still: string; wave: string; beckon: string;
  /** how long the push movement takes; `back` returns to the still picture after it (for a looping picture) */
  ms: number; back: boolean;
  name: { en: string; ru: string };
  /** what the figure is, as it is called on the gift pages */
  kind: { en: string; ru: string };
  hello: { en: string[]; ru: string[] };
  /** grammar for replacing the matryoshka in the pages' own words */
  en: { noun: string; push: string };
  ru: { with: string; acc: string; nom: string; next: string; three: string; push: string; male: boolean };
  eyes: [Box, Box]; mouth: Box;
}
const moving = (id: string) => ({ still: asset(`/${id}.webp`), wave: asset(`/${id}-move.webp`), beckon: asset(`/${id}-move.webp`), ms: 1400, back: true });

const ALL: Hero[] = [
  {
    id: 'cat', still: asset('/cat.webp'), wave: asset('/cat-wave.webp'), beckon: asset('/cat-beckon.webp'), ms: 1350, back: false,
    name: { en: 'Lucky cat', ru: 'Котик' }, kind: { en: 'Lucky cat', ru: 'Котик удачи' },
    hello: {
      en: ['Hello! I am the lucky cat.', 'Purr… come and see what is on the shelf.', 'Hello, I am the cat. I look after this shelf.'],
      ru: ['Привет! Я котик удачи.', 'Мур! Загляните, что у нас на полке.', 'Привет, я котик. Я присматриваю за этой полкой.'],
    },
    en: { noun: 'lucky cat', push: 'Push the lucky cat' },
    ru: { with: 'с котиком', acc: 'котика', nom: 'котик', next: 'Следующий котик', three: 'три котика', push: 'Нажать на котика', male: true },
    eyes: [{ l: 31.8, t: 26.8, w: 14.6, h: 9.8, c: '#f6efe4' }, { l: 62, t: 26.8, w: 14.6, h: 9.8, c: '#f6efe4' }],
    mouth: { l: 46.2, t: 43.8, w: 7.6, h: 4, c: '#6b2b22' },
  },
  {
    id: 'nutcracker', ...moving('nutcracker'),
    name: { en: 'Fritz', ru: 'Фриц' }, kind: { en: 'Nutcracker', ru: 'Щелкунчик' },
    hello: {
      en: ['Hello! I am Fritz the Nutcracker.', 'Click-clack! Come and see what is on the shelf.', 'Fritz, at your service. I guard this shelf.'],
      ru: ['Привет! Я Фриц, Щелкунчик.', 'Щёлк-щёлк! Загляните, что у нас на полке.', 'Фриц к вашим услугам. Я охраняю эту полку.'],
    },
    en: { noun: 'Nutcracker', push: 'Push the Nutcracker' },
    ru: { with: 'с Щелкунчиком', acc: 'Щелкунчика', nom: 'Щелкунчик', next: 'Следующий Щелкунчик', three: 'три Щелкунчика', push: 'Нажать на Щелкунчика', male: true },
    eyes: [{ l: 39.2, t: 27.8, w: 5.5, h: 6.3, c: '#e7b78d' }, { l: 55.3, t: 27.8, w: 5.5, h: 6.3, c: '#e7b78d' }],
    mouth: { l: 45.5, t: 40.6, w: 9, h: 2.6, c: '#48161a' },
  },
  {
    id: 'lamp', ...moving('lamp'),
    name: { en: 'Noor', ru: 'Нур' }, kind: { en: 'Magic lamp', ru: 'Волшебная лампа' },
    hello: {
      en: ['Hello! I am Noor, the magic lamp.', 'Rub me and a story appears.', 'I am Noor. My name means light.'],
      ru: ['Привет! Я Нур, волшебная лампа.', 'Потрите меня, и появится история.', 'Я Нур. Моё имя значит «свет».'],
    },
    en: { noun: 'magic lamp', push: 'Rub the magic lamp' },
    ru: { with: 'с волшебной лампой', acc: 'лампу', nom: 'лампа', next: 'Следующая лампа', three: 'три лампы', push: 'Потереть лампу', male: false },
    eyes: [{ l: 38.1, t: 69.4, w: 7, h: 7, c: '#e5c98f' }, { l: 52.2, t: 69.2, w: 7, h: 7, c: '#e5c98f' }],
    mouth: { l: 47, t: 78.2, w: 5, h: 2.8, c: '#8a3a2a' },
  },
  {
    id: 'pinata', ...moving('pinata'),
    name: { en: 'Lita', ru: 'Лита' }, kind: { en: 'Piñata', ru: 'Пиньята' },
    hello: {
      en: ['¡Hola! I am Lita the piñata.', 'Give me a little push and see what falls out.', 'I am Lita, the little star.'],
      ru: ['¡Hola! Я Лита, пиньята.', 'Качните меня и посмотрите, что выпадет.', 'Я Лита, маленькая звезда.'],
    },
    en: { noun: 'piñata', push: 'Push the piñata' },
    ru: { with: 'с пиньятой', acc: 'пиньяту', nom: 'пиньята', next: 'Следующая пиньята', three: 'три пиньяты', push: 'Качнуть пиньяту', male: false },
    eyes: [{ l: 40.1, t: 36.7, w: 6.6, h: 6.5, c: '#ead7b4' }, { l: 53.1, t: 36.7, w: 6.6, h: 6.5, c: '#ead7b4' }],
    mouth: { l: 47.6, t: 43.6, w: 4.8, h: 2.6, c: '#8a2f3a' },
  },
  {
    id: 'kangaroo', ...moving('kangaroo'),
    name: { en: 'Matilda', ru: 'Матильда' }, kind: { en: 'Kangaroo', ru: 'Кенгуру' },
    hello: {
      en: ['G’day! I am Matilda.', 'Hop over and see what is on the shelf.', 'I am Matilda. I keep a good story in my pouch.'],
      ru: ['Привет! Я Матильда.', 'Прыг-скок! Загляните, что у нас на полке.', 'Я Матильда. В моей сумке всегда есть хорошая история.'],
    },
    en: { noun: 'kangaroo', push: 'Push the kangaroo' },
    ru: { with: 'с кенгуру', acc: 'кенгуру', nom: 'кенгуру', next: 'Следующий кенгуру', three: 'три кенгуру', push: 'Нажать на кенгуру', male: false },
    eyes: [{ l: 31.2, t: 34.5, w: 8.8, h: 7.6, c: '#ca9864' }, { l: 49, t: 34.5, w: 8.3, h: 7.4, c: '#cd9c68' }],
    mouth: { l: 41.5, t: 45.4, w: 5.6, h: 2.8, c: '#6b2b22' },
  },
  {
    id: 'elephant', ...moving('elephant'),
    name: { en: 'Tembo', ru: 'Тембо' }, kind: { en: 'Elephant', ru: 'Слоник' },
    hello: {
      en: ['Hello! I am Tembo.', 'An elephant never forgets a good book.', 'I am Tembo. Come and see what is on the shelf.'],
      ru: ['Привет! Я Тембо.', 'Слон никогда не забывает хорошую книгу.', 'Я Тембо. Загляните, что у нас на полке.'],
    },
    en: { noun: 'elephant', push: 'Push the elephant' },
    ru: { with: 'со слоником', acc: 'слоника', nom: 'слоник', next: 'Следующий слоник', three: 'три слоника', push: 'Нажать на слоника', male: true },
    eyes: [{ l: 42.6, t: 41.2, w: 8.0, h: 7.4, c: '#b3a99c' }, { l: 62.0, t: 41.4, w: 6.0, h: 7.0, c: '#b9afa3' }],
    mouth: { l: 55.0, t: 57.6, w: 6.0, h: 3.0, c: '#7a3a3a' },
  },
];

// The others are drawn and ready, but hidden: beside the matryoshka only the lucky cat is offered.
const SHOWN = ['cat'];
export const HEROES = ALL.filter((h) => SHOWN.includes(h.id));
