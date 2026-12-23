# Notes from the House of the Dead («Записки из Мёртвого дома», Dostoevsky, 1860-62): style sheet for the English translation (names, terms, forms of address, format)

ONE style for all seventeen translators. Read it all before you start. If something is not covered, choose the plainest form, use it consistently, and write it in `tr/names_NN.txt`
(`Russian | English | note`) so that the editor can reconcile.

## Voice and register
British spelling (colour, grey, honour). The book is a first-person memoir of a nobleman, Alexander Petrovich Goryanchikov, who served ten years of penal servitude in a Siberian fortress prison
for the murder of his wife (so the fictional editor of the Introduction says); the "editor" of the Introduction (chapter I.0) is a different, dry, provincial voice. Dostoevsky's narrator is
educated, restrained, analytical, with a long-breathed, sometimes tangled sentence full of qualifications ("как будто", "по-видимому", "впрочем"), an irony that hides pain, and a sudden warmth.
The convicts speak plain, quick, coarse, funny, inventive Russian, with prison slang, proverbs, oaths and Ukrainian, Tatar or Polish colouring in some mouths. Render the SOUND of each: literary,
exact, unfussy, not archaic-stiff and not modern American slang. The convicts must not sound like Londoners or Cockneys: keep them Russian, vivid, a little rough, never prissy. Mild period oaths
are rendered with mild English oaths ("damn", "devil", "the scoundrel", "bastard" only where the Russian is as strong); keep obscenity as strong as the Russian, but do not add any.
Keep long sentences long if English can carry them; break one only when it cannot. Every paragraph ONE line, in the order of the Russian, nothing dropped, nothing added (no explanations in the text,
no stage directions, no inserted "he said"). Keep repetitions, ellipses (…), exclamations, "?!" and dashes of speech. Keep proverbs and sayings alive: find an English proverb of the same sense and
colour when one exists, otherwise translate literally and add a gloss line.
Dialogue in curly double quotes “…”, a quotation inside it in single ‘…’ (and a third level back to “…”). The Russian dialogue dash (—) is replaced by quote marks; the author's "said X" stays the
narrator's. Italic emphasis of the Russian is lost (the source has none): emphasise through word order where needed.
Not copied from any existing translation (Garnett, McDuff, Coulson, Katz, Frank, Mahon...): translate fresh from the Russian, and do not consult, recall or quote one.
Source: `source_clean.json` (read the Russian with `../pipeline/.venv/bin/python show_block.py N`, run in the book folder; never edit the source).
Violence (floggings, killings, brawls), hospital and death scenes, the dirt and the cruelty of prison life are translated EXACTLY and plainly, as grave and as restrained as Dostoevsky wrote them:
neither softened nor sensationalised.

## Structure and keys
Keys: `I.0` = the Introduction (the editor's introduction), `I.1` ... `I.11` = Part One, chapters I-XI; `II.1` ... `II.10` = Part Two, chapters I-X. The numbers are chapter numbers within the Part.
Chapter I.0 and the first words of I.1 are two different voices; the Part One / Part Two headings are not paragraphs. The author's own footnotes («Прим. автора») were taken out of the paragraphs by the
editor; the only one that remains is the first paragraph of II.3 (the author's note on punishments): translate it as a paragraph.

## Names (always like this)
Place names: the fortress town (never named; the narrator calls it "our town" / "the town"; "К." = K., "Омск" is not in the text; keep "K." where the Russian has the initial; Irtysh as in the Russian),
Siberia, Russia, Petersburg, Moscow, Poland, Dagestan, Circassian, the Caucasus, Ukraine/Little Russia (малороссиянин = Little Russian), the Don, Kazan, Tatar, Lezgin, Chechen.
The narrator: Alexander Petrovich Goryanchikov (Александр Петрович Горянчиков): "Alexander Petrovich"; in the convicts' mouths "Alexander Petrovich" or "your honour"/"master"/"sir". The convicts call
him and the other nobles "gentlemen" ("дворяне") and the nobles call themselves "we". Dostoevsky never says "I, Dostoevsky".
The prison and its people: the prison = "the prison" (острог; "the stockade" only for the palisade ("частокол" = "the palisade")); каторга = "penal servitude" / "hard labour" (каторжный = "convict");
арестант = "convict" or "prisoner" (arrestant): use "convict" for каторжный and "prisoner" for арестант where the Russian differentiates; otherwise "convict". казарма = "barrack" / "barrack-room" (the
convicts live in "the barracks" (pl.) / "our barrack"); нары = "plank-beds" (the sleeping platforms); кухня = "the kitchen"; "майдан" = "the maidan" (the illegal gambling den inside the prison; gloss once);
"целовальник" (the convict who sells vodka) = "the vodka-seller" (целовальник = "publican" only in the older sense); "шпион"/"стукач" = "informer"; "ссыльные" = "exiles"; "поселенец" = "settler"; "поселенье" = "settlement";
"острожные порядки" = "the ways of the prison". Titles of the guards: "унтер-офицер" = "the sergeant" in plain narration; "караульный" = "sentry"/"the guard"; "конвойный" = "escort"; "инвалид" = "invalid" (the
old soldiers unfit for service, who guard the prison; gloss once); "плац-майор" = "the Major" (the prison commandant in the text is called "the Major" (майор); Dostoevsky's own mention of "плац-майор" = "the
town-major"); "комендант" = "the Commandant"; "караульный офицер" = "the officer of the guard"; "унтер-офицер" = "sergeant"; "ундер" = "the under-officer" (Russian slang for "унтер");
"аудитор" = "the auditor" (military judge); "фельдшер" = "the feldsher" (medical assistant: gloss once; "the medical orderly" in the plain text); "ординатор" = "the house-doctor" ("ordinator"); "лекарь" = "doctor".
Convicts (named in the text; keep these spellings): Akim Akimych (Аким Акимыч; "Akim Akimych"), Petrov (Петров), Sirotkin (Сироткин), Gazin (Газин), Isai Fomich (Исай Фомич; Bumstein = Бумштейн), Aley
(Алей; "Aley"), Orlov (Орлов), Baklushin (Баклушин), Luka Kuzmich (Лука Кузьмич; Lucka = "Lucka" (Лучка, the Ukrainian boy convict) only where the Russian says Лучка, otherwise Luka Kuzmich), Kulikov (Куликов),
Skuratov (Скуратов), Shishkov (Шишков), Sushilov (Сушилов), Ustyantsev (Устьянцев), Osip (Осип), Nurra (Нурра), Dutov (Дутов), Mikhailov (Михайлов), Kobylin (Кобылин), Vasya (Вася), Zherebyatnikov (Жеребятников: the lieutenant),
Smekalov (Смекалов: the lieutenant), Krivtsov (Кривцов: the Major's name if the text gives it), Sharik (Шарик), Gnedko (Гнедко), Kultyapka (Култяпка), Belyi (Белый), Gavrilka (Гаврилка), Antonych (Антоныч), Stepka, Fedka, etc.
Poles and nobles: A-v (А—в, "A—v"), M-tsky (М-цкий, "M—tsky"), B-m (Б—м, "B—m"), Zhukovsky, Mr. T-vsky; keep the initials as in the Russian, with a long dash: "A—v", "M—tsky". "Pan" and "pani"
as in the Russian. The doctor's assistant Nastasya Ivanovna (Настасья Ивановна), the widow who is kind to the convicts; Akulka (Акулька), Filka Morozov (Филька Морозов), Shishkov (Шишков).
The three other named: "Mr. B." etc. as the Russian has them.
Forms of address: "ваше благородие" = "your honour" (to an officer of low rank, or to a gentleman); "ваше высокоблагородие" = "your Honour" (to the Major; capital H); "ваше превосходительство" = "your Excellency";
"барин" = "master"/"gentleman"; "сударь" = "sir"; "батюшка" = "father" (to a priest, an older man) / "my good sir"; "брат"/"братец"/"братцы" = "brother"/"brothers"/"lads" as the speaker's tone requires ("lads"
for convicts together, "friends" otherwise); "голубчик" = "my dear fellow"/"my dear"; "милый" = "my dear"; "дядюшка" = "uncle"; "дядя" = "uncle"; "Ваня" etc. as written; the "-с" particle of servile politeness
(слушаю-с, нет-с) = "sir" where natural, drop it where English would sound silly. "ты"/"вы": English has one you; show intimacy only through wording.
Ranks and officials: "дворянин" = "nobleman"; "ссыльный дворянин" = "exiled nobleman"; "поручик" = "lieutenant"; "прапорщик" = "ensign"; "унтер" = "sergeant"; "фельдфебель" = "sergeant-major"; "урядник" = "corporal"? use "the corporal";
"губернатор" = "the governor"; "Государь" = "the Emperor" (capital E when the Tsar is meant); "батюшка-царь" = "Father Tsar".

## Prison and legal terms (use these)
каторга = penal servitude; "в каторгу" = "to penal servitude"; "в разряде" = "in the category" (the three categories of convicts: "the military category", "the civil category", "the special category" (особое отделение); "разряд" = "category"; gloss once);
"сроком" = "for a term of ..."; "бессрочные" = "convicts for life"/"the indefinite ones"; "вечный каторжный" = "a convict for life"; "клеймо" = "the brand"; "ноздри рваные" = "slit nostrils";
"кандалы" = "fetters"/"leg-irons"; "оковы" = "shackles"; "цепь" = "chain"; "ножные кандалы" = "ankle-chains"; "ревизия" = "inspection"; "пересылка" = "the transit prison"; "этап" = "the convoy"/"the stage".
Punishments: "палки" = "sticks" ("a thousand sticks": the military punishment of sticks); "розги" = "rods"/"birch rods" (corporal punishment by birch); "шпицрутены" = "spitzrutens" (the gauntlet rods; "the gauntlet" for
the whole punishment "прогнать сквозь строй" = "to be driven through the ranks" / "to run the gauntlet": gloss once); "плеть" = "the whip"; "кнут" = "the knout"; "наказание" = "the punishment"; "палач" = "the executioner"; "лупить" = "to flog" etc.;
"лекарь" = "the doctor"; "лазарет" = "infirmary"/"hospital" (острожный госпиталь = "the prison hospital"); "горячка" = "fever"; "чахотка" = "consumption"; "тиф" = "typhus"; "цинга" = "scurvy"; "горячка белая" = "delirium tremens"; "febris catarrhalis" kept in Latin.
Money and food: рубль = rouble; копейка = kopek; гривна = "grivna" (ten kopeks); "пятак" = "five-kopek piece"; "семишник" = "a seven-kopek piece"/"semishnik"; "ассигнация" = "assignat"; "калач" = "kalach"; "щи" = "shchi" (cabbage soup); "каша" = "kasha"; "квас" = "kvass";
"чай" = "tea"; "сбитень" = "sbiten" (spiced honey drink); "вино" = "vodka" when the Russian says "вино" of the strong drink ("вино" in the convict's mouth = "vodka"; "водка" = "vodka"); "хлебное вино" = "grain spirit"; "штоф" = "a stoup"/"a shtof" (about 1.2 litres); "четверть" = "chetvert"; "косушка" = "a kosushka"; "бутылка" = "bottle".
Units: verst, arshin, sazhen, pood, funt (pound), vershok, desyatina: keep and gloss unusual ones; "сажень" = "sazhen" (about two metres).
Church and festival: "Рождество" = Christmas; "святки" = "Christmastide"; "Пасха" = Easter; "Страстная неделя" = Holy Week; "Великий пост" = Lent; "заговенье/разговенье" = "the eve of the fast/breaking the fast" (gloss in context); "обедня" = "the liturgy"/"Mass"
use "the liturgy"; "причащаться" = "to take communion"; "говеть" = "to fast and prepare for communion"; "святой" = "saint"; "образ" = "icon"; "поп" = "priest" (convict's tone: "the priest"); "поминать" = "to remember in prayer"/"commemorate".
Foreign words: Latin, French, German, Polish and Italian phrases are LEFT EXACTLY AS WRITTEN in the Russian (Latin letters), e.g. "à parte", "febris catarrhalis", "sanat. est", "Je haïs ces brigands" (Polish speaker M—tsky: "Je haïs ces brigands" stays in French), "pan"; Church
Slavonic short formulas stay in Cyrillic; longer Slavonic quotations are translated into elevated English. For every foreign phrase left add one line to your gloss file.
Ukrainian (малороссийский) speech and Tatar/Lezgin words are left as written when quoted (transliterated: "nekhay", "shtob", "yak ... "); a Ukrainianism in plain narration is translated.
Historical names in the usual English form (Peter the Great, Pugachev, Napoleon, Gogol...). Biblical names in the usual English Bible form. Saints: Saint Nicholas, Saint George, Saint Peter...
Dates and times as the Russian gives them.

## Output format (a tr/ file per block)
File names: `tr/<block file name>.txt` as in `blocks.json` (e.g. `tr/01_I.0-I.1.txt`), UTF-8. Your block is `blocks.json` entry N; print the Russian with
`../pipeline/.venv/bin/python show_block.py N` (run it in the book folder; for long blocks print it in slices with `... N | sed -n 'a,bp'`, because a long paragraph can be a page).
`== I.1` on a line by itself opens a chapter. Then ONE LINE per Russian paragraph, in order, exactly as many lines as the Russian paragraphs of the chapter. No blank lines, no comments.
Verse and songs (a stanza set as one paragraph in the source): keep it as one line, lines separated by " / ".
Check yourself with `../pipeline/.venv/bin/python check_tr.py tr/<your file>.txt`; it must say OK; read what it lists (LEN, DIALOGUE-UNTAGGED, QUOTES) and fix real faults.

## Speakers (voices)
Text before the first mark is the narrator's. `|X|` switches the speaker from there on. A paragraph with no mark is narrator only (do not mark a paragraph that is entirely narration). Codes (fixed):
`N` the narrator (Goryanchikov; also the editor of I.0); `AK` Akim Akimych; `PE` Petrov; `SI` Sirotkin; `GA` Gazin; `IS` Isai Fomich; `MJ` the Major; `AL` Aley; `OR` Orlov; `BA` Baklushin;
`M` any unnamed man or convict who speaks (a convict, a soldier, a guard, an official, a doctor, a peasant); `W` any unnamed woman who speaks.
A NAMED person who is not in this list and speaks: use the code `<NN><letter>` where NN is your block number as two digits and the letter is a, b, c … (e.g. `04a`, `04b`), and write one line
`04a | NAME IN CAPITALS | one-line voice description (age, manner)` in `tr/speakers_NN.txt` (the pipeline adds it). The NAME must be the canonical name of the person as in this sheet (SKURATOV, KULIKOV, USTYANTSEV, LUKA KUZMICH,
SUSHILOV, SHISHKOV, OSIP, NURRA, DUTOV, KOBYLIN, VASYA, BELYI, GAVRILKA, TSEKHANOVSKY ... as the text gives) so that the same person has the same voice in all blocks; the same person who speaks in two blocks may have two
codes with the same NAME. A main character who speaks in several blocks (Akim Akimych, Petrov, ...) uses the fixed code. Use ONLY names that appear in the text; never invent a name. (If the Russian never gives a speaker a name,
use `M`/`W`.) A convict known only by a nickname or his job (the cook, the old Believer, the Pole, the Tatar, the doctor, the corporal) uses `M` unless he speaks long or often, then give him a code with the NAME as the
text calls him in capitals ("THE OLD BELIEVER", "THE DOCTOR", "THE POLE", "THE CORPORAL", "THE COOK").
Tag every quoted line to ITS OWN speaker: `|PE| “Alexander Petrovich, where are you off to?” |N| he asked. |AK| “To the bath.”` Narrator words between quotations are `|N|`.
A long tale told by a convict (Baklushin's tale, Shishkov's story of Akulka, Lucka's story, Orlov's and Kulikov's tales, the stories in the hospital) fills whole paragraphs: tag EVERY such paragraph to the teller
(and the narrator's framing words in the same paragraph `|N|`), so that his voice reads the whole tale. A letter, petition or song sung by a convict is read in his voice. A thought in direct form with
quote marks belongs to the thinker. Where a speaker quotes someone inside his speech, the whole stays the outer speaker's. When one paragraph holds speech by several people, every change gets its own mark, in the
order of the Russian; never put a mark in the middle of a sentence unless the Russian changes voice there; quotation marks stay inside the speaker's piece. Untagged quotes inside narrator paragraphs are the
commonest fault: check that every “ ” in your line has the right `|X|` before it. Where the Russian dash dialogue has the author's words inside one speech (— сказал он, — …), the English line continues the
same speaker after the narrator's words: `|PE| “…,” |N| said Petrov, |PE| “…”`. The narrator's own spoken words (when he answers a convict) are `|N|`.
The theatre of I.11 (the convicts' Christmas play, with parts: Kedril, Don Juan, the Devils, the Priest, ...): tag each character of the play by NAME (e.g. KEDRIL, PETRUSHKA); name codes as above.

## Gloss file, titles, names
`tr/gloss_NN.txt`: one line per foreign phrase, prison slang, term, proverb, historical figure or joke the English reader needs: `phrase | meaning` (a distinct phrase once;
for a foreign phrase: the phrase exactly as in the text, then the English; for realia: `term | one-sentence explanation`). Real words only; 10-50 lines per block. Also put into it, in the right block,
the author's footnotes the editor took out: Part I ch.2 "чистяк" (bread of pure flour); ch.8 "нож" (knife) and "палач" (the executioner) for "саранча"/"шпилька"-type slang as they appear in the story; II.3 "по паспорту" etc.
(If a word's meaning is already the plain sense of your English, you need no gloss line.)
`tr/names_NN.txt`: new names or terms you had to decide that are not in this sheet: `Russian | English | note`. (No titles file: the editor writes the chapter titles.)
