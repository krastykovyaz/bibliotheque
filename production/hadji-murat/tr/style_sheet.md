# Hadji Murat (Tolstoy, written 1896-1904): style sheet for the English translation (names, terms, format)

Spelling and register: British spelling (colour, grey, honour). Tolstoy's late prose is plain, exact, concrete, a little rough, with long chains of clauses and participles, repetition used on
purpose, no ornament. Keep his rhythm and his repetitions ("and ... and ...", "he saw ... he saw ..."); break a sentence only when English cannot carry it. Do not smooth, do not prettify,
do not modernise, do not use archaic English ("thee", "hath"); the register is clean literary English of the early twentieth century. Soldiers speak plainly, officers crisply, the court stiffly,
mountaineers directly and with dignity (Hadji Murat speaks through an interpreter, in short simple sentences).
Not copied from any existing translation: translate fresh from the Russian, and do not consult or quote one (Maude, Garnett, Pevear and others are out).
Keep every paragraph as ONE line, in the order of the Russian, the same number of lines as the Russian paragraphs (see `show.py`), nothing dropped, nothing added (no explanations inside the
text, no stage directions, no inserted "he said"). Keep ellipses (…), exclamations and dashes of speech content, but dialogue is set in curly double quotes “…”, a quotation inside it in single ‘…’;
the Russian dash of speech is dropped and the author's words between speeches are written after the closing quote, e.g. “Well?” said Butler. French (and the one English) phrase in the Russian
stay as written, with their accents, and are explained in the gloss file (not in the text). Numbers and dates as in the Russian (words where the Russian has words).

## Format of tr/NN_<chapters>.txt
`== 0` (or `== I`, `== XIV` ...) opens a chapter; then one line per Russian paragraph. The keys are exactly those of source_clean.json: `0` is the unnumbered introduction (the thistle),
then I ... XXV. Speakers: text before the first mark is the narrator's. `|X|` switches the speaker from there on. Codes are in `tr/speakers.txt` (global: N narrator, H Hadji Murat, Z Shamil,
S Sado, E Eldar, A Bata, F Khanefi, G Gamzalo, Y Khan-Magoma, V Vorontsov, M Marya Vasilyevna, L Loris-Melikov, R Argutinsky, B Butler, P Poltoratsky, K Kamenev (in blocks 06-07 build_inputs.py maps K to Ivan Matveevich), U Marya Dmitrievna,
D Avdeev, O Panov, C Chernyshev, T Nicholas I, 1 a soldier, 2 an officer, 3 a man, 4 a woman). Every other named person who speaks gets a code of your own (any other letter or digit) defined
in `tr/speakers_<NN>.txt` (NN = your block number): `code | NAME` with the NAME in capitals, exactly the name the text uses (SERGEANT-MAJOR is not allowed: only names or plain words found in the
text, e.g. NAZAROV, BONDARENKO, A SERGEANT is allowed when the text gives no name). Use only what the Russian says; never invent a name.
Tag EVERY quoted line to ITS OWN speaker: `|P| “Is that you, Butler?” |N| asked Poltoratsky. |B| “It is.”` Narrator words between quotations are |N|. Untagged quotations inside narrator
paragraphs are the most common fault: if a paragraph has anyone's words in it (spoken words, a quoted remark, a quoted order, a read letter, a quoted line from a report, a thought in direct form
with a speech dash or quote marks), the words carry their speaker's mark. Reported speech without a quote ("he said that he would come") stays the narrator's.
A long speech or story that fills whole paragraphs (Hadji Murat's account of his life, letters, reports, the tsar's resolutions) is tagged to the speaker on every paragraph: `|H| “…”`.
A letter or report that is read out belongs to the one who wrote it (Vorontsov's letter: |V|; Chernyshev's: |C|). Thoughts in direct form belong to the thinker.
Where a speaker quotes someone inside his speech, the whole stays the outer speaker's. A paragraph with no mark = narrator only: do not put a mark on a paragraph that is entirely narration.
When one paragraph holds speech by several people, every change gets its own mark, in the same order as in the Russian. Never put a mark in the middle of a sentence unless the Russian
sentence itself changes voice there. Quotation marks stay inside the speaker's piece. Check with `check_tr.py tr/NN_....txt` (it also lists length outliers and untagged dialogue).

## Names (always like this)
Transliterate simply: е = e (ё = yo), ы = y, ий = y at the end of a surname (-sky), ь dropped except in -ye-/-ya- (Vasilyevna, Ilya); no diacritics; keep the Russian hyphens.
- Hadji Murat (Хаджи-Мурат), also "Hadji Murat" in every case; Shamil; Imam Shamil only when the text says so; Sado (Садо), his wife Patimat only where she appears; Eldar (Элдар); Khan-Magoma (Хан-Магома);
  Bata (Бата); Khanefi (Ханефи); Gamzalo (Гамзало); Gamzat and Gamzat-bek; Akhmet Khan of Mekhtuli (Ахмет-хан Мехтулинский); Abu-Nutsal-Khan; Umma Khan; Bulach-Khan; Pakhu-Bike; Hadji Aga of Mekhtuli;
  Hadji Murat's wife Sofiat, mother Patimat, sons Yusuf, Hadji Murat's brother Osman; Shamil's sons and naibs as the text names them (Dzhemal-Eddin, Kazi-Magoma ...).
- Russians: Prince Mikhail Semyonovich Vorontsov (the Viceroy, the commander-in-chief; "the Prince"); Princess Marya Vasilyevna Vorontsova ("Marya Vasilyevna"); Loris-Melikov (Loris-Melikov);
  Prince Argutinsky-Dolgorukov; Poltoratsky (Poltoratsky); Butler (Butler); Ivan Matveevich (the major commanding the fort; not Kamenev); Kamenev (the officer Pyotr Nikolaevich, chapter XXIV); Marya Dmitrievna; Petrukha Avdeev ("Avdeev", "Petrukha", "Avdeev's mother" ...);
  Panov, Serogin (Seryogin: use Seregin as in the Russian), Nikitin, Ignatov, Bondarenko, Nazarov, Ferapontov, Tikhonov, Kirillov, Karganov, Petrokovsky as in the text.
- Court: Nicholas Pavlovich, the Emperor Nicholas I, "the Emperor"; Chernyshev (War Minister Prince Chernyshev); Prince Dolgorukov; Count Kleinmichel; Baron Lieven; Meller-Zakomelsky;
  Kozlovsky; Count Nesselrode; Benckendorff; Manana Orbeliani; as the text names them. Historical persons in standard English forms.
- Places: Tiflis, Vozdvizhenskaya, Grozny, Temir-Khan-Shura, Khunzakh, Tselmes, Mekhtuli, Makhket, Dargo, Nukha, Kurinsk, Shura, Chechnya, Daghestan, Avaria, the Terek, the Argun, Kumyk plain,
  Belaya (Beloye?) as in the text, Tarki, Belokany, Zakataly, Dzhar, Dzhengutai. Regiments and ranks in plain English (the Kurinsk regiment; staff-captain, sergeant-major, ensign, colonel,
  general, adjutant, orderly, aide-de-camp, sentry).
- Words kept (Russian/Caucasian words Tolstoy uses as local terms): aul (village), saklya (house; plural saklyas), murid (follower of Shamil), murshid, naib (Shamil's governor), imam,
  ghazavat (holy war), kunak (friend bound by hospitality), kunatskaya (guest-room), papakha (tall fur cap), burka (felt cloak), cherkeska (long coat with cartridge cases), beshmet,
  dagger (кинжал: "dagger"), shashka: "sabre", nuker (retainer), jigit (horseman; use "horseman" if the context is clear), churek, chikhir (new wine), kizyak (dung fuel; "dung smoke"),
  Cossack, stanitsa (Cossack village), batman, feldwebel -> "sergeant-major", ugly words glossed. Prefer plain English whenever Tolstoy's word is plain (spy, rifle, horseman, village, saddle-cloth).
  Titles: khan, bek, bey as the text; "Tsar" for the Emperor in the mountaineers' speech, "the Emperor" in Russian speech; "the White Tsar" as the text.
- Chapter words: "the Viceroy", "the Prince" (Vorontsov); "Hadji Murat" (never "Hadji Murad"); "the Imam" (Shamil, by the mountaineers).

## Gloss file
`tr/gloss_<NN>.txt`: one line per term, foreign phrase or historical reference the English reader needs: `phrase | meaning` (for a French phrase: the phrase exactly as in the text, then the English;
for a Caucasian or military term: the word as it stands in your translation, then a short plain gloss; for a person or event: name, then one sentence). Real words only; one line per distinct
phrase; 15-50 lines per block. Do NOT put glosses in the text itself. Also list there every unusual name spelling you chose (`Name | who`) so the blocks can be made consistent.
