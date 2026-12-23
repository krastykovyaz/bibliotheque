# Smoke: alignment, source fixes and differences

## Sources
- Russian: ru.wikisource.org "Дым (Тургенев)", chapters 1-28 (text from az.lib.ru), licence PD-old.
- English: Constance Garnett, Smoke, 1896; Project Gutenberg #40813 (Heinemann/Macmillan 1906 edition, public domain).
- Left out of the English: Edward Garnett's 1896 introduction, the list of characters, the transcription note, the three footnotes (Catullus line, a historical note, the 1866 note), illustrations list, the printer's line. Left out of the Russian: wikisource footnotes (<ref>), page templates.

## Source fixes (Russian): 68 word-level fixes, list in source_fixes.json [chapter, paragraph index (0-based), before, after]
All are scan errors of the lib.ru text: Latin letters mixed with Cyrillic look-alike letters inside French/English words (e.g. «Соnvеrsаtion» -> «Conversation», «Ноtel» -> «Hotel»), plus «человечеcком» -> «человеческом», «Tаня» -> «Таня», «Irềnе» -> «Irène». No other change to the Russian wording. Not fixed (original): «folliculeire», «folliculairee», «Ideee» are as in the source text (misspellings of the speaker's French, probably deliberate).

## Alignment
Every chapter has the same number of paragraphs in source_clean.json and translation_en.json. Garnett's paragraphing differs from the Russian in about 90 places; there English sentences were moved to follow the Russian paragraph boundaries (no wording changed; word multiset checked identical to Garnett apart from the added closing line "1867" and the dash change below).
Typography changes in the English: "--" and "----" -> "—"; Garnett's "* * * * *" section marks (XVI.3, XXVIII.36, XXVIII.44) removed (the Russian has no such marks); footnote markers removed.
Empty English paragraph: XXVIII.43 (Russian «У ней озлобленный ум», повторяет одними губами сестра: Garnett omits the line).
XXVIII.46: the closing date «1867» of the Russian is kept in both.

## Differences found by the second readers (Garnett vs the Russian; wording left as Garnett wrote it)
Added "Grisha", "darling", "dear" where the Russian has none (III, VII, VIII). Names: Baron Z./Prince T./Countess Ш. -> Q./Y./S.; Zlitenhov for Злуитенгоф; Lukin for Lunin; Stur/Reimont -> St. Raymund; Annah Deslions -> Anna Deslions; Eliza Byelsky for Элиза Сельская; Valerian Alexandrovitch for Владимирович (XII.76); Matrona Semyonovna for Матрена Кузьминишна (XXVIII.19); "Lina’s image" for Irina’s (XIV.45); Grand Duchess for Герцогиня.
Omissions: Riehl (III.22); the Iburg place name (XVIII.58); aside about «ты» (XX.14); one insult (XXVI.12); the line «У ней озлобленный ум» (XXVIII.43); Garnett adds glosses (XIV.47, XXVI.13).
Mistranslations/meaning changes: "Political Gazette" for Полицейские ведомости (VIII.1); "rouble sterling" for целковый-рупь (X.72); "Mesdames" for Мерзавец (X.83); idiom «Комара не зашибет» -> "A barking dog does not bite" (X.83); «19 февраля» -> "emancipation of the serfs" (X.68-69); "If I die first!" for «хоть умри» (XVII.31); «ужимка» -> "humility" (XIX.18); XX.40 "lucky Bindasov did come across him" (the Russian: did not); XXII.37 "only at Litvinov" (Russian: not at Litvinov alone); XXVI.8 "the day before yesterday I went to see her here" (Russian: travelling here with her); "дантисты" -> "famous for fists" (V.21, XXVIII.4); V.29 "you steal what belongs to another" (Russian: you take it not because it is another's); versts rendered as miles with changed numbers (XXVII.2, XXVIII.29); XIV.49 «гранит» -> "flint"; numbers/measures (XI.1 "27 пудов" -> "half a ton and some pounds"); «кабинет» -> "boudoir" (XVII); «фрак» -> "frock coat", «шляпа» -> "cap" (XIV.48).
French/German phrases of the Russian: kept in French by Garnett nearly everywhere (accent/spelling differences only), and kept as in the Russian in both PDFs.
Quote structure: IV.69 Garnett turns Bambaev's question and Voroshilov's reply into narration.
Idioms rendered freely: IV.37, IV.40, V.26, V.41, XXIII.2, XXIII.3, XXIII.30-31.
