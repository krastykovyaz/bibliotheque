# The Frigate Pallada: ADDENDUM to style_sheet.md for blocks 6-14 (Volume I, chapter III «Плавание в Атлантических тропиках» and chapter IV «На мысе Доброй Надежды»)

Everything in style_sheet.md still holds (voice, one line per paragraph, dialogue quotes, speaker marks, gloss files, output format). The chapter keys of the source are now `III` and `IV` (chapter IV is the long Cape chapter; its
inner headings «Капштат.» and «Капская колония.» are short paragraphs of their own: translate them as "Cape Town." and "The Cape Colony." exactly as paragraphs). Block headers: `== III` / `== III @41` / `== IV` / `== IV @18`
(`@n` = number of the first paragraph of your piece, as printed by show_block.py). A block may cross a chapter (block 7 starts in III and goes on in IV: then two headers, `== III @41` ... `== IV`).

## Places and people of these chapters (use exactly)
- Cape Verde Islands (острова Зеленого Мыса), St Jago (С.-Яго), Porto Praya, the North-East trade wind (норд-остовый пассат), the South-East trade (зюйд-остовый), the calms (штилевая полоса), the Equator, Tropic of Cancer / Capricorn, flying fish, bonitos, albatross, Cape pigeon, Cape of Good Hope.
- False Bay (Falsebay), Simon's Bay (Саймонсбей), Simonstown (Саймонстоун), Cape Town (Капштат), Table Mountain (Столовая гора), the Lion's Head (Львиная гора), the Devil's Peak (Чертов пик), the Botanical Garden, Welch's Hotel
  (Mrs Welch = мистрис Вельч), the Cape Colony (Капская колония), Paarl (Паарль), Stellenbosch (Стелленбош), Wellington (Веллингтон), Worcester (Устер = Worcester, the Russian writes it as pronounced: render "Worcester"), Somerset (Соммерсет), Hottentot Holland, the Berg River, Table Bay, Groenberg (Гринберг), Constantia (Констанция), Wynberg (Винберг), Kaffraria (Кафрария), Port Elizabeth.
  Where the Russian spells an English or Dutch name in Cyrillic and the real name is certain, use the real name; where it is not certain, transliterate as the Russian does and put `Russian | English | uncertain` in names_NN.txt.
- Persons: Vandyk (Вандик, the Cape-coloured coachman who drives the party), Mr Ben (мистер Бен, a colonist, host in Wellington), Posyet (Посьет, Lieutenant K.N. Posyet, the frigate's officer), Father Avvakum (отец Аввакум),
  Zelyony (Зеленый; a travelling companion, write "Zelyony", the nickname), the Baron (барон = Baron Kridner of the earlier blocks, only "the Baron"), Goshkevich (Гошкевич), Korsakov (Корсаков), Grandad (дед),
  Pyotr Alexandrovich (Петр Александрович = Tikhmenev, the wardroom caterer), Dr Whetherhead (доктор Ведерхед), Seyolo (Сейоло, the captured Kaffir chief: render as "Seyolo" and gloss "Chief Sandile"), Savich (Савич), Popov (Попов).
  The schooner «Восток» = the schooner Vostok; the transport «Двина» = the transport Dvina. Colonel Mackinn / Meklin = write as the Russian spells ("Meklin") and gloss.
- Period terms of the Cape (this is an 1850s text; keep its terms, gloss each once in gloss_NN.txt, do not modernise and do not add editorial comment inside the text): готтентоты = Hottentots, кафры = Kaffirs (British Kaffraria,
  the Kaffir wars: the historical names), малайцы = Malays (the Cape Malays), негры = Negroes where the Russian uses it as a noun; "black(s)" / "black people" where the Russian says «черные»; «цветные» = coloured people;
  бур/голландцы = the Dutch (Boers only if the Russian says «буры»); фермер = farmer; готтентот-мальчишка = the Hottentot boy; «картинка» (the author's word for the lunchtime beauty on the table) = keep as «picture» only if clear from context,
  otherwise as the Russian says; жид = "Jew" (the Russian uses the period slur once or twice about the doctor; render as "Jew" and list the sentence in names_NN.txt so that the editor can decide).
- Money: фунт стерлингов = pound sterling; "риксдоллар" = rixdollar; "шиллинг", "пенс". Measures: английская миля = English mile (mile); верста = verst; "мор" / "морган" = morgen where used.
- Statistics and history in chapter IV (the essay «Капская колония» about the colony: paragraphs ~76-133): keep the figures exactly (numbers, dates, years: "1493", "34 000", "1802"), keep the plain official style of the essay; foreign
  words in Latin letters (Gegenwart, Algoabay...) stay as printed. These paragraphs are narration only: no speaker marks.
- The sketches in the tropics contain a few Russian songs and verse (Benediktov's poem to the author; snatches of songs that Zelyony sings): verse = English verse, lines joined with " / ", rendered in rhythm; mention the title in gloss_NN.txt.
- Everything the narrator quotes from a friend's letter or imagines is "…" inside the narrator's paragraph, tagged only if it is a real conversation.

## Speaker codes
Existing named speakers keep their NAME exactly (a new code is needed in each block, but the NAME in capitals must be identical to the one already used): GRANDAD, FATHER AVVAKUM, TIKHMENEV, BARON KRIDNER, BOLTIN, LOSEV, BUTAKOV, IVAN PETROVICH, PROKHOR.
New recurring speakers (use only if they really speak in your block) and their NAMES: VANDYK, MR BEN, POSYET, ZELYONY, DR WHETHERHEAD, SAVICH, POPOV, THE BARON (the baron of this chapter is BARON KRIDNER: use "BARON KRIDNER"), GOSHKEVICH, KORSAKOV.
Do not invent a name: a speaker whom the text does not name is `M` / `W`. Before you write a code line look at the existing tr/speakers_*.txt files (cat them) and do NOT repeat a name/description that is only needed once more: a line
`NNx | NAME | description` for each speaker of your block is still required (one line per name per block), even when the name occurred in an earlier block.
