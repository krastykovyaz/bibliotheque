// Authors people may ask for whose books are still protected (Russia and the EU: 70 years after death).
// `from` is the year from whose 1 January the works are free there. `keys` are what a search is matched on:
// surnames and best-known titles, lower case, "е" for "ё".
export const PROTECTED: { en: string; ru: string; from: number; keys: string[] }[] = [
  { en: 'Vladimir Nabokov', ru: 'Владимир Набоков', from: 2048, keys: ['набоков', 'nabokov', 'лолита', 'lolita', 'защита лужина', 'приглашение на казнь'] },
  { en: 'Boris Pasternak', ru: 'Борис Пастернак', from: 2031, keys: ['пастернак', 'pasternak', 'доктор живаго', 'zhivago'] },
  { en: 'Anna Akhmatova', ru: 'Анна Ахматова', from: 2037, keys: ['ахматов', 'akhmatova'] },
  { en: 'Aleksandr Solzhenitsyn', ru: 'Александр Солженицын', from: 2079, keys: ['солженицын', 'solzhenitsyn', 'гулаг', 'gulag', 'ивана денисовича'] },
  { en: 'Mikhail Sholokhov', ru: 'Михаил Шолохов', from: 2055, keys: ['шолохов', 'sholokhov', 'тихий дон', 'quiet don'] },
  { en: 'Joseph Brodsky', ru: 'Иосиф Бродский', from: 2067, keys: ['бродский', 'brodsky'] },
  { en: 'Mikhail Zoshchenko', ru: 'Михаил Зощенко', from: 2029, keys: ['зощенко', 'zoshchenko', 'zoschenko'] },
  { en: 'Vitaly Bianki', ru: 'Виталий Бианки', from: 2030, keys: ['бианки', 'bianki'] },
  { en: 'Vasily Grossman', ru: 'Василий Гроссман', from: 2035, keys: ['гроссман', 'grossman', 'жизнь и судьба', 'life and fate'] },
  { en: 'Samuil Marshak', ru: 'Самуил Маршак', from: 2035, keys: ['маршак', 'marshak'] },
  { en: 'Konstantin Paustovsky', ru: 'Константин Паустовский', from: 2039, keys: ['паустовск', 'paustovsky'] },
  { en: 'Korney Chukovsky', ru: 'Корней Чуковский', from: 2040, keys: ['чуковск', 'chukovsky', 'мойдодыр', 'айболит'] },
  { en: 'Vasily Shukshin', ru: 'Василий Шукшин', from: 2045, keys: ['шукшин', 'shukshin'] },
  { en: 'Nikolai Nosov', ru: 'Николай Носов', from: 2047, keys: ['николай носов', 'носов', 'nosov', 'незнайк'] },
  { en: 'Sergei Dovlatov', ru: 'Сергей Довлатов', from: 2061, keys: ['довлатов', 'dovlatov'] },
  { en: 'Arkady and Boris Strugatsky', ru: 'Аркадий и Борис Стругацкие', from: 2083, keys: ['стругацк', 'strugatsky', 'пикник на обочине', 'roadside picnic'] },
];

export const fold = (s: string) => s.normalize('NFC').toLowerCase().replace(/ё/g, 'е');
// a key matches at the start of a word, so "носов" does not catch "Бородоносов"
export const protectedBy = (query: string) => {
  const q = ` ${fold(query)}`;
  return PROTECTED.find((a) => a.keys.some((k) => q.includes(` ${k}`)));
};
