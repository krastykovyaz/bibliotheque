# Second-source check of the Russian text: az.lib.ru (source_clean.json) vs ru.wikisource.org

Source: ru.wikisource.org «Бесы (Достоевский)/Часть N/Глава M» (wikitext through the MediaWiki API; text of the Wikisource copy follows the collected works of 1988-1996, vol. 7, quality level 2). Compared per chapter, 23 chapters (1.I ... 3.VIII), word level (difflib), after normalising ё/е, stress marks, dashes, quotes, spaces, nbsp, hyphens, case and punctuation. Wiki markup, footnotes (<ref>), editor notes, wiki templates and category lines were stripped.

## Result in numbers
- Chapters compared: 23 of 23. Words: about 190 000 on each side.
- Raw differences after normalisation: about 190 (about 1 per 1000 words).
- Of these, Wikisource errors (its own scan/OCR slips, split words, Latin letters): about 130. Not applied; the az.lib.ru wording is right.
- Wiki page noise (category/interwiki lines, footnote digit): 23 + 1. Ignored.
- Real errors of the az.lib.ru copy fixed: 4 (see source_fixes_wikisource.json).
- Omitted lines (structural, only reported): 7 lines in 3 chapters.
- Variants kept as in az.lib.ru: 1. Doubts not changed: 4.
- Paragraph counts and order unchanged in all 23 chapters. No Latin/Cyrillic look-alike letters inside words, no stress marks, no soft hyphens, no zero-width characters in source_clean.json; the only doubled word is 2.II p225 «с с» (a stammer, fine).

## Fixes applied (source_fixes_wikisource.json: [chapter, paragraph, before, after])
1. 1.I p8: «самоициозничал» -> «самбициозничал» (garbled word; Wikisource has the real word).
2. 1.I p66: «"Вздор, вздор!" — вышла» -> «"Вздор, вздор!" — и вышла» (missing «и»).
3. 1.III p31: «Степа на Трофимовича» -> «Степана Трофимовича» (word broken in two).
4. 2.IX p10: «этот-го» -> «этот-то» (wrong letter).

## Variants (az.lib.ru wording kept)
- 3.II p37: az «пошлите к нему завтра же, для удовлетворения публики, административным порядком и со всеми онёрами»; Wikisource has no «административным». Edition variant.
- 3.V p251: «после завтра» (az) / «послезавтра» (wiki): spelling convention only.
- Wikisource-only slips, listed so nobody "fixes" the az text to them: «женищу» (1.V p10), «чрезвычайке» (2.I p4), «бездарей» (2.I p53), «хозяина» (2.VII p48), «путь» (2.VIII p7), «паз» (2.VIII p81), «спять» (3.VI p233), «чго» (3.VII p161), «II rit» (2.I p13), «Qui, j'ai pris» (1.II p191), «туг», «но-настоящему», «но лицо» (1.V), «твоим членом» (3.VI p230), many words split with a space («по скорей», «ми нуту», «тот час») and Latin «x» instead of Cyrillic «Х» in «Х-ской губернии».

## Doubts, not changed
- 1.I p38: az «буквы ъ», Wikisource «буквы ѣ». The debate in the novel is about dropping a letter of the alphabet; both letters are plausible. Needs a third source.
- 3.V p262: az «не таких видивала», Wikisource «видывала». az form may be the author's, or a slip.
- 1.III p349: Wikisource has «Филлипова» (double л); az «Филиппова» is consistent with 3.VIII and kept.
- 1.I p59 / 3.VI p8: Wikisource «Лебедкина», «Лямщин» against az «Лебядкина», «Лямшин». The az forms are the standard names; Wikisource is the one with the slip.

## Text present in one source only (structural; NOT changed)
Right-aligned or centred letter lines are missing in az.lib.ru (they were separate lines in the source and are absent from the paragraph list). Adding them needs new paragraphs, which would shift the indices used by alignment.json, so only reported:
- 1.III: signature «В. С.» after the paragraphs p36 and p38 (the three notes of Varvara Petrovna; the third signature is already present in az).
- 1.IV: salutation «Милостивая государыня!» before p81 and the signature «Капитан Лебядкин, покорнейший друг и имеет досуг» at the end of p81 (after the text of the letter).
- 2.VI: signature «Ив. Шатов» after p105; salutation «Ваше превосходительство!» before p149; the closing line «Припадает к стопам раскаявшийся вольнодумец incognito» after p149 (p150 «Вашего превосходительства отчаянный человек.» is present).
Wikisource lacks some French phrases that az has (2.IX p6, two passages; 3.VII p32 «Oui, c'est comme ça qu'on peut traduire.»): the Wikisource page has empty {{lang|fr|}} templates there, so az is right.

## «У Тихона» («Исповедь Ставрогина»)
Wikisource has it: «Бесы (Достоевский)/Приложение/Глава 9» (title «Глава девятая. У Тихона»), about 67 000 characters of wikitext, listed in the contents under «Приложение». Its header note says it was set for «Русский вестник», was not printed, and the text is from the copy by A. G. Dostoevskaya with corrections from the proofs. It is not part of source_clean.json and was not added.

## Verdict
The az.lib.ru text is reliable: it matches Wikisource word for word apart from 4 small scan errors (now fixed), 1 edition variant, and the omitted letter salutations/signatures (7 lines, reported only). Wikisource itself has about 130 more slips than the az copy, so it is a good check but not a better base.
