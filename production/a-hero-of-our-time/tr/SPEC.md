# Translation assignment: Lermontov, A Hero of Our Time (1840) -> English, for an audiobook + reading edition

Your input: tr/src/<JOB>.txt (numbered Russian paragraphs; headings start with "§ "). Your output: tr/<JOB>.txt. Check with
`cd production/a-hero-of-our-time && python3 check_tr.py <JOB>` until it prints OK (the CHECK-QUOTE lines are hints to look at, not errors).
Work only inside that folder (tr/). No git, no web requests needed (do NOT look up or copy any published English translation; this must be your own work).

## The translation
* Your own careful literary English, paragraph for paragraph: one output line = one Russian paragraph, same order, nothing dropped, nothing added, nothing explained
  inside the text. Lermontov's voice: precise, ironic, quick, never ornate; Pechorin cold and witty, Maxim Maximych a plain old soldier with "-s" politeness (Russian "-с");
  Werner dry, Grushnitsky in stock romantic phrases, the narrator an educated traveller. Dialogue must sound spoken. Keep the rhythm and the sharp endings of paragraphs.
  Don't modernise slang to American idiom; plain, clean, slightly period British-neutral English is right.
* Speech in curly quotes “ ”, a quotation inside speech in ‘ ’. Dashes: use the em dash — only as punctuation inside the sentence, never as a dialogue marker.
  Write ellipses as ... (three dots). Russian "!.." etc.: keep the feeling (“!..”).
* Foreign words: the French (and the Italian, Latin, Turkic/Tatar and Caucasian words) stay as Lermontov wrote them: French lines stay French (no translation in the text;
  where he writes French in Russian letters, such as «Пермете»... give the same sound in Latin letters). Common Caucasian terms stay as words (kunak, saklya, aul, burka,
  bashlyk, beshmet, abrek, dzhigit, duhan, chinar, gurda, churek ...). For each one that a reader needs explained, add a note line  `# GLOSS term | one-sentence explanation`
  (anywhere in your file; you can put them at the end). Also add `# GLOSS` lines for French/other phrases that need a gloss (give the meaning), ranks and realia. Keep the glosses short.
  Measures: verst, arshin, sazhen, pood, kopeck, rouble stay as they are (one GLOSS each).
* Ranks and titles: staff-captain (штабс-капитан), captain, colonel, general, cadet (юнкер), ensign, cornet; "Your Honour"/"Your Excellency"-style forms as in the text; "-s" politeness
  of Maxim Maximych: render with an old-fashioned "sir" / "-s"-like manner of speech consistently (e.g. “Yes, sir”, “Quite so, sir”), not by transliteration.
* Names (use exactly these): Pechorin; Grigory Alexandrovich; Maxim Maximych; Bela; Kazbich; Azamat; Karagyoz (the horse); Yanko; Grushnitsky; Werner; Vera; Princess Mary
  (Мери = Mary, with the princess's family name Ligovskaya, "Princess Ligovskaya" for the mother, "the Ligovskoys" as a pair); Vulich; Kislovodsk, Pyatigorsk, Essentuki, Zheleznovodsk,
  Stavropol, Tiflis, Kabarda, the Terek, the Aragva, Mount Mashuk, Beshtau, Gud-Gora, the Koishaur valley, the Cross Mountain, Taman, Gelendzhik, Kamenny Brod, the Line.
  Other names: transliterate simply (no diacritics), the usual English way, and use the same form everywhere. Patronymics with Russian names are kept (Maxim Maximych, Alexei Petrovich).
* Songs and verse (one Russian paragraph = one English paragraph): turn them into English verse lines of your own, rhymed if it comes naturally, joined with a space
  (no slashes), each line beginning with a capital. Quoted verse of others (Griboyedov, Pushkin, Byron...) likewise.
* Letters and written texts: same, in character.
* Heading lines "§ ..." are translated too ("§ Part One", "§ 11th May." as "§ May 11th." etc.) and stay one line each, no |X| tag.

## Speakers (this is what the audio voices are cast from: it matters a lot)
Every paragraph line starts with a speaker tag |X|; a different voice inside a paragraph is switched with another |X| (the tag stays in the text, no spaces needed inside).
Example:  |A| “Fine horse!” |M| said Azamat, as I heard,   (the words that report speaking, "said he", "I answered", belong to the person who narrates)
Codes:
  N  the travelling narrator (the officer-writer who meets Maxim Maximych): the Foreword, the frame of "Bela", all of "Maxim Maximych", the Preface of the journal, his own questions
  M  Maxim Maximych: his speech to the narrator AND his whole telling of "Bela" (the story is in his voice; the narrator's frame paragraphs are N); in "Maxim Maximych" he is a character.
  P  Pechorin: the voice of his journal (Taman, Princess Mary, The Fatalist: the narrating paragraphs and his own spoken lines are all P) and his quoted words when others tell (Bela, Maxim Maximych)
  G  Grushnitsky      W  Doctor Werner      Y  Princess Mary      L  Princess Ligovskaya (her mother)      V  Vera
  B  Bela      K  Kazbich      A  Azamat      U  Vulich      S  the smuggler girl of Taman (the "undine")      J  Yanko (the smuggler)      O  the blind boy      H  the old woman of Taman
  D  the dragoon captain (Mary)      E  an elderly man (e.g. Bela's father the old prince, the old Cossack, an old soldier)      X  any other man (officer, Cossack, servant, Ossetian driver, a guest...)
  Z  any other woman (Cossack woman, a lady at the springs, a servant...)
Rules:
  1. The narrating voice of the paragraph is the default: in "Bela" (after the narrator's frame) M; in the journal tales P; the frame and "Maxim Maximych" N.
  2. EVERY quoted utterance of another person is tagged with that person's code: never leave a quoted line of Kazbich, Grushnitsky, Vera... inside an M/N/P segment. Where a character is not
     listed use X/Z/E/D. A thought quoted in the first person (“'A-ha!' I thought”) stays with the narrator. Words reported without a quotation (“he said that...”) stay with the narrator.
  3. Cut at the same places in English as the Russian cuts (at the dash or quotation marks), so that the Russian paragraph can be cut into the same pieces: the number and order
     of voices in the English paragraph must follow the Russian text. Short attributions ("— said he —") are the narrator's piece between two quoted pieces of the speaker.
  4. Don't tag tiny things: a single quoted word or a name used as a title (the “Hero of Our Time”), proverbs and imitated cries inside one's own speech stay in that segment.
     A crowd or a pair of persons speaking: X. Letters read aloud: the letter's writer's code for the whole letter (Vera's letter V; Werner's notes W; Pechorin's own letter P).
  5. In "Bela", Maxim Maximych's telling contains Pechorin, Bela, Kazbich, Azamat etc. as characters: they get their own codes; Maxim's lines "I said to him" are M.

## Pictures (scene markers)
Before the paragraph where the PLACE or the TIME changes put a line  @name  (lowercase letters, digits, underscore) and, right under it, a note line
`# SCENE: one sentence saying what the picture shows` (setting, who is there, time of day, weather; an illustrator will draw from your note).
The first paragraph of every part must carry a marker. One picture per scene, and never more than about 550 English words (3.5-4 minutes of audio) between two markers; aim for a marker
about every 350-500 English words and at every change of place. Names are prefixed by your tale: fw_ Foreword, b01_ Bela, mm01_ Maxim Maximych, t01_ Taman (the journal preface = t01),
pm01_ Princess Mary, fa01_ The Fatalist (numbered in order; A4 continues the Mary numbering from the number the first Mary file ends at: A3 uses pm01..pm30, A4 uses pm31 upwards).
Violence (the abduction, the killing of Bela's father and Kazbich's vengeance, the duel, Vulich's death, the murder of the Cossack) is drawn with restraint: name and describe the place and the
moment before or after, never the blow itself (e.g. b30_cliff_before_shot). Pictures are drawn later by a painter who reads only your SCENE notes, so they must be self-sufficient.

## File format (tr/<JOB>.txt)
```
== I
@b01_koishaur_road
# SCENE: ...
|N| First paragraph of part I ...
|M| Second paragraph ...
```
A part header "== KEY" for every part of your job (keys exactly as in the src file header: Foreword, I, II, III, IV, V). Blank lines are ignored. Lines beginning with # are ignored by the build.
Write the file in several chunks if needed (create it, then append with cat >> or edit), keep working until check_tr.py prints OK. Final report to me: 5-8 lines: the words counts, number of pictures, speaker codes used,
anything doubtful. Don't write other report files.
