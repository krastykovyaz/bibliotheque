// The holidays of the year and what the banner at the top offers for each. No imports: the browser uses this too.
type Text = { ru: string; en: string };
export interface Holiday {
  key: string;
  label: string; labelEn: string;
  /** [month, day], both ends included; a window may run over the New Year. Easter has its own rule. */
  from?: [number, number]; to?: [number, number];
  book: { id: string } & Text;
  painting: { title: string; text: string; en: string };
  music: { index: number; text: string; en: string };
}

export const holidays: Holiday[] = [
  { key: 'newyear', label: 'К Новому году и Рождеству', labelEn: 'For New Year and Christmas', from: [12, 1], to: [1, 14],
    book: { id: 'night-before-christmas', ru: 'Морозная ночь, украденный месяц и черевички от царицы.', en: 'A frosty night, a stolen moon and a pair of slippers from the Empress.' },
    painting: { title: 'Взятие снежного городка', text: 'Масленица в Сибири: снежная крепость, всадник и весь двор вокруг.', en: 'Maslenitsa in Siberia: a snow fort, a rider and the whole yard around.' },
    music: { index: 0, text: 'Музыка из «Щелкунчика», рождественского балета.', en: 'Music from The Nutcracker, a Christmas ballet.' } },
  { key: 'valentine', label: 'Ко Дню всех влюблённых', labelEn: 'For Valentine’s Day', from: [2, 1], to: [2, 14],
    book: { id: 'the-garnet-bracelet', ru: 'История о любви, которая ничего не просит взамен.', en: 'A story of a love that asks for nothing in return.' },
    painting: { title: 'Неизвестная', text: 'Дама в коляске, о которой спорят полтора века.', en: 'A lady in a carriage, argued about for a century and a half.' },
    music: { index: 10, text: 'Ноктюрн, который Бородин посвятил жене.', en: 'A nocturne that Borodin dedicated to his wife.' } },
  { key: 'defender', label: 'К 23 февраля', labelEn: 'For Defender of the Fatherland Day', from: [2, 15], to: [2, 23],
    book: { id: 'the-captains-daughter', ru: 'О чести, которую берегут смолоду.', en: 'About honour, to be guarded from youth.' },
    painting: { title: 'Богатыри', text: 'Три богатыря на заставе.', en: 'Three bogatyrs on watch.' },
    music: { index: 5, text: 'Торжественный финал «Картинок с выставки».', en: 'The solemn finale of Pictures at an Exhibition.' } },
  { key: 'march8', label: 'К 8 Марта', labelEn: 'For 8 March', from: [2, 24], to: [3, 8],
    book: { id: 'the-scarlet-flower', ru: 'Сказка о подарке, который дороже всех.', en: 'A tale about the dearest of all presents.' },
    painting: { title: 'Сирень', text: 'Весенний куст во весь холст.', en: 'A spring bush filling the whole canvas.' },
    music: { index: 1, text: 'Тихая песня на воде из «Времён года».', en: 'A quiet song on the water from The Seasons.' } },
  { key: 'easter', label: 'К Пасхе', labelEn: 'For Easter',
    book: { id: 'what-men-live-by', ru: 'Рассказ о милосердии и о том, чем живут люди.', en: 'A story about mercy and what people live by.' },
    painting: { title: 'Грачи прилетели', text: 'Первые дни весны у старой церкви.', en: 'The first days of spring by an old church.' },
    music: { index: 8, text: 'Увертюра о пасхальном утре.', en: 'An overture about Easter morning.' } },
  { key: 'victory', label: 'Ко Дню Победы', labelEn: 'For Victory Day', from: [5, 1], to: [5, 9],
    book: { id: 'sevastopol-sketches', ru: 'Правда о войне от офицера, который там был.', en: 'The truth about war from an officer who was there.' },
    painting: { title: 'Над вечным покоем', text: 'Тишина, простор и память.', en: 'Stillness, space and memory.' },
    music: { index: 2, text: 'Увертюра с колоколами и салютом.', en: 'An overture with bells and a salute.' } },
  { key: 'children', label: 'Ко Дню защиты детей', labelEn: 'For Children’s Day', from: [5, 20], to: [6, 1],
    book: { id: 'the-three-bears', ru: 'Три медведя и одна любопытная девочка.', en: 'Three bears and one curious girl.' },
    painting: { title: 'Утро в сосновом лесу', text: 'Медвежата, знакомые с детства.', en: 'Bear cubs known since childhood.' },
    music: { index: 7, text: 'Шмель, за которым не угнаться.', en: 'A bumblebee you cannot keep up with.' } },
  { key: 'pushkin', label: 'Ко дню рождения Пушкина', labelEn: 'For Pushkin’s birthday', from: [6, 2], to: [6, 6],
    book: { id: 'the-tale-of-tsar-saltan', ru: 'Белка, тридцать три богатыря и царевна-лебедь.', en: 'A squirrel, thirty-three knights and a swan princess.' },
    painting: { title: 'Прощание Пушкина с морем', text: 'Поэт на берегу перед отъездом.', en: 'The poet on the shore before leaving.' },
    music: { index: 7, text: 'Из оперы по пушкинской «Сказке о царе Салтане».', en: 'From the opera on Pushkin\'s Tale of Tsar Saltan.' } },
  { key: 'school', label: 'Ко Дню знаний', labelEn: 'For the first day of school', from: [8, 20], to: [9, 1],
    book: { id: 'filipok', ru: 'Мальчик, который сам пошёл в школу.', en: 'A boy who took himself to school.' },
    painting: { title: 'Девочка с персиками', text: 'Конец лета за столом в Абрамцеве.', en: 'The end of summer at a table in Abramtsevo.' },
    music: { index: 1, text: 'На прощание с летом.', en: 'A farewell to summer.' } },
  { key: 'teacher', label: 'Ко Дню учителя', labelEn: 'For Teacher’s Day', from: [9, 25], to: [10, 5],
    book: { id: 'poems-in-prose', ru: 'Короткие мудрые страницы Тургенева.', en: 'Turgenev’s short, wise pages.' },
    painting: { title: 'Золотая осень', text: 'Берёзы и река в ясный день.', en: 'Birches and a river on a clear day.' },
    music: { index: 10, text: 'Спокойный ноктюрн в благодарность.', en: 'A calm nocturne to say thank you.' } },
  { key: 'mother', label: 'Ко Дню матери', labelEn: 'For Mother’s Day', from: [11, 15], to: [11, 30],
    book: { id: 'the-alyonushka-tales', ru: 'Сказки, рассказанные своему ребёнку на ночь.', en: 'Tales told to a child at bedtime.' },
    painting: { title: 'Девушка, освещённая солнцем', text: 'Свет, тепло и покой.', en: 'Light, warmth and calm.' },
    music: { index: 10, text: 'Нежная мелодия для самого близкого человека.', en: 'A tender melody for the one closest to you.' } },
];

/** Orthodox Easter as a day of the Gregorian calendar (right for 1900-2099). */
export function easter(year: number): Date {
  const d = (19 * (year % 19) + 15) % 30;
  const e = (2 * (year % 4) + 4 * (year % 7) - d + 34) % 7;
  return new Date(year, Math.floor((d + e + 114) / 31) - 1, ((d + e + 114) % 31) + 1 + 13);
}

/** The holiday whose banner is shown on this day, if any. Easter comes first where windows meet. */
export function holidayOn(date: Date): string | undefined {
  const day = new Date(date.getFullYear(), date.getMonth(), date.getDate());
  const left = Math.round((easter(day.getFullYear()).getTime() - day.getTime()) / 86400000);
  if (left >= 0 && left <= 14) return 'easter';
  const n = (date.getMonth() + 1) * 100 + date.getDate();
  return holidays.find((h) => {
    if (!h.from || !h.to) return false;
    const a = h.from[0] * 100 + h.from[1], b = h.to[0] * 100 + h.to[1];
    return a <= b ? n >= a && n <= b : n >= a || n <= b;
  })?.key;
}
