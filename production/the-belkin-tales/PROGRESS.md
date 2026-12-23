# The Belkin Tales: progress notes

Slug `the-belkin-tales`, prefix `The_Belkin_Tales`. Python: `../pipeline/.venv/bin/python`. Run everything local with `./build_all.sh` (retries each step).

## Done
- Source: ru.wikisource.org (Повести покойного Ивана Петровича Белкина (Пушкин)), compared with az.lib.ru text_0422. `raw/`, `clean_source.py` -> `source_clean.json` (parts I foreword, II Shot, III Blizzard, IV Undertaker, V Stationmaster, VI Young Lady; 18,991 RU words). The FIXES list in clean_source.py holds the six scan fixes.
- Translation: `tr/01..06*.txt` (own translation, paragraph for paragraph) -> `translation_en.json` (24,553 EN words, about 164 min).
- `build_inputs.py` (+ `scenes_plan.py`, `ru_cuts.py`): voice scripts EN/RU, scenes.json, voices_gemini_en.json / voices_gemini.json (never overwrites existing entries).
- Art: `make_art.py` + `cast.py` (people), `props.py`, `art_a.py` (I-II), `art_b.py` (III-IV), `art_c.py` (V-VI); 67 pictures + covers EN/RU. `render.py` makes art/png, `sheet.py` contact sheet.
- `make_book_json.py` -> `book.json` (4 episodes: I-II, III-IV, V, VI).

## Doubtful / to decide
- Episode V (Stationmaster) is about 30 min, under the 40-minute floor: no grouping at tale boundaries gives all episodes 40-60.
- Episode 1 (foreword + Shot) is about 41 min.
- "§ I / § II" in the Shot are spoken as "Part one/two" in the voice script only.
- the-blizzard is a separate standalone book (English translation of Metel); this book has its own translation of part III. Untouched.

## Not done (not allowed here)
No audio, no video, no upload, no site publishing, no git.
