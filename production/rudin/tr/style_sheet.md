# Rudin: style sheet for the English translation (names, terms, format)

Spelling and register: British spelling (colour, grey, honour). Literary mid-Victorian prose, plain and exact, not archaic and not modern slang. Turgenev's sentences are
long and supple; keep their rhythm, break one only when English cannot carry it. Keep every paragraph as ONE line, in the order of the Russian, nothing dropped, nothing added
(no explanations inside the text, no stage directions, no inserted "he said"). Keep Turgenev's repetitions, ellipses (…), exclamations and dashes of speech.
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’. Narrator's "said Rudin" stays with the narrator.
Not copied from any existing translation: translate fresh from the Russian, and do not consult or quote one.

## Names (always like this; the Russian uses clipped patronymics, keep them clipped)
- Dmitri Nikolaevich Rudin (clipped "Dmitri Nikolaich"); just "Rudin".
- Darya Mikhailovna Lasunskaya (Darya Mikhailovna; "Madame Lasunskaya" only where the Russian says so).
- Natalya Alexeyevna Lasunskaya (Natalya; Natasha in the mouth of her mother's circle when the Russian has Наташа).
- Mikhailo Mikhailych Lezhnev ("Mikhailo Mikhailych", in the epilogue narration also "Mikhaila Mikhailych" where the Russian has the genitive/dative Михайла, give "Mikhailo Mikhailych" always).
- Sergei Pavlych Volyntsev (Sergei Pavlych; Volyntsev).
- Alexandra Pavlovna Lipina (Alexandra Pavlovna; Darya Mikhailovna calls her "Alexandrine", keep that); in chapter XII and the epilogue she is Lezhnev's wife.
- Konstantin Diomidych Pandalevsky (Pandalevsky; Darya Mikhailovna says "Constantin" in French speech: keep it as written).
- Afrikan Semyonych Pigasov (Pigasov; "Afrikan Semyonych").
- Basistov (the student tutor; "Mr Basistov" where the Russian says г-н Басистов; "Mister" forms: Mr, Mrs, Mlle).
- Mlle Boncourt (m-lle Boncourt; the old French governess).
- Baron Muffel (Muffel).
- Pokorsky (Покорский), Subbotin, Scheller, Shchitov, Kurbeev: Rudin's circle in Moscow; Matryona; Avdyukhin pond (Avdyukhin's Pond); Semyonovka.
- Roksolan Mediarovich Ksandryka (Pigasov's Little-Russian joke name); Chepuzov; Filipp Stepanych; Elena Antonovna (as in the Russian).
Servants: the "kazachok" is "the little Cossack page" first time, then "the page"; footman = "the footman"; Lezhnev's valet "his man".
Forms of address: "Dmitri Nikolaich", "Darya Mikhailovna", "my dear", "my dear fellow", "my good sir" (батюшка), "madam" (сударыня), "sir" (сударь); Pigasov's habit of adding -с (да-с, так-с): "yes, sir", "just so, sir" (a sneering servility), used consistently.
"Вы"/"ты": English has one you; show the intimacy through wording only where it matters.

## Terms
verst (keep "verst"), kopeck, rouble ("rouble"), arshin, desyatina (keep desyatina); "souls" for serfs counted by heads ("a hundred souls"): keep "souls"; barin = "master" or "the squire"; tarantas, droshky, kalyaska/caleche: keep "tarantass", "droshky", "calash"; samovar; kvass; "Polonais" and other French/German words in the text stay as written.
"штаб-ротмистр" = "retired cavalry captain" (in English: "a retired staff-captain of cavalry"); "отставной" = "retired"; "коломянка" = "nankeen"; "департамент" = "the department"; "уездный/губернский город" = "a district town / the provincial capital"; "предводитель" = "marshal of the nobility"; "помещик" = "landowner"; "кучер" = "coachman"; "становой" = "the district police officer"; "гимназия" = "grammar school (gymnasium)"; "кружок" (Moscow student circle) = "circle".
Historical and literary names in the usual English form: Hegel, Goethe, Schiller, Kant, Napoleon, Pushkin, Don Quixote, Tartuffe, Mephistopheles, Faust, Hoffmann, Novalis, Bettina, Dumas, Joan of Arc, Diogenes, Demosthenes, Copernicus, Tocqueville, Talberg (Thalberg), Schubert (Erlkönig), La Rochefoucauld, Canning, Madame Récamier, Aibulat (the Circassian poet; keep "Aibulat").
Dates, the 1848 Paris episode: "the June days of 1848", "the National Workshops".

## Foreign words
French and German phrases are left exactly as written in the Russian (with their accents), inside the English line. The English reader gets the meaning from the book's glossary: for every French/German/Latin phrase you leave, add one line to your gloss file (see below). Do not translate it in the text.
"Mlle", "Mr", "Mrs" abbreviations fine. Little-Russian (Ukrainian) jokes of Pigasov: translate the sense and keep a flavour (do NOT leave in Ukrainian except the phrase quoted as a specimen, which stays as written and is glossed).
Note: don't normalise the author's jokes about bad language; render the joke so it still works in English and keep the Russian sound in brackets only if the Russian text itself has it.

## Output format (a tr/ file, one per block)
`== I` on a line by itself opens a chapter (use I..XII; the Epilogue is `== XIII`). Then ONE LINE per Russian paragraph, in order, exactly as many lines as the Russian has paragraphs.
Speakers: text before the first mark is the narrator's. `|X|` switches the speaker from there on. Codes:
N narrator; R Rudin; D Darya Mikhailovna; T Natalya Alexeyevna; L Lezhnev; P Pandalevsky; G Pigasov; B Basistov; V Volyntsev; A Alexandra Pavlovna; M Mlle Boncourt; U Baron Muffel;
S any unnamed man who speaks (servant, footman, coachman, insurgent, peasant); F any unnamed woman who speaks (nurse, peasant woman).
Tag every quoted line to ITS OWN speaker: `|D| “Constantin, will Alexandrine be here?” |N| said Darya Mikhailovna... |P| “She will.”` Narrator words between quotations are |N|.
A long speech or story that fills whole paragraphs (Lezhnev's account of Rudin's youth, letters, Rudin's lectures) is tagged to the teller on every paragraph: `|L| “…”`.
Rudin's letters are read in Rudin's voice (|R|), Natalya's in |T|. Thoughts in direct form (“he thought: …”) with the quote marks belong to the thinker.
Where a speaker quotes someone in a quotation, the whole stays the outer speaker's.
A paragraph with no mark = narrator only. Do not use a mark for a paragraph that is entirely narration. When one paragraph holds speech by several people, every change gets its own mark, in the same order as in the Russian.
Never put a speaker mark in the middle of a sentence unless the Russian sentence itself changes voice there.
Quotation marks stay inside the speaker's piece.

## Gloss file
`tr/gloss_<block>.txt`: one line per foreign phrase or term the English reader needs: `phrase | meaning` (for a French phrase: the phrase exactly as in the text, then the English). Real words only; one line per distinct phrase. For historical figures/terms: `term | one-sentence explanation`.
