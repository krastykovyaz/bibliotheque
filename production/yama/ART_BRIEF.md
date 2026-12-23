# Illustrations for Yama / The Pit (Kuprin, 1909-1915): brief for the picture makers

Each of you draws the pictures of ONE segment (a run of chapters = "parts", keys like "1.VII", "2.IV", "4.XI"; the digit is the Part of the novel, the numeral the chapter). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly, slightly stylised, no text in the pictures. Models: ../the-idiot/make_art_s03.py and ../the-idiot/make_art_s05.py (read the first 100 lines and 2-3 scenes). Read artlib.py (function list) and chars.py (the recurring cast of Yama: platonov, lichonin, yarchenko, soloviev, zhenka, tamara, lyuba, anna_markovna, simeon, girl; USE them for recurring people; build one-off people from artlib man()/woman()/child()).

## What to deliver (files in this folder, production/yama/)
1. `make_art_sNN.py` (NN = your segment number, two digits) that, when run as `python3 make_art_sNN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_sNN.json`. Structure:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="s03_station_platform", fn=station_platform, part="1.I", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       focus=[[0.5,0.55],[0.3,0.6],[0.72,0.5]],   # 3 camera targets as fractions of width,height: a wide one first, then two close shots on the points of interest
       fx=None,   # or "flicker" (candle/lamp/stove night interiors), "snow", "rain", "leaves"
       fig=None,  # or {"caption": "short English caption", "caption_ru": "короткая подпись"} if it is a PDF key illustration
       art_part=False),  # True only for the picture that opens a Part of the novel (first chapter of Parts 1-3, paragraph 1): it goes on top of that Part's page
]
if __name__ == "__main__": for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())); json.dump(meta, open("art_meta_sNN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "sNN_" prefix, letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based, as printed by `python3 show.py <part>`: section headings are not counted) where the scene begins. Pictures in story order, strictly increasing in (part, para). Your first picture sits at the first chapter of your segment, paragraph 1 (or, if the segment opens a Part of the novel, the opening picture with art_part=True).
2. The SVG files art/<name>.svg, checked: `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png (use the pipeline venv python for render1.py; it needs Pillow; if Chrome exits with an error wait 20 s and retry), then LOOK at the PNG with the Read tool and fix obvious defects (figures floating off the floor, overlapping, wrong scale, empty picture). Check every picture at least once.

## How many, and where
- Count: given in your task (about one picture per 3,000-3,500 words). Read your chapters with `python3 show.py <part>` (long: skim) and choose scenes a reader would remember, spread evenly; no picture may cover more than about 4,500 Russian words. English reading text: translation_en.json (same paragraph numbers, but note show.py skips nothing here).
- Yama is a serious classic about a licensed brothel quarter of a southern Russian city (the Yamskaya streets, the houses of Treppel and Anna Markovna), c. 1900-1905, and the women and the students and the reporter who come to it. Draw the WORLD soberly: the two streets at dusk with red lanterns over carved porches, the stairs and corridor, the dance hall with chairs along the walls and the pianist, the girls' sleepy daytime kitchen and bedrooms (clothed, plain, tired), the doorman, the courtyard, the tavern, the river bank and the stevedores, the hospital ward, the cemetery road in rain, a student's room, the cheap hotel, a cab at night, the Easter-night crowd, the church, a river steamer on the Dnieper-like river, the sunlit steppe road. People: clothed, faces small, melancholy not seductive.
- STRICT: nothing erotic, no nudity, no sexual acts, no suggestion of them; no violence shown directly (fights, the suicide, the riot of the pogrom-like night, the death at the end: use shadows, doors, objects, distance, aftermath). The point of the book is sober witness and compassion.
- Time/day/weather follow the text: dusk, lanterns, night, grey dawn, spring thaw, summer river, autumn rain. Vary compositions (wide street views, interiors with lamp glow, close object studies) and palette.
- PDF key illustrations: mark fig={...} on all pictures except art_part ones (caption max 6 words EN and RU); the opening picture of a Part has art_part=True and fig=None.
- Pictures strictly increasing in (part, para); `para` = paragraph number as printed by show.py (1-based).

## Rules
- Do not edit any file except your own make_art_sNN.py, art_meta_sNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py (define new helpers in your own file). Never run other segments' scripts. No text/letters in the pictures. No git. No other files. Run render1.py with the pipeline venv python: ../pipeline/.venv/bin/python render1.py <names>. If Chrome exits with an error, wait 20 s and retry. Check every picture with the Read tool.
- Final reply (max 8 lines): count, list "name part para", anything weak.
