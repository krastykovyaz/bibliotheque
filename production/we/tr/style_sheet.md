# We («Мы», Zamyatin, written 1920-21): style sheet for the English translation (names, terms, forms, format)

ONE style for all eight translators. Read it all before you start. If something is not covered, choose the plainest form, use it consistently, and write it in your `tr/names_NN.txt`
(`Russian | English | note`) so that the editor can reconcile.

## The book and its voice
«Мы» is the diary of D-503, a mathematician and the builder of the spaceship Integral, in the One State of the 26th century: a glass city, numbers instead of names, a life run by the Table of Hours,
a Benefactor who rules, Guardians (secret police) everywhere. The diary is written in "records" (записи), each with a "summary" (конспект) of three phrases. D-503 begins as a perfect, proud citizen and is
undone by love (I-330), by the "soul", by imagination (the "disease" of the State). Zamyatin's style: expressionist, telegraphic, nervous. Short broken sentences ("Clean. Bare."), nominal sentences,
dashes and double dashes (— —) where the speaker breaks off, ellipses, parentheses, the second person ("you", the unknown reader on another planet), mathematical and geometric images (square, curve,
tangent, irrational root, infinitesimal, X, the minus sign), colours that carry meaning (blue, pink, yellow, green, red-gold), and rhythm that is almost verse. Early records are smug, ordered,
Taylorised: dry, exact, comic. Later records fall apart: breathless, fragmentary, feverish, then at the end flat and eerily calm again.
Render the SOUND: do not smooth the broken syntax into tidy English, do not add words. Keep the dashes where the Russian has them (write " — " with spaces, as in the source, and "— —" for a break-off),
the ellipses (…), the exclamation marks, the capitals, the italic-like emphasis by capitals (ИНТЕГРАЛ = the INTEGRAL in the State Gazette announcement only). Keep tense as the Russian has it (the diary slips
between present and past). British spelling (colour, grey, honour). Keep every paragraph as ONE line, in the order of the Russian, nothing dropped, nothing added (no explanations in the text, no
stage directions, no inserted "he said"). Keep Zamyatin's jokes funny: D-503's pedantic arithmetic, the ancient "wild" words, the puns on numbers.
Not copied from any existing translation: translate fresh from the Russian, and do not consult, recall or quote one (no Zilboorg, no Guerney, no Ginsburg, no Randall, no Hoyt). Source:
`source_clean.json` (read the Russian with `../pipeline/.venv/bin/python show_block.py N`, run in the book folder; never edit the source).
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’ (and a third level back to “…”). The Russian dialogue dash (—) is replaced by quote marks; the author's "said X" stays the
narrator's. Things set in «…» in the Russian (the State Gazette, the Table, the Benefactor's decrees, the Poet's verses, a letter read aloud) are also in “…”.
Lines beginning with `§ ` are headings of the source (a sub-heading in capitals, "ВЕЧЕРОМ:" and "ПИСЬМО:"): keep the "§ " and translate in capitals (`§ EVENING:`, `§ LETTER:`).
The paragraphs that are the author's footnotes (e.g. "Вероятно, от древнего «uniforme».") are translated as their own line, narrator voice, with no mark.

## Names and fixed terms (always like this)
- Numbers, not names: D-503 (Д-503, the narrator, "I"), O-90 (О-90, his "pink" lover, round, small: "O"), I-330 (the Latin letter I; always "I-330", "I" alone in the dialogue and diary where the Russian has just "I"), R-13 (R-13, the
  State Poet, the friend with the "negro" lips; "R"), S-4711 (S-4711, the Guardian who follows D-503: "S"; keep the Russian's "S-4711" and plain "S"), U (У, the elderly woman number, the monitor of
  D-503's house, "U"; Cyrillic У is "U"), the Second Builder (Второй Строитель). X is the unknown quantity. Never invent names. When a number has a letter-only form, use that letter.
- Единое Государство = the One State (always capitals, "the One State"); Благодетель = the Benefactor; Он, Его, Ему, Им (the Benefactor, capitalised in the Russian) = He, His, Him, Himself, capitalised;
  нумер/нумера = number(s) (a person; lower case); нумер аудиториума = the number of the Auditorium (a place); Хранитель/Хранители = Guardian(s); Бюро Хранителей = the Bureau of Guardians (or "the Bureau"
  where the Russian has only "Бюро"); Медицинское Бюро = the Medical Bureau; Сексуальное Бюро = the Sex Bureau; Государственная Газета = the State Gazette; Государственная Наука = State Science; Государственный Поэт / Поэт = the State
  Poet / the Poet; Государственный Институт = as in the Russian; Единая Государственная Наука = the One State Science.
- ИНТЕГРАЛ / «Интеграл» = the INTEGRAL (in the State Gazette announcement in capitals), "the Integral" elsewhere; Строитель = the Builder; Второй Строитель = the Second Builder; эллинг = the dock (the slip where the
  Integral is built: "the dock"); аэро = the aero (an aircraft; "aero"); Куб, Площадь Куба = Cube Square; Музыкальный Завод = the Musical Factory; Часовая Скрижаль = the Table of Hours ("the Table" where short); личный час
  = the personal hour; Личные Часы = the Personal Hours; Материнская Норма / Отцовская Норма = the Maternal Norm / the Paternal Norm; Табель = the Table (in the sense of the schedule: "the Table"); Лента Мёбиуса: only if the text has it;
  розовый талон / розовые талончики = the pink ticket(s) ("pink coupon" is NOT used: use "pink ticket"); Зеленая Стена = the Green Wall; Древний Дом = the Ancient House; Двухсотлетняя Война = the Two Hundred Years' War;
  Великая Операция = the Great Operation; Операция = the Operation; Операционное = the Operating Room; Газовый Колокол = the Gas Bell; День Единогласия = the Day of Unanimity; Праздник = the Festival;
  Машина Благодетеля = the Benefactor's Machine; Нулевой Утес = the Zero Cliff; Лестница ступени etc. as in the Russian; аудиториум = the Auditorium (capital, a place; "an auditorium" only as a common noun);
  шаро-зал = ball-hall ("the spherical hall"); Мефи = the Mephi (the underground rebels; "Mephi" with no article as a name: "the Mephi" for the group; the Mephi's inscription "МЕФИ" = "MEPHI");
  Пляпа = Plapa (the old robot teacher, "Plya-plya-plya-tsshh" sound kept as "Plya-plya-plya-tsshh"); Тэйлор = Taylor; Канты = Kant; Скрябин = Scriabin; Колумб = Columbus; Будда, Иегова, Христос as in English.
- юнифа / юнифы = unif / unifs (the uniform; the author's footnote "probably from the ancient *uniforme*" — "Вероятно, от древнего «uniforme»." — stays); бляха = the badge (the gold number-badge on the chest); "Unif guards"
  is what the English calls the officers when they appear; Хранитель in unif = Guardian.
- Sex: "Lex sexualis" stays in Latin; "сексуальный час" = the sex hour; "право на любого нумера" = the right to any number; "розовый билет" = the pink ticket; "занавески" (curtains) as the Russian.
- Years/numbers: "в 35-м году" = in the 35th year (of the State: use the Russian's number, write "the year 35"? NO: as the Russian: "in 35" plain); "26 век" etc. as the Russian writes it. Keep digits as digits, Roman numerals as Roman.
- Formulas as the Russian (√−1, x², H₂O, "1500/10 000 000 = 3/20 000"); mathematical terms in the usual English: irrational root, the root of minus one, infinitesimal of the third order, tangent, asymptote, derivative,
  differential, integral, function, limit, Lobachevsky, Euclid, Newton's binomial, entropy, energy, the second law of thermodynamics.
- Place names: the Cube Square, the Avenue (проспект, with its number: "Avenue 59"), the Wall, the Ancient House, the Botanical Museum, the Gas Bell, the Auditorium numbers as digits.

## Speech
- "Вы" / "ты" (the diary uses both: I-330 says "ты" from a point of the story): English "you" only; show intimacy through the wording.
- I-330's mocking, quick, riddling speech ("Ну что ж, ясно"); O-90's shy, round, childlike "О" (she says "милый Д"); R-13 spluttering with laughter, spitting: "брызжет" — the "б" that spatters ("б" брызнуло прямо в меня):
  carry the spatter in English with plosives where the Russian does; S-4711 slippery, "двояко изогнутый" — a doubly-curved ("S-curved") man with a polite, sticky voice; the Benefactor's few words are slow,
  heavy, paternal; the Doctor and the nurses are plain.
- Foreign/archaic words in the text (ratio, Ergo, Lex sexualis, reductio ad finem, homo sapiens, sic!, uniforme, Ave): kept as written, glossed in your gloss file.

## Output format (a tr/ file per block)
File names: `tr/<block file name>.txt` as in `blocks.json` (e.g. `tr/01_R1-R6.txt`), UTF-8. Your block is `blocks.json` entry N; print the Russian with
`../pipeline/.venv/bin/python show_block.py N` (run it in the book folder; for long blocks print it in slices with `... N | sed -n 'a,bp'`).
`== 7` on a line by itself opens a record (the key is the record number: 1, 2, … 40). Then ONE LINE per Russian paragraph, in order, exactly as many lines as the Russian paragraphs of that record
(the footnote paragraphs and the `§ ` headings are paragraphs too). No blank lines, no comments. Verse (stanzas are one paragraph in the source): keep it as one line, with the lines separated by " / ".
Check yourself with `../pipeline/.venv/bin/python check_tr.py tr/<your file>.txt`; it must say OK; read what it lists (LEN, DIALOGUE-UNTAGGED, QUOTES) and fix real faults.
A scene break inside a record (records 17 and 27 have one: the source lists "breaks_after") is marked by ¦ at the very start of the first line after the break (e.g. `¦ Later, when…`).
A long paragraph that holds a change of place or a change of picture may carry ¦ inside the line, at a sentence boundary, as a cut for the picture editor (use sparingly: only in paragraphs over 250 words
where something visibly changes; the translation reads straight through; the ¦ is removed in print and speech).

## Speakers (voices)
Text before the first mark is D-503's: the narrator of the diary IS D-503, so narration needs no mark at all. `|X|` switches the speaker from there on. A paragraph with no mark is narration. Codes (fixed):
`N` narrator = D-503 narrating (use `|N|` to return from someone's quotation to the narration); `D` D-503 SPEAKING aloud in a scene (quoted words of D-503 get `|D|`); `I` I-330; `O` O-90; `R` R-13; `S` S-4711 the
Guardian; `U` U; `BF` the Benefactor; `DR` a doctor, a nurse or a medical number; `M` any unnamed man (a number, a guard, a Guardian, a worker, a singer, the lecturer, a voice); `W` any unnamed woman (a number, a nurse,
the old woman at the Ancient House, a woman in the crowd).
A NAMED person or a role that the text itself names (e.g. the Second Builder, the Poet, the Doctor, Plapa the teacher, the old woman, the Guardian, the inspector) who is not in this list and speaks several times: use the code
`<NN><letter>` where NN is your block number as two digits and the letter is a, b, c … (e.g. `04a`), and write one line `04a | NAME IN CAPITALS | one-line voice description (age, manner)` in `tr/speakers_NN.txt`
(the pipeline adds it). Use ONLY names and roles that appear in the text; never invent a name. Choruses and crowds: `M` or `W`.
Tag every quoted line to ITS OWN speaker: `|I| “Is that so?” |N| she said, laughing. |D| “Yes.”` Narrator words between quotations are `|N|` (they are D-503's own). A long speech that fills several paragraphs is tagged to the
speaker on every paragraph. Texts read aloud (the State Gazette announcement, the Benefactor's decree, the Poet's verse, a letter, the Table) are read by the one who writes or speaks them (the letter of O: `|O|`; the
Gazette: narrator `N`; the Poet's verse: `R`); a thought quoted in quotation marks belongs to the thinker. When one paragraph holds speech by several people, every change gets its own mark, in the order of the Russian; never put a mark
in the middle of a sentence unless the voice changes there; quotation marks stay inside the speaker's piece. Untagged quotes inside narrator paragraphs are the commonest fault: check that every “ ” in your line has the right
`|X|` before it. Where the Russian dash dialogue has the author's words inside one speech (— сказала она, — …), the English line continues the same speaker after the narrator's words: `|I| “…,” |N| she said, |I| “…”`.

## Gloss file, titles, names
`tr/gloss_NN.txt`: one line per foreign phrase, term, historical or literary figure, mathematical/scientific allusion or joke the English reader needs: `phrase | meaning` (a distinct phrase once; for a foreign phrase:
the phrase exactly as in the text, then the English; for realia: `term | one-sentence explanation`). Real words only; 5-40 lines per block.
`tr/titles_NN.txt`: one line per record in your block: `7 | English title | Русское название`. The English title is a translation of the record's summary (конспект, three short phrases separated by full stops, as in
`tr/titles_ru.txt`: copy the Russian column from there EXACTLY); titles must differ from each other.
`tr/names_NN.txt`: new names or terms you had to decide that are not in this sheet: `Russian | English | note`.
