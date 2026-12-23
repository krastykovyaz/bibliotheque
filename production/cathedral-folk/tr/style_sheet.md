# Cathedral Folk («Соборяне», Leskov, 1872): style sheet for the English translation (names, titles, forms of address, terms, format)

ONE style for all thirteen translators. Read it all before you start. If something is not covered, choose the plainest form, use it consistently, and write it in your `tr/names_NN.txt`
(`Russian | English | note`) so that the editor can reconcile.

## Voice and register
British spelling (colour, grey, honour). Leskov is a storyteller, a chronicler, whose narrator is a talkative provincial with a fondness for church words, comic coinages, digressions,
sudden tenderness and sudden irony; his characters speak in character (the deacon booms and blunders, the dwarf is courtly and sly, the nihilists are glib, the archpriest is lofty).
Render the SOUND of each: literary, vivid, exact, not archaic-stiff and not modern slang. Keep long sentences long if English can carry them; break one only when it cannot.
Keep every paragraph as ONE line, in the order of the Russian, nothing dropped, nothing added (no explanations in the text, no stage directions, no inserted "he said").
Keep repetitions, ellipses (…), exclamations, "?!" and dashes of speech. Keep Leskov's jokes funny in English: find an English equivalent for each pun and wordplay; where one cannot be carried,
keep the sense and the tone, and add a line to your gloss file explaining the Russian joke in one sentence.
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’ (and a third level back to “…”). The Russian dialogue dash (—) is replaced by quote marks; the author's "said X" stays
the narrator's. A diary or document set in «…» is also in “…”.
Not copied from any existing translation: translate fresh from the Russian, and do not consult, recall or quote one.
Source: `source_clean.json` (read the Russian with `../pipeline/.venv/bin/python show_block.py N`, run in the book folder; never edit the source).

## Deacon Akhilla's mangled words (and every other speaker's)
Akhilla (and a few others) mispronounce and misuse words, mix up learned terms, invent them, swear by the wrong saint, quote the Scriptures wrongly. The comedy must survive: find an English
malapropism or mangled word that does the same job at the same place, so that the English reader laughs where the Russian reader laughs. Keep Akhilla booming, simple, childlike, huge-hearted:
short, loud sentences, exclamations, "-sir", folk and church expressions. Do not "correct" his language. Each time you invent such a rendering, add a line to your gloss file:
`Akhilla's "xxx" | the Russian says X for Y (one short sentence)`.
Leskov's coined surnames and nicknames: Preepotensky (Препотенский: "prepotent"), Termosesov, Bornovolokov, Bizyukina, Komar ("Комарь": the Gnat, a nickname; write Komar), Ermoshka: keep as
written; explain a meaning in the gloss when the text plays with it.

## Names (always like this; the Russian often clips patronymics and uses pet forms: keep them as the Russian does)
Chapter keys are `I.1` … `V.20` (Part, chapter). Place names: Stargorod (Старгород, "Старогород" in some places: both Stargorod; the adjective "stargorodsky"/"Old-Town" is NOT used: "of Stargorod",
"Stargorod people"), Zarechye (Заречье, the quarter beyond the river: "Zarechye"), Plodomasovo (Плодомасово), Blagodukhovo (Благодухово), Moscow, Petersburg, Kiev, Poland, Lithuania.
- Archpriest Savely Tuberozov (Савелий Туберозов; "Father Savely"; "the archpriest"; "Father Archpriest" in address; "Tuberozov"). His wife Natalya Nikolaevna (Наталья Николаевна; Natasha, Natashenka,
  "the archpriest's wife" for протопопица; "Mother Natalya"? only if the Russian has it).
- Priest Zakhary Benefaktov (Захария Бенефактов; "Father Zakhary"; Zakharya in the genitive is just Zakhary; his wife "the priest's wife"; "Benefaktov").
- Deacon Akhilla Desnitsyn (Ахилла Десницын; "Akhilla"; "the deacon"; "Father Deacon" in address; Akhilka / Akhillushka = Akhilka / Akhillushka).
- The teacher Varnava Preepotensky (Варнава Препотенский; "Varnava", "Varnavka", "Varnasha", "Varnava Vasilyevich", "Varnava Vasilich" as the Russian has it; his mother the prosphora-baker
  Marfa Nikolaevna, "the prosphora-woman"). Danilka (Данилка; also Danila, Danilko as the Russian has it); Komar (Комарь).
- Termosesov (Термосесов); Izmail Petrovich Bornovolokov (Измаил Петрович Борноволоков; "Bornovolokov"); Parmen Semyonovich Tuganov (give his rank as the text gives it) (Пармен Семёнович Туганов; "Tuganov", "Parmen
  Semyonovich", Semyonych); Daria Nikolaevna Bizyukina (Бизюкина; "Madame Bizyukina"; "Bizyukina"; her husband the excise officer Bizyukin; "the excise officer's wife" for акцизница);
  Alexandra Ivanovna Serbolova (Александра Ивановна Серболова; Metta Ivanovna is a different person, a small woman dwarf); Esperansa (Эсперанса); the police captain Voin Vasilyevich Porokhontsev (Воин Васильевич Порохонцев; "Porokhontsev"; "the captain of
  police"/"the police chief" for исправник; "cavalry captain" for ротмистр; "the mayor" for городничий); Valeryan Nikolaevich Daryanov (Валерьян Николаевич Дарьянов; "Daryanov"); Captain
  Poverdovnya (Повердовня); Gratsiansky (Грацианский); Mordokonaki (Мордоконаки); Pizonsky (Пизонский; Konstantin Pizonsky); Chemernitsky (Чемерницкий); Lyalin (Лялин); the
  postmaster's wife = "the postmistress" (почтмейстерша); the doctor Dr. … as the text names him.
- Nikolai Afanasyevich Plodomasov (Николай Афанасьевич Плодомасов; the dwarf: "Nikolai Afanasyevich", pet forms Nikolasha, Nikola, Nikolushka; "Afanasyich" as the Russian clips it; the
  Russian "карлик" = "the dwarf"; "карлица" = "the woman dwarf"/"the dwarf lady"); his patroness Marfa Andrevna Plodomasova (Марфа Андревна; keep "Andrevna": "Marfa Andrevna");
  her sister-dwarf Marya Afanasyevna (Марья Афанасьевна); Alexei Nikitich; Daria Nikolaevna; Ermoshka (Ермошка); Pavlyukan (Павлюкан); Serbolova.
- Old Believers (раскольники) = "schismatics" or "Old Believers" as the passage suits: "Old Believers"; "раскол" = "the schism" / "the Old Belief".
- Titles of address: ваше преосвященство = "Your Grace"; владыка/владыко = "Vladyka" (keep, gloss once); ваше высокопреподобие = "Reverend Father"; ваше высокоблагородие = "Your Honour";
  ваше благородие = "your worship"; ваше превосходительство = "Your Excellency"; ваше сиятельство = "Your Lordship"; батюшка (to a priest) = "Father"; (otherwise) = "my dear sir"/"my good sir";
  матушка = "mother"/"my dear" as the speaker intends; отец (before a name) = "Father"; "отец протопоп" = "Father Archpriest"; "отец дьякон" = "Father Deacon"; сударь = "sir"; сударыня = "madam";
  голубчик/голубушка = "my dear"/"my darling"; милостивый государь = "my dear sir" / "Sir"; барин = "master"/"the gentleman"; барыня = "mistress"/"the lady".
  The particle "-с" (слушаю-с, нет-с) = "sir" / "ma'am" where natural (servile or comic politeness); drop it where English would sound silly, but keep it for Akhilla's and the clerk's comic
  deference. "Вы"/"ты": English has one you; show intimacy through wording only where it matters.
- The Tsar = "the Emperor"/"the Sovereign" as the Russian has it; the bishops "the bishop", "the archbishop" ("высокопреосвященный" = "His Eminence" only when the Russian says so; otherwise "the
  Archbishop").

## Church terms (use these)
протопоп/протоиерей = archpriest; иерей/священник = priest; дьякон = deacon; протодьякон = protodeacon; дьячок/причетник = parish clerk (pl. "clerks"); пономарь = sexton; просвирня = prosphora-baker /
"the prosphora-woman" (the woman who bakes the communion bread: first time "prosphora (communion-bread) baker"); попадья = the priest's wife; протопопица = the archpriest's wife; поповка = the clergy
quarter ("the clerical quarter"); причт = "the clergy of the parish"; благочинный = "dean" (rural dean); консистория = "the Consistory"; семинария/духовное училище = seminary / church school;
собор = cathedral; соборный ключарь = "the cathedral keeper of the keys"/"the cathedral warden"; рукоположение = ordination; архиерейское служение = a service by the bishop; архиерейский хор = the
bishop's choir; многолетие = "the Many Years" (the hymn "Many Years"); заутреня = matins; обедня = liturgy/Mass? use "the liturgy"; всенощная = vigil / "the all-night vigil"; панихида = requiem service ("panikhida":
keep "requiem"); отпевание = funeral service; просфора = prosphora; антидор = antidoron; камилавка = kamilavka (priest's hat; gloss); скуфья = skufia (gloss); набедренник = the hip-cloth (nabedrennik; gloss);
епитрахиль = epitrachelion (the stole); риза = vestment/chasuble; ряса/подрясник = cassock/under-cassock; крест св. Анны = the Cross of St Anne (the order); исповедь = confession; причастие = communion;
Светлое Воскресение = Easter Sunday; Пасха = Easter; Святки = Christmastide; Страстная = Holy Week; Великий пост = Lent; чреда = "his turn of service".
Church Slavonic: short fixed phrases and liturgical formulas (up to about twelve words) are LEFT AS WRITTEN in Cyrillic, exactly as the Russian has them, and glossed in your gloss file
(`phrase | English meaning`). Longer Slavonic quotations (psalms, prayers, a bishop's formula over several lines) are translated into elevated, slightly archaic English (like the King James Bible)
and not glossed. Tuberozov's own diary prose is full of Slavonicisms: render them with a formal, archaic-flavoured English ("I did so", "he deigned", "whereof"), not with Cyrillic.

## Ukrainian-Russian and regional terms
Ukrainian (малороссийский) words and sayings (хохлацкая пословица, "скачи, враже, як пан каже", "пан", "дядько", "жид" as the Polish gentry's speech etc.) are left as written when they are a
quoted saying, in Latin transliteration with the English meaning in the gloss (`skachy, vrazhe, yak pan kazhe | "jump, you wretch, as the master says"`); a Ukrainianism in plain narration is translated.
"Хохол/хохлы" (Little Russians): "Little Russian(s)" as the narrator's period term; "жид": in a character's mouth write "Jew" (the period slur is NOT intensified; keep the speaker's tone). "Хохлацкий" = "Little Russian".
Polish gentlemen and exiles (ссыльные поляки): "the Poles", "pan"/"pani" as in the Russian. Money: rouble, kopeck, "silver rouble", "assignat" as the Russian has them. Measures: verst, arshin,
sazhen, desyatina, pood, chetvert: keep. Food and drink: kvass, kisel (keep "kisel"), pirogi/pies, "pirozhki" = pies, "holubtsy" if present, samovar, "nalivka" = fruit liqueur, "vodka",
"okroshka" (cold kvass soup). Carriage: "troika" (keep), "britzka", "tarantass", "droshky". Clothing: "kaftan", "sarafan", "kokoshnik" etc. kept; "ряска" = cassock; "рогожа" = bast matting.
Official ranks (chin): губернатор = the governor; предводитель дворянства = the Marshal of the Nobility; городничий = the mayor (police chief of the town) → "the mayor"; исправник = "the chief of police"
(for the district); становой = "the district constable"; частный пристав = "the police inspector"; коллежский советник = "collegiate councillor"; титулярный советник = "titular councillor";
надворный советник = "court councillor"; статский советник = "state councillor"; генерал-майор = "major-general"; ротмистр = "cavalry captain"; штабс-капитан = "staff-captain".

## Foreign words
French, Latin, German and Greek phrases are left exactly as written in the Russian (with accents), inside the English line (the Russian text often gives them in Cyrillic transcription: then translate
them as ordinary Russian; if the Russian prints them in Latin letters, keep them in Latin letters). For every foreign phrase you leave add one line to your gloss file: `phrase | English meaning`
(each distinct phrase once in your block). Do not translate it in the text.
Historical and literary names in the usual English form: Mazepa, Kochubey, Peter the Great, Catherine the Great, Pugachev, Napoleon, Voltaire (a "Voltairian" = "Voltairean"), Dashkova, Macbeth, Shakespeare,
Pushkin, Gogol, Derzhavin, Karamzin, Herzen, Chernyshevsky only as in the Russian. Biblical names in the usual English Bible form (Aaron, Moses, John the Warrior = "John the Warrior"/"John the Soldier": use "John the Warrior"; Saint Nicholas the Wonderworker; "Nikola" of folk speech = "Saint Nicholas"/"Nikola" as spoken).
Ukrainian/Russian names of saints and feasts as in the usual English: the Transfiguration, the Dormition, the Epiphany, the Annunciation, the Intercession.
Dates: keep as the Russian gives them ("on the 18th of December, 1832", "the 9th of May, the day of Saint Nicholas the Wonderworker"): old style, day-month as in the Russian; diary headings kept.

## Output format (a tr/ file per block)
File names: `tr/<block file name>.txt` as in `blocks.json` (e.g. `tr/01_I.1-I.4.txt`), UTF-8. Your block is `blocks.json` entry N; print the Russian with
`../pipeline/.venv/bin/python show_block.py N` (run it in the book folder; for long blocks print it in slices with `... N | sed -n 'a,bp'`).
`== I.1` on a line by itself opens a chapter; if your block begins INSIDE a chapter (block 3 and 4 start at paragraph 129 and 209 of I.5) the header is `== I.5 @129` (the number of the first
paragraph of your piece); a block that ENDS inside a chapter (block 2 stops at paragraph 128 of I.5, block 3 at 208) simply ends there. Then ONE LINE per Russian paragraph, in order, exactly as many
lines as the Russian paragraphs of your range. No blank lines, no comments. Verse (stanzas are one paragraph in the source): keep it as one line, with the lines separated by " / ".
Check yourself with `../pipeline/.venv/bin/python check_tr.py tr/<your file>.txt`; it must say OK; read what it lists (LEN, DIALOGUE-UNTAGGED, QUOTES) and fix real faults.

## Speakers (voices)
Text before the first mark is the narrator's. `|X|` switches the speaker from there on. A paragraph with no mark is narrator only (do not mark a paragraph that is entirely narration). Codes (fixed):
`N` narrator; `T` Archpriest Savely Tuberozov; `Z` Father Zakhary Benefaktov; `A` Deacon Akhilla Desnitsyn; `NN` Natalya Nikolaevna (the archpriest's wife); `V` Varnava Preepotensky (the teacher);
`X` Termosesov; `B` Bornovolokov; `TG` Tuganov; `BZ` Madame Bizyukina; `NA` Nikolai Afanasyevich Plodomasov (the dwarf); `MA` Marfa Andrevna Plodomasova; `D` Daryanov; `PO` Porokhontsev (the
police captain); `DK` Danilka; `M` any unnamed man who speaks (servant, peasant, soldier, clerk, official, townsman); `W` any unnamed woman who speaks.
A NAMED person who is not in this list and speaks: use the code `<NN><letter>` where NN is your block number as two digits and the letter is a, b, c … (e.g. `04a`, `04b`), and write one line
`04a | NAME IN CAPITALS | one-line voice description (age, manner)` in `tr/speakers_NN.txt` (the pipeline adds it). The same person who speaks in two blocks may have two codes with the same NAME. Use ONLY names
that appear in the text; never invent a name. (If the Russian never gives a speaker a name, use `M`/`W`.)
Tag every quoted line to ITS OWN speaker: `|NN| “Savely, shall you be long?” |N| asked Natalya Nikolaevna. |T| “Not long.”` Narrator words between quotations are `|N|`.
A long speech or tale that fills whole paragraphs is tagged to the speaker on every paragraph. Tuberozov's diary (chapter I.5) and any letter, note or petition read aloud are read in the voice of
the writer: tag every paragraph of the diary `|T|`, including the dating line, and the "Она." / "Я." script-like exchanges inside it (the whole stays Tuberozov's). A thought in direct form with
quote marks belongs to the thinker. Where a speaker quotes someone inside his speech, the whole stays the outer speaker's. When one paragraph holds speech by several people, every change gets its own mark, in the
order of the Russian; never put a mark in the middle of a sentence unless the Russian changes voice there; quotation marks stay inside the speaker's piece. Untagged quotes inside narrator paragraphs are the
commonest fault: check that every “ ” in your line has the right `|X|` before it. Where the Russian dash dialogue has the author's words inside one speech (— сказал он, — …), the English line continues the
same speaker after the narrator's words: `|T| “…,” |N| said Tuberozov, |T| “…”`.

## Gloss file, titles, names
`tr/gloss_NN.txt`: one line per foreign phrase, Church Slavonic formula, Ukrainian saying, term, historical figure or joke the English reader needs: `phrase | meaning` (a distinct phrase once;
for a foreign phrase: the phrase exactly as in the text, then the English; for realia: `term | one-sentence explanation`). Real words only; 10-60 lines per block.
`tr/titles_NN.txt`: one line per chapter that STARTS in your block: `I.1 | English title (2-5 words) | Русское название (2-5 слов)`: evocative names of what happens in the chapter, for the table of
contents; no spoilers beyond the chapter; titles must differ from each other.
`tr/names_NN.txt`: new names or terms you had to decide that are not in this sheet: `Russian | English | note`.
