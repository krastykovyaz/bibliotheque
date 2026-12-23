# Illustrations for The Precipice (Goncharov, Обрыв, 1869): brief for the picture makers

Each of you draws the pictures of ONE segment (a run of chapters = "parts", keys like "1.VII", "2.IV", "4.XI"; the digit is the Part of the novel (five Parts), the numeral the chapter). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly, slightly stylised, no text in the pictures. Models: ../the-idiot/make_art_s03.py and ../the-idiot/make_art_s06.py (read the first 120 lines and 2-3 scenes), ../a-gentle-creature/make_art.py. Read artlib.py (function list: `grep -n "^def " artlib.py`) and chars.py (the recurring cast of The Precipice: USE these functions for the recurring people; any one-off person you may build from artlib man()/woman()/child()).

## What to deliver (files in this folder, production/the-precipice/)
1. `make_art_sNN.py` (NN = your segment number, two digits) that, when run as `python3 make_art_sNN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_sNN.json`. Structure:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="s03_volga_cliff", fn=volga_cliff, part="1.XV", para=12, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       fig={"caption": "short English caption", "caption_ru": "короткая подпись"},   # every picture is a PDF figure, except the Part opener
       art_part=False),  # True only for the picture that opens a Part of the novel (first chapter of Parts 1-5, paragraph 1): it goes on top of that Part's page
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_sNN.json", "w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "sNN_" prefix, letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based, as printed by `python3 show.py <part>`) where the scene begins (the picture will be printed after that paragraph). Pictures in story order, strictly increasing in (part, para). Pick `para` so that it is a paragraph of the scene, not a section start.
2. The SVG files art/<name>.svg, checked: `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png (use the pipeline venv python for render1.py; it needs Pillow; if Chrome exits with an error wait 20 s and retry), then LOOK at the PNG with the Read tool and fix obvious defects (figures floating off the floor, overlapping, wrong scale, empty picture). Check every picture at least once.

## How many, and where
- Count: given in your task (about one picture per 3,500 words of the novel). Read your chapters with `python3 show.py <part>` (long: skim; the Russian is the full text) and choose the scenes a reader would remember: places and moments of the story, spread evenly over your segment (no picture may cover more than about 5,000 Russian words; do not cluster). The English edition is a condensed version that keeps most dialogue scenes, so prefer scenes built on dialogue, places, and moments rather than on inner monologue.
- Goncharov's world: 1850s Russia. St Petersburg (Raisky's flat, the Belovodova house with its marble reserve, the Ayanov card table), then the provincial town on the Volga: Malinovka, the Berezhkov family estate on a hill above the river: the old wooden manor with its long corridors, the garden and orchard, the old "old house" where Vera lives apart, the grandmother's study with account-books and keys, the dining room with samovar, the servants (Yakob, Savely, Marina, Egorka), the river Volga seen from the cliff, the ferry, the wooded Precipice (обрыв) at the end of the garden with its old arbour and the fields beyond, the town (Kozlov's small flat, the Kritskaya house, the Tychkov house, the Governor's), the church and Sunday mass, the village, the forest estate of Tushin at Dubrovka, the storms, the moonlit nights, autumn mist and winter snow, the final departure by the Volga ferry and Italy at the very end.
- People: use chars.py; show faces small and simply as in the models. No gore, no nudity, nothing gratuitous. The dramatic moments (the night of Vera's fall at the Precipice, Mark's duel/shot, the rain-soaked ruined meeting, Vera's fever, the confession to the grandmother, the grandmother's night walk) are shown tactfully and quietly: from behind, in shadow, through objects (a lit window, a bench, a shawl, a candle, an empty arbour, a closed door, a storm cloud), not directly.
- Time of year/day/weather: follow the text; sky gradients, hills, trees (lime, birch, pine, apple) from artlib; atmosphere (glow, vignette via svg()).
- Variety: vary compositions (wide landscapes with tiny figures, interiors with lamp glow, close object studies) and the palette from picture to picture.
- Every picture is a PDF figure: give fig = {"caption": ..., "caption_ru": ...} (max 7 words each). The picture that opens a Part (if your segment contains the first chapter of a Part: parts 1.I, 2.I, 3.I, 4.I, 5.I), paragraph 1, is art_part=True with fig=None, and counts as one of your pictures.

## Rules
- Do not edit any file except your own make_art_sNN.py, art_meta_sNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py (if you need a new helper, define it inside your own file). Several people draw at the same time: never run the other segments' scripts and never run any other make_art or render script.
- No text, letters or captions drawn in the pictures (Cyrillic or Latin).
- Do not run git. Do not create other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
