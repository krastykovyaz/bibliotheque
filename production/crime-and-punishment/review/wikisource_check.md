# Second-source check of the Russian text (az.lib.ru vs ru.wikisource.org)

Source checked: `source_clean.json` (az.lib.ru text_0060), 41 chapters, 3794 paragraphs.
Second source: ru.wikisource.org, pages "Преступление и наказание (Достоевский)/Часть N/Глава M" and "/Эпилог/I, II", wikitext via the MediaWiki API.

## Method
Wiki markup, footnotes, editor notes, categories and interwiki links were removed. Both sides were then normalised: lower case, ё to е, stress marks, hyphens, all punctuation, nbsp, dash and quote types. Each chapter was compared as a word sequence with difflib. Differences that vanish when spaces are ignored were dropped (for example "Р—й" against "Р — й"). Paragraph indices come from the az.lib.ru side.

## Counts
- Chapters compared: 41 of 41 (1.I-1.VII, 2.I-2.VII, 3.I-3.VI, 4.I-4.VI, 5.I-5.V, 6.I-6.VIII, E.I, E.II). 3.VI has no differences at all.
- Word-level differences remaining after normalisation: about 445 (about 190 of them are single-word swaps or moves, the rest are one-word insertions or deletions).
- Fixes applied: 1 (see `source_fixes_wikisource.json`).
- Paragraph counts and order: unchanged (3794 paragraphs; alignment.json indices are safe).
- Paragraphs present in only one text: none. There is no whole-paragraph gap. The largest single gap is a sentence in 1.VII paragraph 57 (see variants).
- Latin look-alike letters, mixed-script words, stray symbols and broken spacing in the az.lib.ru text: none found (only the intended French and German phrases and two "§" signs).

## Fix applied
| chapter | paragraph | before | after |
|---|---|---|---|
| 2.III | 64 | Петровна, а не Никифорова, | Петровна, а не Никифоровна, |

Reason: Nastasya has just been addressed as "Настасья Никифоровна"; the patronymic is cut short in the az.lib.ru copy and Wikisource has the full form.

## Variants (kept as az.lib.ru, both versions legitimate)
The two sites follow different editions. The az.lib.ru copy keeps more of the author's spelling and the Wikisource copy is modernised and has its own typos. Typical classes, all kept as az.lib.ru:
- Old forms and spellings: помощию, искренностию, джентельменничанье, материялуто, гроденаплем, вакзал, ейбогу, крашенный, "по моему" and similar. These are spelling conventions, not errors.
- Grammatical or lexical variants: единородная/единородна (1.II 16), я/и прочел (1.II 22), этак/так, поровнялись/поравнялись, сказалось/сказались (2.I 102), объяснялись/объяснились (2.III 11), прислала/принесла (2.III 57), заглядывая/заглядывал, подтвердил/проговорил (4.V 6), мужички/мужики (4.V 26), убежать/бежать, строго/скоро (4.II 22), ответ/отчет (4.II 18), книгу/книжку (4.IV 162), "в колокольчики/в колокольчик" (4.V 51), "и искривившимися/с искривившимися" (4.V 59), раскольников/раскольникова (3.V 142), взяли вы/бы блинов (5.II 3), ведь/весь этот позор (4.IV 98), и много мелких перестановок слов (раз/два/теперь/это перед или после соседнего слова).
- Letter of Luzhin, 1.III paragraph 38: a dozen small word differences (вперед/наперед, некрытой/непокрытой, прибавлю/прибавляю, потом/об этом, и др.). Variants.
- One sentence missing on the Wikisource side: 1.VII paragraph 57, "а чтобы затвориться на запор изнутри надо быть дома, понимаете" (az.lib.ru has it, and it matches the standard text).
- Wikisource-side errors (az.lib.ru is right): "застойкой" (1.II 1), "ценными" for "пенными" (2.I 70), "топор прыгал" for "запор прыгал" (2.VI 82), "с сами" for "с вами" (6.VI 5), "не ногах", "не него", "assez cause", "нетерепении", "бо льшим", "спросил... переспросил" and others.

## Doubtful, not changed
- 2.VI 170: az "встал, вошел в сени", Wikisource "встал, вышел в сени". "Вышел" reads more naturally, but I could not confirm which edition says what, so the az.lib.ru wording stays.
- 4.V 26 (paragraph 26): az "правила примерены", Wikisource "применены". "Применены" is the likelier original; "примерены" is a real word, so I left it.
- 5.III 33: az "вся так и утопла в слезах", Wikisource "утопала". Possibly a slip, possibly the author's form.
- 1.V 71: az "в семом часу", Wikisource "в седьмом часу". Probably dialect speech in the original; left.
- 6.III 64: az "не подверженное фантазии ... пребывающее", Wikisource "не подтвержденное ... прерывающее". Different readings, both parse; left.
- 6.V 66: az "не верю" three times, Wikisource twice. Left.
- 4.III 33: "о фирме" (az) against "о форме" (Wikisource); both fit the context.

## Verdict
The az.lib.ru text is a faithful and clean copy. After normalisation it differs from Wikisource by only about one word in 500, nearly all of it edition variants, authorial spellings and Wikisource's own typos. No scan errors (Latin look-alikes, broken words, doubled words, missing paragraphs) were found. Only one clear error was corrected, and the remaining doubts above are single words.
