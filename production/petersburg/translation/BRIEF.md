# Translating Andrei Bely, «Петербург» (first redaction, 1913-14 / book 1916) into English

This is an original translation made with AI (Claude) for a public reading edition. Translate from the Russian in front of you ONLY.
Do not look up, recall or imitate any published English translation of this novel (Cournos, Maguire/Malmstad, McDuff, Elsworth).

## Files (all under production/petersburg/translation/)
- Input: `ru/<chunk>.json`, a JSON list of Russian paragraphs.
- Output, one pair per chunk, written as soon as that chunk is done (never batch several chunks before saving):
  - `en/<chunk>.json`: a JSON list of English paragraphs, EXACTLY the same length and order. One input string = one output string. Never merge, split, drop or summarise.
  - `speakers/<chunk>.json`: a JSON object, see "Speakers".
- After each chunk run: `python3 -I production/petersburg/translation/check.py <chunk>` and fix what it reports.
- Write only your own chunks. Change nothing else.
Use the Write tool to save each file. Read one chunk at a time. Do not spawn further agents.

## Style
- Complete and faithful: every sentence, every repetition. Bely's prose is rhythmic, almost metrical, full of deliberate repetitions, sound play, coinages and odd punctuation. Keep them. Do not smooth or normalise. Keep colons, semicolons, dashes and dash-led paragraphs where English can bear them.
- British spelling (colour, grey, towards, neighbour).
- Dialogue: the Russian writes `— «Text»`. In English write “Text” without the leading dash. A narrative paragraph that starts with a dash keeps its dash.
- Use curly quotes “ ” for speech and quoted words, ‘ ’ for quotes inside them, apostrophe ’.
- A string starting with `§ ` is a section heading: keep the `§ ` prefix, translate, and write it in CAPITALS.
- A string containing `\n` is verse: translate it as verse with the SAME number of lines, joined by `\n`, keeping rhythm and, where it comes naturally, rhyme. Translate Pushkin and others yourself.
- French, German and Latin phrases stay in their language (restore nothing, keep as printed). Asterisks stay where they are.
- Mispronunciations, peasant and servant speech, baby talk: render with comparable colloquial English.
- No translator's notes, no brackets with explanations.

## Names and recurring phrases (use exactly these)
Apollon Apollonovich Ableukhov (the senator); Nikolai Apollonovich (Nikolenka, Kolenka); Anna Petrovna; Alexander Ivanovich Dudkin (at first "the stranger with the little black moustache"); Lippanchenko; Zoya Zakharovna Fleisch; Sofya Petrovna Likhutina ("the angel Peri"); Sergei Sergeich Likhutin (second lieutenant); Varvara Evgrafovna Solovyova; Semyonych (the old valet); Mavrushka; Pavel Yakovlevich Morkovin; Styopka; Shishnarfne (Shishnarfiev); Enfranshish (Енфраншиш, a nonsense word); Pepp Peppovich Pepp; Missy / tante Lise as printed; Matvei Morzhov.
- Учреждение = the Institution; особа = a personage / the Personage (the mysterious man); сенатор = the senator
- мозговая игра = cerebral play; эфемерность бытия = the ephemerality of being
- сардинница ужасного содержания = the sardine tin of dreadful contents; узелок / узелочек = bundle / little bundle
- красное домино = the red domino; белое домино = the white domino
- Медный Всадник = the Bronze Horseman; Летучий Голландец = the Flying Dutchman
- Невский Проспект = Nevsky Prospect; проспект = prospect; Острова = the Islands; Васильевский Остров = Vasilyevsky Island; Зимняя Канавка = the Winter Canal; Летний сад = the Summer Garden; Мойка, Фонтанка = the Moika, the Fontanka
- котелок = bowler; разночинец = raznochinets; обыватель = the man in the street (heading ОБЫВАТЕЛЬ = THE MAN IN THE STREET); курсистка = woman student
- тяжелый, тяготящий = heavy, oppressive (the recurring phrase «глухим, тяготящим оттенком» = "with a muffled, oppressive tinge")
- ваше высокопревосходительство = Your Excellency; барин = the master; барыня = the mistress
- "ы" (the letter/sound) = "y" with the Russian letter kept where the text discusses it: «ы»
- верста = verst, аршин = arshin (keep), рубль = rouble
- Refrain: «Дурачок, простачок / Коленька танцует: / Он надел колпачок — / На коне гарцует.» =
  "Silly-billy, simpleton, / Kolenka is dancing: / He has put his nightcap on, / On his steed he's prancing."
- Refrain: «Благороден, строен, бледен, / Волоса, как лен; / Мыслью — щедр и чувством беден / Н. А. А. — кто ж он?» =
  "Noble, slender, pale of face, / Hair as fair as flax; / Rich in thought, in feeling base: / N. A. A. he lacks?" (last line: "N. A. A. — who's he?")
  Use: "Noble, slender, pale is he, / Flaxen is his hair; / Rich in thought, in feeling poor, / N. A. A. — who's there?"
- Song «Купи маминька на платье / Жиганету синева…» = "Buy me, mummy, for a frock / Some jaconet so blue…"

## Speakers (for the audiobook)
`speakers/<chunk>.json` maps the 0-based paragraph index (as a string) to a list with one label for EACH top-level “…” span in your English paragraph, in order. Only paragraphs that contain “ need an entry; verse and headings need none.
A span that is not spoken or thought aloud (a title, a quoted word, a newspaper cutting, a letter quoted by the narrator) is "NARRATOR".
Labels: APOLLON, NIKOLAI, DUDKIN, LIPPANCHENKO, SOFYA, LIKHUTIN, ANNA_PETROVNA, VARVARA, SEMYONYCH, MORKOVIN, STYOPKA, ZOYA, SHISHNARFNE, MAVRUSHKA, BRONZE_HORSEMAN; other characters get a new UPPER_SNAKE label; anonymous street voices are VOICE_MAN or VOICE_WOMAN.
