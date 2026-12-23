# On the Eve (Turgenev, 1860): style sheet for the English translation (names, terms, format)

Spelling and register: British spelling (colour, grey, honour). Literary mid-Victorian prose, plain and exact, not archaic and not modern slang. Turgenev's sentences are
long and supple; keep their rhythm, break one only when English cannot carry it. Keep every paragraph as ONE line, in the order of the Russian, nothing dropped, nothing added
(no explanations inside the text, no stage directions, no inserted "he said"). Keep Turgenev's repetitions, ellipses (…), exclamations and dashes of speech.
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’. The Russian dialogue dash (—) is replaced by quote marks; the narrator's "said Elena" stays with the narrator.
Not copied from any existing translation: translate fresh from the Russian, and do not consult, recall or quote one. Source: source_clean.json (read the Russian paragraph by paragraph with python; do not edit it).

## Names (always like this; the Russian uses clipped patronymics, keep them clipped as the Russian does)
- Elena Nikolayevna Stakhova (Elena; "Lenochka" for Леночка, "Hélène" where the French speech has it; Zoya's German speech "Helene" as written). Her father Nikolai Artemyevich Stakhov (Nikolai Artemyevich); her mother Anna Vasilyevna (Anna Vasilyevna; Madame Stakhova only where the Russian says so); née Shubina.
- Pavel Yakovlevich Shubin (Shubin; "Pavel Yakovlevich"; his friends say "Pavel Yakovlich" only where the Russian clips it); the young sculptor.
- Andrei Petrovich Bersenev (Bersenev; "Andrei Petrovich"; Shubin says "Andrei Petrovich" and "Bersenev").
- Dmitri Nikanorovich Insarov (Insarov; "Dmitri Nikanorovich"; "Dmitri" in Elena's mouth and diary). His father Nikanor Vasilyevich.
- Zoya Nikitishna (Zoya; "Zoe" in German/French speech as written; "Mademoiselle Müller" where the Russian has it), Anna Vasilyevna's German companion.
- Uvar Ivanovich (Uvar Ivanovich; the huge, sleepy, distant relation).
- Egor Andreevich Kurnatovsky (Kurnatovsky; "Egor Andreevich"; the official from Petersburg).
- Augustina Khristianovna (Nikolai Artemyevich's German housekeeper-mistress; "Augustina Christianovna" is NOT used: write Augustina Khristianovna).
- Rendich (the Dalmatian, Insarov's countryman, ch. XXXIII-XXXV); Lushchikhin; Karolina Karlovna Fogelmeier (as in the Russian: Karolina; Fogelmeier); Katya (Elena's friend); Anushka (the maid; Annushka is NOT used); Stakhov's relatives Senator Volgin and the Princes Chikurasov (Prince Ardalion Chikurasov); Egor; Timofei.
- Places: Kuntsevo (Kunzevo is NOT used), Tsaritsyno, the Moskva (the Moskva river), Povarskaya Street, the Arbat, Bulgaria, Zara, Venice (Lido, Riva dei Schiavoni, the Grand Canal, the Bridge of Sighs), Heidelberg, Rome, Trieste.
- "Бустрапа" = Bustrapa (Napoleon III's nickname): keep "Bustrapa", the chapter's own gloss line explains it.
Servants: footman; coachman; maid; the cook; "the porter" for дворник; the "page boy" for мальчик/казачок.
Forms of address: "my dear", "my dear fellow", "my good sir" (батюшка), "madam" (сударыня), "sir" (сударь), "young lady" (барышня), "little father" is NOT used: Elena says "Papa"/"Mamma" (папенька → "Papa"; маменька → "Mamma").
"Вы"/"ты": English has one you; show the intimacy through wording only where it matters.

## Terms
verst (keep "verst"), kopeck, rouble ("rouble"), arshin, sazhen, desyatina; "souls" for serfs counted by heads; barin = "master"/"the squire"; "tarantass", "droshky", "calash", "britzka", "sledge"; samovar; kvass; blini.
"гвардии поручик в отставке" = "a retired lieutenant of the Guards"; "титулярный/коллежский советник" = keep as "titular councillor" / "collegiate councillor"; "статский советник" = "state councillor"; "обер-секретарь" = "senior secretary"; "университет" = "the University" (Moscow University; "кандидат" = "graduate"; "магистр" = keep "master's degree"); "лото" = "lotto"; "преферанс" = "preference" (the card game); "винт" = "vint"; "дача" = "dacha" (summer cottage); "флигель" = "the wing"; "балчуг" = give the sense (the hood of a sledge).
Historical and literary names in the usual English form: Hegel, Schelling, Goethe, Schiller, Byron, Shakespeare, Pushkin, Gogol, Homer, Raumer (Friedrich von Raumer, the Hohenstaufen history), Grote (George Grote, History of Greece), Weber, Mozart, Verdi (La Traviata, Violetta), Kant, Napoleon, Palmerston, Victor Hugo, Garibaldi, Mazzini, Dandolo, Kossuth, Skanderbeg, Joan of Arc, Bonaparte, Petrarch, Ossian, Sir Walter Scott. Mountains/rivers: the Danube, the Balkans, the Dniester, the Ottoman Turks ("Turks"), Serbia, Herzegovina, Dalmatia, Austria. Use the plain forms the Russian suggests (Turks, Bulgarian, Serb).
Dates: the Crimean War (1853-6) is the background of the plot; keep every date and year as the Russian gives it.

## Foreign words
French, German, Italian, Latin and English phrases are left exactly as written in the Russian (with their accents), inside the English line. The English reader gets the meaning from the book's glossary: for every foreign phrase you leave, add one line to your gloss file (see below). Do not translate it in the text. (Pure Russian renderings of foreign words, e.g. «Вы меня понимаете» in Cyrillic transcription, are translated in the ordinary way.) Bulgarian/Serbian words: leave as written and gloss them.
"Mlle", "Mr", "Mrs" abbreviations fine. Songs and verses quoted: translate the sense into plain English verse-lines joined as the Russian has them (one paragraph = one line of the file); where the Russian gives the text in a foreign language, leave and gloss it.
Note: don't normalise the author's jokes (Shubin's, Uvar Ivanovich's, Nikolai Artemyevich's); render them so they still work in English.

## Output format (a tr/ file, one per block)
`== I` on a line by itself opens a chapter (use I..XXXV as in the Russian source). Then ONE LINE per Russian paragraph, in order, exactly as many lines as the Russian has paragraphs. No blank lines, no comments.
Speakers: text before the first mark is the narrator's. `|X|` switches the speaker from there on. Codes:
N narrator; E Elena; I Insarov; S Shubin; B Bersenev; F Nikolai Artemyevich Stakhov; A Anna Vasilyevna; Z Zoya; K Kurnatovsky; U Uvar Ivanovich; R Rendich; C Katya; G Augustina Khristianovna; D the doctor (unnamed);
M any other unnamed man who speaks (servant, coachman, porter, workman, peasant, officer, gondolier, waiter); W any other unnamed woman who speaks (maid, landlady, peasant woman).
If a named person not in this list speaks (Anushka, Lushchikhin, Fogelmeier, Karolina, Egor, Timofei, Rendich's friends...), use an unused letter from H J L O P Q T V X Y and write one line `code | NAME IN CAPITALS | one-line voice description` into tr/speakers_<block>.txt (the pipeline will add them). Use only names that appear in the text; never invent a name.
Tag every quoted line to ITS OWN speaker: `|A| “Shubin, will you join us?” |N| said Anna Vasilyevna... |S| “Gladly.”` Narrator words between quotations are |N|.
A long speech or story that fills whole paragraphs is tagged to the speaker on every paragraph: `|I| “…”`. Elena's diary entries (ch. XVI) and her letters are read in Elena's voice (|E|) on every paragraph, including the dating line; Insarov's letters in |I|. Thoughts in direct form (“she thought: …”) with quote marks belong to the thinker. Where a speaker quotes someone inside a quotation, the whole stays the outer speaker's.
A paragraph with no mark = narrator only. Do not use a mark for a paragraph that is entirely narration. When one paragraph holds speech by several people, every change gets its own mark, in the same order as in the Russian. Never put a speaker mark in the middle of a sentence unless the Russian sentence itself changes voice there. Quotation marks stay inside the speaker's piece. Untagged quotes inside narrator paragraphs are the commonest fault: check every “ ” in your line has the right |X| in front of it.
Where the Russian dash dialogue has the author's words inside one speech (— сказал он, — ...), the English line continues the same speaker after the narrator's words: `|S| “…,” |N| said Shubin, |S| “…”`.

## Gloss file
`tr/gloss_<block>.txt`: one line per foreign phrase or term the English reader needs: `phrase | meaning` (for a foreign phrase: the phrase exactly as in the text, then the English; a distinct phrase once). For historical figures/terms/Russian realia: `term | one-sentence explanation`. Real words only.

## Chapter titles
`tr/titles_<block>.txt`: one line per chapter of your block: `I | English title (2-5 words) | Русское название (2-5 слов)`: evocative names of what happens in the chapter (for the book's table of contents), no spoilers beyond the chapter.
