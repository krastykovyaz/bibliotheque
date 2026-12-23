# Spring Torrents (Turgenev, 1872): style sheet for the English translation (names, terms, format)

Spelling and register: British spelling (colour, grey, honour). Literary mid-Victorian prose, plain and exact, not archaic and not modern slang. Turgenev's sentences are
long and supple; keep their rhythm, break one only when English cannot carry it. Keep every paragraph as ONE line, in the order of the Russian, nothing dropped, nothing added
(no explanations inside the text, no stage directions, no inserted "he said"). Keep Turgenev's repetitions, ellipses (…), exclamations and dashes of speech.
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’. "Said Sanin" etc. stays with the narrator.
Not copied from any existing translation (Garnett, Hogarth, Constance, Ivy Litvinov, Rayfield etc.): translate fresh from the Russian, do not consult or quote one.
Wit matters: Pantaleone's pomposity, Polozov's drawl, Maria Nikolaevna's quick coarse speech, Klüber's priggishness must each sound like themselves.

## Names (always like this)
- Dmitri Pavlovich Sanin (the narrator says "Sanin"; Gemma and her family say "Mr Dmitri", "Herr Dimitri" in German, "Signor Dimitri"; Emilio says "Dmitri Pavlovich" never; keep as the Russian gives it).
- Gemma Roselli (Gemma; Frau Lenore's daughter), Frau Lenore Roselli (Frau Lenore; the Russian says "Леноре" / "фрау Леноре"), Giovanni Battista Roselli (the dead father, "Giovan Battista"; "Giovanni Roselli" on the shop sign).
- Emilio Roselli: the narrator and Sanin say "Emil" (Эмиль) as the Russian does; the Italians and the Russian text where it says Эмилио: "Emilio". Do not unify.
- Pantaleone Cippatola (Pantaleone; "Signor Cippatola", "Monsieur Zippatola" and "Tshibadola" where the Russian jokes with the name; keep each as the Russian spells it in English letters: Cippatola, Zippatola, Tshibadola). The old singer: "the old singer", never "old man" alone in narration unless the Russian says старик.
- Tartaglia (the poodle; "Tartaglia").
- Luisa (the servant girl; "Louise" never).
- Karl Klüber (the Russian says Клюбер: "Klüber"; Gemma's fiancé, a "commis" = shop manager; "Klüberio" the way Pantaleone twists it: "Klüberio").
- Baron von Dönhof (Russian Донгоф; "Herr von Dönhof", "Dönhof"; the officer who insults Gemma) and Herr von Richter (Рихтер; "von Richter", his second). When the German in brackets spells it, leave the German as written.
- Maria Nikolaevna Polozova (Maria Nikolaevna; "Madame Polozov" only where the Russian says г-жа Полозова; she calls herself "Marya" never). Her husband Ippolit Sidorovich Polozov ("Polozov"; she addresses him "Ippolit Sidorych" in her clipped way, keep "Ippolit Sidorych" in her speech and "Ippolit Sidorovich" in narration of his full name).
- Mr Jeremiah Slocum (Иеремия Слоком) of New York; Marianna Slocum (Gemma's daughter), Mrs Gemma Slocum.
- Maltz (Мальц), the Frankfurt writer; Garcia (the tenor Garcia, "il gran Garsia"), Rossini, Weber, Hoffmann, Goethe, Dannecker's Ariadne, Pushkin, Glinka, Napoleon, Bernadotte, Raphael etc. in the usual English form; "Der Freischütz" for Фрейшюц.
- Places: Frankfurt (am Main), Wiesbaden, Soden, Hanau, the Taunus, Paris, Berlin, Padua, Varese, Parma, Florence (Palazzo Pitti), Vicenza, Sicily (Garibaldi's Thousand), New York (Broadway), the Kremlin, Tula province, St Petersburg ("Petersburg").
- Hotels/shops: the White Swan (Frankfurt hotel, «Белый лебедь»: "the White Swan"), "Giovanni Roselli's Italian confectioner's" (кондитерская: "confectioner's").
- Russian forms of address: "Dmitri Pavlovich", "Maria Nikolaevna"; Polozov "my angel"; Maria Nikolaevna's "dear fellow" as the Russian says (голубчик: "my dear", "dear fellow").
Forms of address in Italian, French, German stay as the Russian gives them: signora, signor, signorina, mamma, Herr, Frau, Fräulein, Monsieur, Madame, Mademoiselle.

## Terms
verst, kopeck, rouble; "bei-wagen" (бейваген: "bei-wagen", the extra coach); "diligence" for дилижанс; "kellner" (кельнер): "the waiter" (the Russian uses kellner as a foreign word; render "the waiter", and "Kellner" only in German speech); "Brotchen" etc. as written; "tresette" (a card game; keep); "commis", "Durchlaucht" as written; "Herr Hofrath" as written; "Sekundant" = "second" (in a duel: "his second"); "barrier", "duel", "pistols", "Bürgerlich" etc: use the ordinary English; "Kurhaus", "Kursaal" as written; "marechal"; "German professor". "Ariadne", "Judith" etc. normal.
Officers' ranks: "Ober-Lieutenant" / "second lieutenant" for подпоручик; "Major a. D." as written (retired). "Hofrat" etc. as written.
Fashions: "robe de chambre", "pâté", "glacé" — leave French as written and gloss.
Dates: Sanin's visit 1840; the Russian says "тридцать лет" later: the prologue is 1870-71 (he is 52).

## Foreign words
Italian, German and French phrases are left EXACTLY as written in the Russian (in the Latin letters the Russian text gives them, with their accents), inside the English line. Where the Russian transliterates a foreign word into Cyrillic, give it in Latin letters in its proper spelling and leave it (e.g. "Benone!"). Do not translate these in the text: for every foreign phrase you leave, add one line to your gloss file (see below). Sanin's, Gemma's and Frau Lenore's conversation is partly in German and Italian but the Russian gives it in Russian: render it in plain English; only the phrases the Russian itself prints in Latin letters stay foreign. Pantaleone's Italian/Russian/German/French jumble: keep the comic mixture where the Russian has the foreign words.
Poems and songs in the text (the epigraph "Веселые годы...", Pantaleone's operatic lines, the song of the officer, Maria Nikolaevna's snatches, Uhland's romance): translate as lines of verse inside the paragraph, lines separated by " / " only where the Russian has verse lines; do not rhyme at the cost of sense, but keep a light rhythm.

## Output format (a tr/ file, one per block)
`== 0` on a line by itself opens the unnumbered opening (the epigraph and the old Sanin at night); `== I` ... `== XLIV` open the chapters. Then ONE LINE per Russian paragraph, in order, exactly as many lines as the Russian has paragraphs (count them with check_tr.py).
Speakers: text before the first mark is the narrator's. `|X|` switches the speaker from there on. Codes:
N narrator; S Sanin; G Gemma; L Frau Lenore; P Pantaleone; E Emilio (Emil); K Klüber; D Dönhof; R Richter; I Ippolit Sidorovich Polozov; M Maria Nikolaevna; U Luisa;
W any unnamed man who speaks (waiter, coachman, officer's servant, hotel porter, doctor, etc.); Y any unnamed woman who speaks.
Tag every quoted line to ITS OWN speaker: `|G| “Is he dead?” |N| cried the girl... |L| “Gemma!”` Narrator words between quotations (said Sanin, he thought, etc.) are |N|.
A long speech or story that fills whole paragraphs is tagged to the teller on every paragraph: `|P| “…”`. Letters are read in the writer's voice (Sanin's note to Gemma |S|, Gemma's letter from New York |G|).
Thoughts in direct form ("he thought: ...") with quote marks belong to the thinker (|S|). Where a speaker quotes someone inside a quotation, the whole stays the outer speaker's.
A paragraph that is entirely narration has no mark. When one paragraph holds speech by several people, every change gets its own mark, in the same order as in the Russian.
Never put a speaker mark in the middle of a sentence unless the Russian sentence itself changes voice there. Quotation marks stay inside the speaker's piece.
Sanin's remembered thoughts in the opening (chapter 0) are narrator; his words aloud |S|.
Unattributed sung lines (Maria Nikolaevna sings, Pantaleone recites) belong to the singer.
One more rule that has been found missing in earlier books: NEVER leave a quoted line inside a narrator paragraph untagged. If the Russian paragraph is «— …, — сказал Санин. — …», it is |S| “…” |N| said Sanin. |S| “…”.

## Gloss file
`tr/gloss_<block>.txt`: one line per foreign phrase or term the English reader needs: `phrase | meaning` (for a French/Italian/German phrase: the phrase exactly as in your text, then the English). Real words only; one line per distinct phrase. For historical or literary names/terms: `term | one-sentence explanation`.
