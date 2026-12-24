# Translation assignment: Leskov, The Sealed Angel (1873) -> English, for an audiobook + reading edition

Your input: tr/src/<JOB>.txt (numbered Russian paragraphs). Your output: tr/<JOB>.txt. Check with
`cd production/the-sealed-angel && python3 check_tr.py <JOB>` until it prints OK (CHECK-QUOTE lines are hints, not errors).
Work only inside that folder (tr/). No git, no web requests (do NOT look up or copy any published English translation; this must be your own work). tr/src/NOTES_from_edition.txt holds the
Russian editor's notes on obscure words (use them to understand; write your own glosses in your own words).

## The book
A frame story told on a New Year's-eve night in a snowbound inn on the Volga steppe. The travellers in the crowded room: the frame narrator (an educated gentleman lying under a bearskin
coat on the top bench; he says "we" for the listeners), the surly innkeeper, and a small red-haired man with a pointed beard who kneels in the corner and tells "a great history": his own.
He is Mark Aleksandrov (Marochka), a mason, an Old Believer (the "old faith", raskol: they cross themselves with two fingers, keep old icons) who grew up as the adopted son of the
head of a stonemasons' artel, Luka Kirilov, and his wife Mikhailitsa. The artel carries a beloved ancient icon of an angel (the "angel", the Sealed Angel) and builds a bridge at Kiev; the
treacherous bookkeeper Pimen Ivanov sells the community's holy things' fame to a lady; officials seize and seal the icons; the artel plots to steal the angel back; the old elder Marai (ded Marai)
and the wise Pamva, the sick old Levonty, Sevastyan, the English engineer Yakov Yakovlevich and his wife, and an English lady who seals a copy. Skaz (Leskov's way): the narrator talks in a
folk-bookish mixture: Church Slavonic flourishes and dialect, comic malapropisms, "-s" servility (Russian "-с": render as an old-fashioned "sir", sparingly, not every time), long winding sentences, sudden precise images.
The English must keep this voice: an uneducated but eloquent, devout, sly, warm storyteller; lively and spoken, never modern slang, never stiff archaism. Keep his comic misused words, his repetitions and his piety.
Natural literary English, slightly period, British-neutral. Don't flatten the humour.

## The translation
* One output line = one Russian paragraph, same order, nothing dropped, nothing added, nothing explained inside the text. Keep every sentence.
* Speech in curly quotes “ ”, a quotation inside speech in ‘ ’. The Russian dialogue dash is NOT carried over: use quotation marks. A dash — only as punctuation inside the sentence.
  Write ellipses as ... (three dots). Mark's own speech to the listeners (almost the whole book) is the narration of the paragraph: no quotation marks around it; the frame dialogue of
  chapters 1, 2 and 16 uses quotation marks, as does speech of the characters within his tale.
* Where the Russian paragraph is introduced by a dash only because it is the storyteller's continuing speech (chapters 2-16 start with "—"), write plain narration without quotes.
* Names (use exactly these): Mark Aleksandrov (Marochka), Luka Kirilov, Mikhailitsa, Pimen Ivanov (Pimen), old Marai ("дед Марой"), Pamva, Levonty (Leva), Sevastyan, Yakov Yakovlevich,
  the Dnieper, Kiev, the Volga steppe, the Mordvins, the Chuvash, Palikhovo, Moscow, Petersburg. Other names: transliterate simply (no diacritics) and use the same form everywhere.
* Terms: Christmastide (святки), St Basil's Eve (Васильев вечер = New Year's Eve), the Old Believers/the old faith, "schism" (раскол), artel (keep the word "artel"), "contractor" (рядчик),
  icon, the holy things ("holy image" for святыня), "lamp" (лампада), "the sealed angel" (запечатленный ангел), and so on. Church Slavonic liturgical phrases: render in a solemn English
  that sounds like old church speech, not in Slavonic transliteration. Foreign words in the source keep their sound (e.g. broken Jewish speech or English-accented Russian): render the broken
  speech lightly, with a few marked word-forms but WITHOUT mocking spelling or caricature; keep "Jew/Jewish" where the Russian has the neutral word and render the narrator's period words
  ("жид") as "Jew". Characters' talk of "those Jews" is the period's; leave it, do not add or remove.
* For each term a reader needs explained add a note line  `# GLOSS term | one-sentence explanation`  (anywhere in your file, e.g. at the end of each chapter). Aim at about 4-10 glosses per
  chapter: icon types and parts of the church/icon (Deisis, Sabaoth, Indiction, the Trinity of Abraham, hodegetria, riza/oklad, lampada, levkas), Old Believer practice (two-fingered sign,
  "Raskol", "Nachal prayer", "popovtsy / bespopovtsy", "Rogozhsky"), Russian measures and money (verst, arshin, sazhen, rouble, kopeck), peasant realia (artel, kvass, shushun, kokoshnik...), foreign persons. Short and in your own words.
* Chapter-ending lines and the spoken rhythm matter; keep Leskov's sharp, funny last lines.

## Speakers (this is what the audio voices are cast from)
Every paragraph line starts with a speaker tag |X|; a different voice inside a paragraph is switched with another |X| (the tag stays in the text).
Example:  |M| He said to me, |L| “Where are you going, Marochka?” |M| and I answered...
Codes:
  N  the frame narrator (the gentleman under the bearskin coat; the listeners' "we"; the frame paragraphs of chapters 1, 2 and 16 where it is the narrator's own description)
  M  Mark, the storyteller: his whole tale, all his narration, and his words to the listeners
  H  the innkeeper (chapter 1)
  L  Luka Kirilov     I  Mikhailitsa     P  Pimen Ivanov     R  old Marai     V  Pamva     Y  Yakov Yakovlevich (the English engineer)     E  the English lady (the engineer's wife or friend)
  X  any other man (Levonty, Sevastyan, an official, soldier, Jew bargaining, a driver, a monk...)     Z  any other woman
Rules:
  1. The narrating voice is the default: in chapters 1 and 2 the frame (N for descriptive lines; each speaker of a quoted line its own code: the innkeeper H, the red-haired man M, the fur coat N);
     from chapter 2 on, the narration is M.
  2. Every quoted utterance (in the tale) is tagged with the code of that person: Luka L, Mikhailitsa I, Pimen P, Marai R, Pamva V, Yakov Yakovlevich Y, the English lady E, others X/Z.
     A thought quoted in the first person stays with the narrator. Words reported without quotation ("he said that...") stay with the narrator M.
     Short attributions ("— said Luka —") are M's piece between two quoted pieces of the speaker.
  3. In the frame (chapters 1, 2, 16 and wherever the frame listeners interrupt, e.g. "— воскликнули мы", "— перебила рассказчика медвежья шуба"), the listeners' lines are N and Mark's answers M.
  4. Cut at the same places in English as the Russian cuts (at the dash or quotation marks), so that the Russian paragraph can be cut into the same pieces: the number and order of voices
     in the English paragraph must follow the Russian text. Don't tag tiny things: a single quoted word or a name used as a title, a prayer line inside narration, proverbs and imitated cries inside someone's
     own speech stay in that segment. Crowds or groups speaking: X.

## Pictures (scene markers)
Before the paragraph where the PLACE or the TIME changes put a line  @name  (lowercase letters, digits, underscore) and, right under it, a note line
`# SCENE: one sentence saying what the picture shows` (setting, who is there, time of day, weather; an illustrator draws from your note and the cast list below, so it must be self-sufficient).
The first paragraph of every chapter must carry a marker. One picture per scene, never more than about 550 English words (3.5-4 minutes of audio) between two markers; aim for a marker
about every 350-500 English words and at every change of place or of what is shown. Names are prefixed by the chapter: c01_ ... c16_ (e.g. c01_inn_snowstorm, c09_ ... c09_), numbered by the letters of
the story (the number in the name can be the chapter, then a short name; every name must be unique in the whole book).
Restraint: the cruelty is never shown: the hot sealing-wax / pitch poured on the angel's face, any beating, a death. Draw the place, the people waiting or reacting, the moment before or the quiet after.
Cast, so the illustrator draws them the same way everywhere: Mark (young mason, fair, beardless in the tale, a blue shirt); Luka Kirilov (head of the artel, sturdy, black-grey beard, tall); Mikhailitsa (his wife,
plump, kindly, headscarf, old sarafan); Pimen Ivanov (sly, thin, red face, small, bookkeeper's coat); old Marai (very old, white long beard, tall, tonsure-like bald patch, black caftan); Pamva (a thin holy old man, long grey hair, a monk's black robe);
Levonty (old, bent); Sevastyan (strong young blacksmith); Yakov Yakovlevich (Englishman, bridge engineer, frock coat, side whiskers); the English lady (tall, thin, grey travelling dress, bonnet);
the frame narrator (a gentleman in a bearskin coat); the red-haired storyteller (small, kneeling in the corner of the inn); the innkeeper (surly peasant on the stove, big black beard).

## File format (tr/<JOB>.txt)
```
== 3
@c03_dnieper_camp
# SCENE: ...
|M| First paragraph of chapter 3 ...
|M| Second paragraph ...
# GLOSS Old Believer | one sentence
```
A part header "== KEY" for every chapter of your job (keys exactly as in the src file header). Blank lines are ignored. Lines beginning with # are ignored by the build except GLOSS and SCENE.
Write the file in several chunks if needed (create it, then append with cat >> or edit), keep working until check_tr.py prints OK. Final report to me: 5-8 lines: the words counts, number of pictures,
speaker codes used, anything doubtful in the Russian, a list of passages where the Russian is obscure or you chose a reading. Don't write other report files.
