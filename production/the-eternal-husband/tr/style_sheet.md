# The Eternal Husband (Dostoevsky, 1870): style sheet for the English translation (names, terms, format)

Spelling and register: British spelling (colour, grey, honour). Literary prose of a Petersburg psychological novel: plain, exact, nervous, ironical; Dostoevsky's sentences are long,
broken by dashes, parentheses, ellipses (…), repetitions and exclamations: keep that rhythm and breathlessness, break a sentence only when English cannot carry it. Keep his
repetitions, self-interruptions, italic emphasis (the text has no markup; render the stress by word order). Keep every paragraph as ONE line, in the order of the Russian, nothing
dropped, nothing added (no explanations inside the text, no stage directions, no inserted "he said"). Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’.
Not copied from any existing translation (Garnett, Hogarth, McDuff, Katz, Pevear and so on): translate fresh from the Russian, and do not consult or quote one.

## Names (always like this)
- Alexei Ivanovich Velchaninov ("Velchaninov", "Alexei Ivanovich"); his old servant Mavra; the maid Pelageya.
- Pavel Pavlovich Trusotsky ("Pavel Pavlovich", "Trusotsky"; Velchaninov's clipped "Pal Palych" only if the Russian has Палыч: give "Palych"). The Russian often says just "Павел Павлович": keep "Pavel Pavlovich".
- Natalya Vasilyevna (Pavel Pavlovich's late wife); their daughter Lisa ("Lisa"; "Lizochka" for Лизочка; in the mouth of Pavel Pavlovich "Lisa" too); Pavel Pavlovich's pet name for his wife in memory: as the Russian.
- Klavdia Petrovna Pogoreltseva ("Klavdia Petrovna"; the Pogoreltsevs, her husband Alexander? only as the Russian says); Marya Sysoyevna (the Pogoreltsevs' housekeeper/servant, as the Russian says); Pokrovskoe? no: place names below.
- Stepan Mikhailovich Bagautov ("Bagautov"); Alexander Lobov ("Lobov", "Sasha" only where the Russian says Саша); Predposylov (Semyon? only as written: just "Predposylov"); Semyon Semyonovich (Pavel Pavlovich's old chief, "His Excellency Semyon Semyonovich").
- The Zakhlebinins: Fedosei Petrovich Zakhlebinin; his daughters Katerina Fedoseyevna, Nadezhda Fedoseyevna ("Nadya", "Nadenka", "Nadezhda Fedoseyevna"), Alexandra Fedoseyevna ("Sasha", "Sashenka", "Alexandra Fedoseyevna"); Marya Nikitishna (Nadya's friend); Mavriky? only as written; Golubenko, Stupendyev, Kobylnikov, Lipochka, Mitenka (Pavel Pavlovich's pet name for Velchaninov? only as the Russian has it): transliterate as written.
- Surnames in English-feminine/neutral form as in the Russian (Pogoreltseva, Zakhlebinina is "Madame Zakhlebinina"). Patronymics in full: Fedoseyevna, Vasilyevna, Sysoyevna, Nikitishna, Petrovna.
- Chapter titles are given elsewhere; you do not translate them.

## Voice of the speakers
Pavel Pavlovich talks in an obsequious, ornate, buffooning, sticky manner with the old servile particle "-с" (да-с, нет-с, извольте-с): render it as a consistent little habit ("yes, sir", "if you please, sir", "just so, sir", "I beg your pardon, sir"), not on every line,
plus his flowery phrases, tears, giggles ("хи-хи"), childish diminutives, and then suddenly venom. Velchaninov is educated, quick, irritable, ironical, proud. Lisa speaks like a frightened eight-year-old, short and simple, no baby talk.
"Вы"/"ты": English has one you; show intimacy and contempt through wording only where it matters (Velchaninov's sudden "ты" to Pavel Pavlovich, the children's "ты").
Forms of address: "my dear fellow", "my dear sir", "my friend", "my dear" (голубчик, батюшка, милый, дорогой), "madam" (сударыня), "sir" (сударь), "Your Excellency".

## Terms
verst (keep "verst"), kopeck, rouble ("rouble", "three-rouble note"), "a note"; "Petersburg" (not St Petersburg); Nevsky Prospect; streets as the Russian: Meshchanskaya Street, Podyacheskaya Street, Smolny; the Pokrovskaya... as written in the Russian and glossed;
dacha ("dacha"), "summer cottage" only where the Russian does not say dacha; izvozchik = "cabman", "cab" ("droshky" for дрожки, "calash" for коляска, "carriage" for карета); samovar; "sazhen"; "pood"; "tarantass" etc. as in the Russian.
Ranks and institutions: "статский советник" = "Councillor of State" (state councillor), "надворный советник" = "Court Councillor", "титулярный" = "titular councillor", "коллежский асессор" = "Collegiate Assessor", "превосходительство" = "Your Excellency", "департамент" = "the department", "казённая палата" = "the Treasury Chamber"; "тяжба" = "lawsuit"; "поверенный/адвокат" as the Russian has it; "губернский город" = "the provincial town"; "уездный" = "district"; "камер-юнкер" = "gentleman of the bedchamber"; "нигилист" = "nihilist" (lower case).
"Т." the provincial town where Velchaninov lived nine years ago: "T——" (as in the Russian: T., one capital letter with a long dash); keep initials as the Russian gives them.
Historical and literary names in the usual English form: Turgenev ("A Provincial Lady", Turgenev's comedy "Провинциалка"), Shchedrin, Glinka, Haydn, Quasimodo, Thersites, Hamlet etc.
Concrete scenes of church, funeral, the cemetery, the knife, the razor: keep their exact objects (razor = "razor").

## Foreign words
French phrases (vaurien, Noblesse oblige, maman, m-me, m-lle, etc.) are left exactly as written in the Russian (with their accents), inside the English line; the English reader gets the meaning from the book's glossary: for every French/German/Latin phrase you leave, add one line to your gloss file (see below). Do not translate it in the text. Abbreviated "m-me", "m-lle" are given as "Mme", "Mlle" (these two only).
Where Dostoevsky quotes a word in italics or a jargon (nihilist, "Provincial Lady", etc.) render it plainly; nothing explained in the text.

## Output format (a tr/ file, one per block)
`== I` on a line by itself opens a chapter (I..XVII, the chapter keys of source_clean.json). Then ONE LINE per Russian paragraph, in order, exactly as many lines as the Russian has paragraphs.
Speakers: text before the first mark is the narrator's. `|X|` switches the speaker from there on. Codes:
N narrator; V Velchaninov; P Pavel Pavlovich; L Lisa; K Klavdia Petrovna; B Bagautov; R Predposylov; D Nadya (Nadezhda Fedoseyevna); Z Zakhlebinin; A Alexandra Fedoseyevna; T Katerina Fedoseyevna;
M Marya Nikitishna; S Marya Sysoyevna; Y Mavra; H the doctor; O Lobov; E Natalya Vasilyevna (her written words or words quoted from her); X any other unnamed man who speaks (cabman, servant, official, passer-by);
W any other unnamed woman who speaks; C an unnamed child. A named person who speaks and is not in this list: use X or W, and add a line `speaker | Name | chapter-paragraph` to your tr/new_speakers_<block>.txt.
The narrator of the novel is a third-person narrator close to Velchaninov: his reported thoughts that are not in quotation marks stay |N|.
Tag every quoted line to ITS OWN speaker: `|V| “Is it you?” |N| said Velchaninov... |P| “It is, sir.”` Narrator words between quotations (said X, he cried, he added) are |N|.
A long speech or story that fills whole paragraphs is tagged to the speaker on every paragraph: `|P| “…”`. Letters and notes are read in their writer's voice (Pavel Pavlovich's in P, Natalya Vasilyevna's in E).
Thoughts in direct form (“he thought: …”) with quote marks belong to the thinker. Where a speaker quotes someone inside his own speech, the whole stays the outer speaker's.
A paragraph with no mark = narrator only. When one paragraph holds speech by several people, every change gets its own mark, in the same order as in the Russian. Never put a speaker mark in the middle of a sentence unless the Russian sentence itself changes voice there.
Quotation marks stay inside the speaker's piece (open and close in the same piece). Untagged quoted speech inside a narrator paragraph is the most common fault: check for it.
Remember that in the Russian the dialogue is set with dashes (—), not quotes: a line starting with — is speech, and text after "— сказал он —" is narrator again.

## Gloss file
`tr/gloss_<block>.txt` (block number as in your file name, e.g. gloss_01.txt): one line per foreign phrase or term the English reader needs: `phrase | meaning` (for a French phrase: the phrase exactly as in the text, then the English). Real words only; one line per distinct phrase.
For historical figures/terms/realia (a rank, a coin, a street, a literary allusion): `term | one-sentence explanation`. Aim at about 6-15 entries per chapter pair: only what a modern English reader truly needs.
