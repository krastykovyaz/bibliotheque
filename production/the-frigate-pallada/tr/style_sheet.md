# The Frigate Pallada («Фрегат «Паллада»», Goncharov, 1858): style sheet for the English translation (blocks 1-5 = Chapters I and II of Volume I)

ONE style for all translators. Read all of it first. If something is not covered, choose the plainest form, use it consistently, and write it in your `tr/names_NN.txt`
(`Russian | English | note`) so that the editor can reconcile.

## Voice and register
British spelling (colour, grey, harbour). The narrator is Ivan Goncharov himself, a Petersburg official and novelist of forty, writing letters to his friends from the frigate: urbane, ironic about himself
(a "homebody" who has been shipped round the world), fond of long, balanced sentences, comic exaggeration, mock-heroic comparisons, sudden lyrical passages (sea, sky, tropics), little sketches of
people (sailors, the English) and digressions on civilisation. Render the SOUND: literary, vivid, exact, warm, dry; not archaic-stiff and not modern slang. Keep long sentences long where English can carry them.
Keep every paragraph as ONE line, in the order of the Russian, nothing dropped, nothing added (no explanations in the text, no stage directions, no inserted "he said").
Keep repetitions, ellipses (…), exclamations, "?!" and dashes. Keep the jokes funny; where a pun cannot be carried, keep sense and tone and add a gloss line.
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’ (a third level back to “…”). The Russian dialogue dash (—) is replaced by quote marks; "said X" stays the narrator's.
A quotation in «…» (a book, a remembered saying, the author's imaginary remarks of a friend) is also “…”.
Not copied from any existing translation: translate fresh from the Russian; do not consult, recall or quote one.
Source: `source_clean.json` (read the Russian with `../pipeline/.venv/bin/python show_block.py N`, run in the book folder; never edit the source). The two chapters are keys `I` and `II`.
Verse (Benediktov, Maykov, Pushkin etc., set one stanza per paragraph in the source or quoted inside a paragraph) is rendered as English verse, lines separated by " / " if the source is a verse paragraph;
a verse line quoted inside prose is rendered in rhythm, rhyme optional but keep the music.

## Names and places (always like this)
- The narrator "I" = Goncharov, never named in the text except where it is; the friends addressed ("you", "friends") stay "you".
- The frigate "Pallada" = the frigate Pallada (write "Pallada"; the ship is "she"). Her captain Ivan Semyonovich Unkovsky (Иван Семенович Унковский): "the captain"; the admiral/commander of the squadron = "the Admiral" (Putyatin,
  Путятин, if named: Admiral Putyatin). The senior officer nicknamed "дед" = "Grandad" (the sailors' and officers' affectionate nickname for the senior officer: "Grandad"; gloss once). Baron Schlippenbach (барон Шлипенбах),
  Baron Kridner (барон Криднер, as the text spells it), K.I. Losev (К.И. Лосев), O.A. Goshkevich (О.А. Гошкевич, "the interpreter"), Voin Andreevich Korsakov (Воин Андреевич Корсаков), Pyotr Alexandrovich Tikhmenev
  (Петр Александрович Тихменев; "Tikhmenev"), Terentyev (Терентьев); keep initials as the Russian has them. Faddeev (Фаддеев) = the narrator's servant "Faddeev"; his comic speech stays comic (short, stubborn, "ничего-с" = "it's nothing, sir").
- Places: Kronstadt, the Gulf of Finland, Gotland, the Sound (Зунд = "the Sound"), Kattegat, Skagerrak, the German Sea (Немецкое море = "the German Sea", the old Russian name of the North Sea; gloss once), the Dogger Bank,
  the Galloper light, the British Channel (Британский канал = "the English Channel"), Dover, Spithead (Спитгедский рейд = "the Spithead roads"), Portsmouth, Southsea, Portsea, Gosport, the Isle of Wight (the text's «Байт» = "the Isle of Wight"),
  London, the Thames, St Paul's, Westminster, Regent Street etc. in English, "Kemperdown" (Кемпердоун = the old hulk "Camperdown"? write "Kemperdown" as the Russian does and gloss), Bay of Biscay, Cape Finisterre, Cape St Vincent, Madeira, Funchal, Lisbon, Cadiz.
  Spell English street/place names in the original Latin letters when the Russian prints them so (Regent-street etc.).
- English words quoted in the Russian text in Latin letters stay as written in Latin letters (yes sir, no sir, goddam).

## Naval and travel terms (use these)
фрегат = frigate; корабль = ship; шлюпка = boat / ship's boat; ялик = jolly-boat / skiff; рейд = the roads (an anchorage) or "the roadstead"; якорь = anchor; кают-компания = the wardroom; каюта = cabin; палуба = deck;
шканцы = the quarterdeck; ют = the poop; бак = the forecastle; трюм = the hold; камбуз = galley; кубрик = the crew's quarters / "the seamen's deck"; вахта = the watch; вахтенный офицер/начальник = the officer of the watch;
штурман = the navigator / the master; боцман = boatswain; матрос = sailor / seaman; гардемарин = midshipman; мичман = sub-lieutenant (ensign): "ensign"; лейтенант = lieutenant; капитан-лейтенант = lieutenant-commander;
старший офицер = the first lieutenant; лоцман = the pilot; бейдевинд = close-hauled ("крутой бейдевинд" = "hard on the wind"); качка = the rolling / pitching; марс = the top; ванты = shrouds; реи = yards; паруса = sails; кливер = jib;
грот/фок/бизань = the mainmast, the foremast, the mizzen; склянки = bells; узел = knot; морская миля = nautical mile ("league" only if the Russian says "лига"); сажень = fathom/sazhen: "fathom" for the sea, "sazhen" on land;
верста = verst; аршин = arshin; фут = foot; пуд = pood; the Admiralty; кортик = dirk; гамак = hammock; "ром" = rum; "грог" = grog.
Time: the ship keeps dates in the OLD STYLE (the Russian calendar); the Russian gives both "2/14 ноября": render as "2/14 November".
Money and English life: фунт стерлингов = pound sterling; шиллинг = shilling; пенс = penny; омнибус = omnibus; кэб = cab; пансион = lodgings; клуб = club; пудинг, ростбиф, портер, эль, хересы keep in English; "beefsteak".
Russian realia: барин = the gentleman/the master; приказчик = the steward/bailiff; "вицмундир" = uniform coat (frock coat of the civil service: "uniform coat"); "чиновник" = official/civil servant;
"Петергоф, Парголово" keep; "Нева" = the Neva; "Колхида"/"аргонавт" = Colchis/Argonaut; "ex officio", "ad libitum", "decorum" stay Latin.

## Foreign words
French, Latin, German, English and Spanish phrases that the Russian prints in LATIN letters are left exactly as written (with accents) inside the English line. For every one add a line to your gloss file: `phrase | English meaning`
(each distinct phrase once per block). If the Russian gives a foreign phrase in Cyrillic transcription, translate it as ordinary Russian. Historical and literary names in the usual English form (Wellington, Nelson, Byron, Cooper, Marryat,
Columbus, Napoleon, Ptolemy, Aristotle, Pylades (Пилад), Phidias, Canova, Hamlet...). Biblical names in the usual English Bible form.

## Output format (a tr/ file per block)
File names: `tr/<block file name>.txt` as in `blocks.json` (e.g. `tr/01_I.1-36.txt`), UTF-8. Your block is `blocks.json` entry N; print the Russian with
`../pipeline/.venv/bin/python show_block.py N` (run it in the book folder; for long blocks print it in slices with `... N | sed -n 'a,bp'`).
`== I` on a line by itself opens a chapter; if your block begins INSIDE a chapter the header is `== I @37` (the number of the first paragraph of your piece). Then ONE LINE per Russian paragraph, in order, exactly as
many lines as the Russian paragraphs of your range (check_tr.py counts them). No blank lines, no comments. Check yourself with `../pipeline/.venv/bin/python check_tr.py tr/<your file>.txt`; it must say OK; read
what it lists (LEN, DIALOGUE-UNTAGGED, QUOTES) and fix real faults. Write the file in several pieces if it is long (append), keep a safe copy as you go.

## Speakers (voices)
Text before the first mark is the narrator's (Goncharov; he is the narrator even when he quotes himself in a conversation: use N for the narrator's own quoted words too). `|X|` switches the speaker from there on. A paragraph with
no mark is narrator only (do not mark a paragraph that is entirely narration). Fixed codes: `N` narrator; `M` any unnamed man who speaks (a sailor, a pilot, a servant, an Englishman, an officer without a name);
`W` any unnamed woman who speaks; `F` Faddeev; `U` Captain Unkovsky. A NAMED person who is not in this list and speaks: use the code `<NN><letter>` where NN is your block number as two digits and the letter is a, b, c ...
(e.g. `02a`) and write one line `02a | NAME IN CAPITALS | one-line voice description (age, manner)` in `tr/speakers_NN.txt` (the pipeline adds it). Use ONLY names that appear in the text; the nickname "Grandad" (дед) is a name:
`GRANDAD`. Never invent a name. Imaginary speakers whom the narrator quotes (his friends, "a Russian landowner" and his steward in the "silhouette" sketch) may be tagged `M`/`W` or, if they have a name in the text, by name;
in the sketch of the English and Russian gentleman (the steward conversation) tag each speaker (the gentleman `M`, the steward a separate code, e.g. `03a | THE STEWARD | ...`).
Tag every quoted line to ITS OWN speaker: `|N| I asked him: |M| “Which way is the wind?”`. Narrator words between quotations are `|N|`. A long speech filling whole paragraphs is tagged to the speaker on every paragraph.
Letters and verses read aloud are in the narrator's voice (no tag). Untagged quotes inside narrator paragraphs are the commonest fault: check that every “ ” that is a character's speech has the right `|X|` before it
(a quotation of a book, a saying, a thing the narrator says to himself or imagines a friend saying may stay inside the narrator's paragraph without a tag; but real conversation must be tagged).

## Gloss file, titles, names
`tr/gloss_NN.txt`: one line per foreign phrase, term, historical figure or joke the English reader needs: `phrase | meaning` (a distinct phrase once; for a foreign phrase: the phrase exactly as in the text, then the English;
for realia: `term | one-sentence explanation`). Real words only; 10-50 lines per block.
`tr/titles_NN.txt`: only for blocks that start a chapter. Chapter titles are fixed by the editor (not needed).
`tr/names_NN.txt`: new names or terms you had to decide that are not in this sheet: `Russian | English | note`.
