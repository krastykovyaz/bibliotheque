# The Duel (Kuprin): translation style sheet (all translators follow it)

Work in production/the-duel-kuprin (call it the book folder). Python: ../pipeline/.venv/bin/python.
Russian text: `../pipeline/.venv/bin/python show_ru.py XIV` prints chapter XIV as numbered paragraphs `[n] text` (source_clean.json; never edit it).

## The job
Your own careful literary English translation of the chapters you are given, PARAGRAPH FOR PARAGRAPH: exactly one output line per Russian paragraph, in order, nothing dropped, nothing added, nothing summarised.
Translate afresh from the Russian; do not recall, copy or paraphrase any existing English translation. Kuprin's voice: plain, vivid, physical, sometimes ironic, sometimes lyrical;
long sentences stay long, short ones short. Keep the author's punctuation rhythm (ellipses, exclamations, dashes), repetitions and the characters' speech habits (Bek's and Gaynan's broken Russian, Sliva's and the soldiers' rough talk,
the officers' coarseness, Nazansky's solemn eloquence). Keep censored words as in the Russian (`б.....`, `........`). No translator's notes, no footnotes, no bracketed explanations.

## Output files (one pair per chapter; NN is the chapter number with two digits)
`tr/NN_ROMAN.txt`  e.g. tr/05_V.txt, tr/14_XIV.txt, and `tr/NN_ROMAN.scenes.txt`.
tr file:  first line `== ROMAN` (e.g. `== XIV`), then one line per Russian paragraph (no blank lines, no numbers). Write the file in several pieces if it is long (e.g. with `cat >> file <<'EOF'`), never leave a paragraph out.
Quotation marks: curly double quotes “ ” for direct speech (the Russian dash dialogue becomes quoted speech), curly single ‘ ’ inside them; em dash — with no spaces; ellipsis … as in the Russian; apostrophes ’.
Do not use the characters `|` or `@` inside the English text. A line must not start with `@` or `==` except as described.

## Speaker marks (so that every quoted line is read by its own voice)
A line is narrator (N) until a mark. A mark `|X|` switches the speaker from there on; the English text after the mark belongs to X until the next mark. Every mark after the first piece of the line
must say where the RUSSIAN is cut: `|X#russian words|`, where `russian words` is an exact piece of the Russian paragraph (copy it, include the dash or the « where the new piece begins) that occurs ONCE in that paragraph
and is the first words of the new piece. The Russian text is cut exactly there (nothing is changed in it). A line that begins with a mark starts with that speaker.
Example. Russian: `— Идем, — сказал Ромашов, — уже поздно.`  English line:
`|R|“Come on,” |N#— сказал| said Romashov, |R#— уже| “it is late.”`
Russian: `Он повернулся к Бек-Агамалову: — Ты что? — И пошёл.` English: `He turned to Bek-Agamalov: |R#— Ты что?| “What is it?” |N#— И пошёл| And he walked off.`
Only tag direct speech, quoted thoughts and read-out letters; the author's words (“said Romashov”, descriptions) stay narrator. Do not cut a paragraph that is all narration (no mark).
Long speech of one person with a short author's tag in the middle is three pieces (R, N, R). Consecutive pieces by the same speaker may simply continue after one mark.
Codes: N narrator | R Romashov (also his quoted thoughts in first/second person; a picturesque third-person thought such as «И он рассмеялся горьким смехом» stays N) | Z Nazansky | S Shurochka (Alexandra Petrovna Nikolaeva), also her letter
| V Nikolaev (Vladimir Yefimovich) | C Colonel Shulgovich, the regimental commander | B Bek-Agamalov | L Sliva (the sergeant-major) | O Captain Osadchy | T Vetkin | K Khlebnikov (the soldier)
| G Gaynan (Romashov’s orderly, a Cheremis) | M Lbov (Ensign Lbov) | A Archakovsky | X any soldier not named above, or soldiers in chorus (shouts, replies in ranks)
| I Raisa Alexandrovna Peterson (also her letters) | E Lekh (Lieutenant-Colonel) | D Colonel Brem | Q Bobetinsky | P Peterson (her husband, Lieutenant Peterson) | F Fedorovsky (regimental adjutant)
| J any other officer or man (Mikhin, Zegrzht, Rafalsky, Diz, Migunov, Lieutenant-Colonel Lekh’s guests, waiters, a general, the doctor, a stranger) | H any other woman (also Nikolaev’s servants if women).
A reader of a letter or a document read out aloud in the text: the writer’s code for the quoted part. If two different minor speakers occur in one paragraph, use J (or H) for both; the voice just has to change from the narrator.
Always check each paragraph that has quotation or dialogue.

## Scenes (pictures for the video) and what to write in the scenes file
The audiobook video shows one picture at a time; a picture changes with a CHANGE OF PLACE OR TIME (or a new beat of the same place when it runs long). Aim for a new scene about every 400-550 English words (about 3 minutes of speech),
NEVER longer than about 700 words. Every chapter starts with a scene. In the tr file put a line `@name` right before the paragraph line where the scene starts (the scene starts with that paragraph).
Picture names: `NNx_slug` (NN = chapter number with two digits, x = a, b, c… in order inside the chapter, slug = 2-4 lowercase English words), e.g. `05a_nazansky_room`, `05b_river_bank`.
Reuse a name for a place that returns (the room, the parade ground, the Officers’ Club hall): write `@05a_nazansky_room` again with a later chapter’s earlier name; you do not need to describe a reused picture again.
You may reuse pictures defined in your own block only; if the place appeared in another block use a new name (another picture of the same place is fine).
In `tr/NN_ROMAN.scenes.txt` write one line per NEW picture name: `name | description` (English, 2-4 sentences, one line): the place, the time of day and light, the people present (use their names; they are drawn the same way throughout), the props and the mood.
Describe only what the text shows. Restraint: never draw violence, a death, a body, a hanging, a gun pointed at a person or the duel; show the surroundings, the survivors, the aftermath, the empty place, an object (the rope-less barracks, the grave, the pistol case closed).
Beatings of soldiers: show the parade ground or the rows of men from a distance, not blows. Prefer calm compositions: a figure, a room, a street, a window.

## Names and terms (always as below)
Characters: Yury (also Georgy) Alexeyevich Romashov, second lieutenant (“Romashov”; “Romochka” to Shurochka and the Nikolaevs; “Yury Alexeyevich”, “Georgy Alexeyevich” exactly as the Russian has them).
Alexandra Petrovna Nikolaeva = “Shurochka”; Vladimir Yefimovich Nikolaev = “Nikolaev”; Vasily Nilych Nazansky = “Nazansky”; Colonel Shulgovich; Captain Osadchy; Lieutenant Vetkin (Pavel Pavlovich);
Bek-Agamalov (“Bek”); Lieutenant Lbov = “Ensign Lbov” (подпрапорщик = “junior ensign”; Lbov is a young volunteer-ensign); Lieutenant Archakovsky; Bobetinsky; Zegrzht (Adam Ivanovich); Lieutenant-Colonel Lekh; Colonel Brem; Rafalsky; Mikhin;
Peterson and Raisa Alexandrovna Peterson (“Raisa”); Staff-Captain Diz; Fedorovsky; Sergeant-Major Sliva; Gaynan (a Cheremis, i.e. a Mari, orderly); Khlebnikov (the soldier); Mukhametdinov, Sharafutdinov, Zakharchuk, Ryaboshapka, Vedeneev, Yegorov, Yashishin,
Shapovalenko, Bobylev (keep these soldiers’ names transliterated simply; follow the Russian spelling given). Names not listed: transliterate simply (ю yu, я ya, ий/ый → y, ь dropped, ё yo, ж zh, х kh, ц ts, щ shch).
Ranks: подпоручик second lieutenant; поручик lieutenant; штабс-капитан staff-captain; капитан captain; подполковник lieutenant-colonel; полковник colonel; генерал general; фельдфебель sergeant-major; унтер-офицер non-commissioned officer or sergeant (“NCO” in narration; “sergeant” in speech);
ефрейтор lance-corporal; рядовой private; юнкер cadet; подпрапорщик junior ensign; вольноопределяющийся volunteer; ротный командир company commander; полковой командир regimental commander (“the Colonel”); полковой адъютант regimental adjutant; денщик orderly.
Forms of address: ваше благородие “Your Honour”; ваше высокоблагородие “Your High Honour”; ваше превосходительство “Your Excellency”; “господин подполковник” “Colonel” only if the Russian says polkovnik; otherwise “Lieutenant-Colonel” or “sir”.
Soldiers’ answers: так точно “Exactly so”; никак нет “No, sir”; слушаю “Yes, sir”; здравия желаю “Good health to you”; рад стараться “Glad to serve”; покорнейше благодарю “Humbly thank you, sir”.
Military: рота company; батальон battalion; полк regiment (“the N— Infantry Regiment”, N-ский полк “the N— Regiment”); смотр review; ученье drill; плац parade ground; караул guard; гарнизонная служба garrison duty; шашка sabre; шинель greatcoat;
офицерское собрание “the Officers’ Club” (“the Club” when short); ротная школа “the company school”; лагерь “the camp”; манёвры manoeuvres; поединок “duel” (the book’s title: “The Duel”); суд общества офицеров “the officers’ court of honour”;
“Colossus of Rhodes” for «колосс родосский». Town: “the town” (the Russian calls it only Z.). Units of measure: верста verst, аршин arshin, сажень sazhen, рубль rouble, копейка kopeck, целковый silver rouble.
Soldiers’ speech and officers’ oaths: render as plain rough English, no modern slang, no bowdlerising of the author’s meaning. Foreign phrases in the Russian (French, German, Latin) stay as written; ones that need no gloss are left in the original language.
Songs and verses: translate them as ordinary lines (verse lines as one paragraph line, the same way the Russian paragraph has them).
Chorus shouts such as «Смирно!» “Atten-tion!”, «Здравия желаем, ваше превосходительство!» “Good health to you, Your Excellency!” keep their stretched syllables with hyphens where the Russian has them.
Chapter XXIII is the report of Staff-Captain Diz: one narrator voice (J is allowed if you want, but keep N).

## Checks before you finish
1. `../pipeline/.venv/bin/python check_tr.py tr/NN_ROMAN.txt` must print `ok <number>` for each of your chapters (paragraph count equal to the Russian, valid marks and anchors; a `length ratio` warning means a paragraph may be dropped or padded: look at it).
2. Every `@name` in the tr file has a description line in the scenes file unless it was defined earlier in your own block; scene gaps no larger than about 700 words.
3. Read your English once against the Russian for omissions in the long paragraphs.
Then reply with a short report: chapters done, number of paragraphs, number of scenes and picture names, anything doubtful. Do not touch any file except your own tr/ files.
