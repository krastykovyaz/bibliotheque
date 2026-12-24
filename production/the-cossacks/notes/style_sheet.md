# The Cossacks: translation style sheet (all translators follow it exactly)

Tolstoy, «Казаки» (1863), 42 chapters. The English is made for this edition (a careful literary translation of the Russian in `source_clean.json`), paragraph for paragraph.
It will be read aloud by a full cast, so the English must read well aloud: clear sentences, no clumsy calques. Do NOT consult or copy any published English translation (Maude, Garnett, Carmichael, etc.): translate from the Russian.

## What to deliver
- One text file per block: `tr/NN_<first>-<last>.txt` (the block's file name is given in your brief), UTF-8, plus a terms file `notes/terms_blockN.txt`.
- Source: `notes/src_block_N_*.txt` (lines `7| Russian paragraph`; `== IV` opens chapter IV). Read it in full, with care, before translating each chapter.
- A line of your file = ONE Russian paragraph, in the same order, same count. Never merge, split, drop or add a paragraph, a sentence or a clause. Do not explain, do not summarise, do not soften.
  Every author's note in [square brackets] in the Russian stays, translated, in the same place, in square brackets.
- Chapter header line: `== I` (the Roman number, as in the source). No other lines (no comments, no blank-line meaning; blank lines are ignored).
- Check yourself: `production/pipeline/.venv/bin/python check_tr.py tr/NN_....txt` (run it in the book folder `production/the-cossacks`). Fix every ERROR. A WARN on length ratio means look again for a dropped or added passage (warnings on very short or very long songs and lists are fine).

## Speakers (for the voice cast): marks inside the line
Code letters: N narrator, O Olenin, V Vanyusha, E Uncle Eroshka, M Maryanka, L Lukashka, U Ustenka, T Mother Ulita, D Daddy Ilya Vasilyevich (the cornet, Olenin's landlord),
B Beletsky, Z Nazarka, G Girchik, C Cossack officers (sotnik, sergeants/uryadniks, the cordon chief, the army officers who command), K other Cossack men (a crowd, Kirka, Fomushkin, Burlak,
Ergushov, anyone not listed), W women and girls (other than Maryanka, Ustenka, Ulita: the girls' chorus, village women), H men of other peoples (Tatar/Nogai/Kabardian scout and interpreter, Chechens),
P Russian soldiers and officers of the army and other Russian characters not listed.
- A paragraph with no direct speech: no marks at all (narrator).
- A paragraph that is entirely one person's speech: the line starts with `|O|` etc. Example: `|E| “Well, my dear, drink up!”`
- A paragraph that mixes: put a mark at EVERY change of voice. A mark that is not at the very start of the line needs `#anchor`: the Russian words (copied exactly, with the dash if the piece starts with a dash)
  at which that Russian piece begins; the anchor must occur exactly once in that Russian paragraph. Example, Russian
  `— Ну, — сказал Лукашка, — пойдем.` becomes `|L| “Well,” |N#— сказал Лукашка| said Lukashka, |L#— пойдем| “let us go.”`
  Russian `Он сказал: «Не трогай», — и ушёл.` becomes `He said: |L#«Не трогай»| “Don’t touch it,” |N#— и ушёл| and went away.` (the first piece may be narration without a mark).
  The pieces of the English must correspond, in order, to the pieces of the Russian (speech, the author's words, speech again): the English words after a mark translate the Russian from its anchor to the next anchor.
- Tag what is a person's own direct speech, letter, written note, song or direct thought (in quotation marks or after a dash) when it is a full utterance (about four words or more).
  A letter or a diary entry that a character writes belongs to that character (`|O|`). A song belongs to the singer (the girls' chorus: `|W|`).
  Very short quotations inside narration (a nickname, one shouted word, a name of something) are left with the narrator, no mark.
- Never put marks inside a quotation that belongs to the speaker (e.g. Eroshka quoting another person stays Eroshka's voice).
- Choose the speaker by who actually speaks, not by who is named in the author's words. If a minor Cossack speaks and no code fits, use K (men), W (women/girls), C (officers), P (Russians), H (non-Russians).
- Cossack officers C: the sotnik, the uryadniks and the cordon chief who give orders; the army colonel and generals who command are C as well.

## English style
- Literary, flowing, faithful: keep Tolstoy's sentence rhythm, his repetitions and his plain strong words. Do not modernise slang, do not add archaic flourishes. British spelling (colour, honour, grey).
- Quotes: curly “ ” for speech, ‘ ’ inside, ’ for apostrophes. Dashes: use the em dash — only where the English needs one; otherwise commas/colons. Ellipses: three dots.
- Dialogue: the Russian dashes become quotation marks. Cossack speech is lively, earthy, colloquial but not a stage dialect (no “gonna”, no invented spellings). Eroshka's talk is rambling, boastful, tender, full of
  proverbs and “eh”; he calls people “my dear”, “my lad”, “little father”-style address as the Russian does; his oaths are mild (“devil take it”, “the devil”, “damn”) as in the Russian.
- Olenin’s and the narrator’s English is educated, thoughtful; Beletsky’s is a worldly Petersburg officer’s, he speaks French phrases: leave French/Latin-script phrases exactly as in the Russian (do not translate them, do not translate the editors’ glosses, they are not in the source).
- Numbers: small numbers in words; keep figures where the Russian has digits (e.g. “80 versts” → “eighty versts” is fine; years and dates as figures).
- Songs and verse: one line = one paragraph, the verse lines of a song joined in one line, each original line ended with a comma/semicolon/full stop so it can be sung or read; render the sense and rhythm, rhyme if natural.
- Never translate a Cossack word by an invented gloss in the text; use the fixed forms below. The author's own footnotes (in [brackets] in the source) are translated.

## Fixed names and terms (use exactly)
Dmitry Andreyevich Olenin (“Mitya” to friends and in his own thoughts; the Russian “Дмитрий Андреич” → “Dmitry Andreyevich”; colloquial “Андреич” → “Andreyich”; “Mitrich” as the Russian has it);
Vanyusha (Ivan Vasilyevich, servant); Uncle Eroshka (“Uncle Eroshka”, “Eroshka”, “the old man”; his speech “daddy/uncle”: “uncle” stays in the addresses of the young to him);
Maryanka (Marianka, Marianushka → “Maryanka”, “Maryanushka”); Lukashka (“Luka” when the Russian says Лука; “Lukashka” as Лукашка; Marka = Eroshka’s insulting pet name “Marka”); Nazarka (Nazar); Mother Ulita (“Mother Ulita”, “old Ulita”; бабука = “mother” in the Cossack way: translate “mother” / “Mother”);
Ustenka (Ustinka → “Ustenka”); Beletsky; Girchik (Gireï-khan: “Girei-khan”, the Nogai Lukashka’s kunak, “Girei-khan”); Ilya Vasilyevich (“the cornet Ilya Vasilyevich”, addressed “Ilya Vasilyevich”);
Kirka, Fomushkin, Burlak (Uncle Burlak), Ergushov, Rodka, Gurka: simple transliteration. Moscow, Stavropol, Kizlyar, Grozny, Nogai steppe, Terek, Chechnya: usual English forms; the Greben Cossacks → “the Greben Cossacks”.
Retain (no italics, lower case): stanitsa (Cossack village), kordon (a Cossack frontier post: “cordon”, plural “cordons”; use “cordon”), abrek, djigit (djigit), kunak, saklya, burka, cherkeska, beshmet, papakha, shashka, kinzhal,
arba (cart), chikhir (the new red wine), chapura (the drinking vessel: “chapura”), aul (a mountain village), gazyr (cartridge case on the cherkeska, “gazyr”), chambars (loose breeches), Allah, Bismillah, yakshi (Tatar: good).
Ranks and Russian realities: khorunzhy → “cornet”; sotnik → “sotnik”; uryadnik → “sergeant”; ataman → “ataman”; praporshchik → “ensign”; yunker → “cadet”; polkovnik → “colonel”; “your honour” (vashe blagorodie), “your excellency”.
Measures and money: verst, sazhen, arshin, pood, desyatin, rouble, kopeck, grivennik (“ten-kopeck piece”): keep. Fish/animals: shamaika (a small river fish: “shamaika”), pheasant, boar, stag, jackal.
“Stanitsa” always; “the Terek”; “the Cossack women” / “girls”; “khorunzhy’s house” = “the cornet’s house”; kordon = “cordon post” first time then “cordon”.
Forms of address: “Uncle” (дядя) for Eroshka; “батюшка” as address → “my dear sir”/“father” as the context needs; “Daddy” is only the cast name of Ilya Vasilyevich, not a word of the text.

## Terms file
`notes/terms_blockN.txt`: one line each: `term | short plain-English gloss for a glossary` for the foreign / Cossack / Chechen / Tatar / historical words that you leave in the English text (distinct words only, 15-60 lines).
