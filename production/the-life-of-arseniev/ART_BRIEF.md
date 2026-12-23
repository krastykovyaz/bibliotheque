# Illustrations for The Life of Arseniev: brief for the picture makers

Each of you draws the pictures of ONE episode (a run of chapters = "parts", keys like "1.I", "2.XIV", "5.XXXI"). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly in palette, slightly stylised, no text in the pictures. Models: ../a-gentle-creature/make_art.py (read its first 120 lines and 2-3 scenes) and ../a-common-story/make_art_cs_1.py. Read artlib.py (function list) and chars.py (the recurring cast: USE these functions for the recurring people; any one-off person you may build from artlib man()/woman()/child()).

## What to deliver (files in this folder, production/the-life-of-arseniev/)
1. `make_art_eNN.py` (NN = your episode number, two digits) that, when run as `python3 make_art_eNN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_eNN.json`. Structure:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="e03_estate_dawn", fn=estate_dawn, part="1.XVI", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       focus=[[0.5,0.55],[0.3,0.6],[0.72,0.5]],   # 3 camera targets as fractions of width,height: a wide one first, then two close shots on the points of interest
       fx=None,   # or "flicker" (candle/lamp/stove night interiors), "snow", "rain", "leaves"
       fig=None,  # or {"caption": "short English caption", "caption_ru": "короткая подпись"} if it is one of the PDF key illustrations
       art_part=False),  # True only for a picture that opens a Book (the first chapter of Books 1-5): it goes on top of that part's page
]
if __name__ == "__main__": ... for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())) ; json.dump(meta, open(f"art_meta_eNN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "eNN_" prefix, letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based, as printed by `python3 show.py <part>`) where the scene begins (the picture is shown from that paragraph on, until the next picture). Pictures must be in story order and strictly increasing in (part, para). Your first picture must be at the first part of your episode, paragraph 1.
2. The SVG files art/<name>.svg, checked: `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png (use the pipeline venv python for render1.py; it needs Pillow), then LOOK at the PNG with the Read tool and fix obvious defects (figures floating off the floor, overlapping, people the wrong scale, empty picture). Check at least every picture once.

## How many, and where
- Count: about one picture per 4 minutes of audio. Your episode's length is given in your task (about 150 words a minute of English; Russian text words x 1.25 = English words). A scene is a change of place, time or situation in the story: break at a place/time change, and where a long stretch stays in one place, still change the picture (another angle, another object, another moment) every ~5 minutes at the most. No picture may cover more than about 900 Russian words (~7 min).
- Pick what Bunin shows: the estate, the steppe, the Sinkhole, the threshing barn, the church at Easter, the gymnasium, the Oryol streets, the river, the library, the trains, the winter roads, the weddings and funerals' surroundings. Bunin's images are precise and sensuous: draw his actual objects (the tarantass, the samovar, the kerosene lamp, the stove, the icons, the geese, the haystacks, the rooks, the snow, the lilacs, the wet roofs).
- People: Alexei appears at his age in the scene (alexei_child / alexei_boy / alexei_youth / alexei_man); show faces small and simply, as in the models; no close-ups needed. No gore, no nudity. Sad, tragic or intimate moments (deaths, Lika) are shown tactfully: from behind, in shadow, through an object (an empty chair, a candle, a window), not directly.
- Time of year/day/weather: follow the text; use sky gradients, hills, tufts, trees from artlib; add atmosphere (glow, vignette via svg(), fx).
- Variety: vary the composition (wide landscapes with tiny figures, interiors with lamp glow, close object studies) and the palette from picture to picture.
- PDF key illustrations: mark 3 or 4 of your pictures (the most beautiful, spread across the episode) with fig={...} (caption max 6 words EN and RU). In an episode that opens a Book (episodes 1, 4, 7, 9, 11) mark the first picture (para 1 of the first chapter) art_part=True.

## Rules
- Do not edit any file except your own make_art_eNN.py, art_meta_eNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py or chars.py (if you need a new helper, define it inside your own file). Several people draw at the same time: never run the other episodes' scripts and never run render.py or make_art.py.
- No text, letters or captions drawn in the pictures (Cyrillic or Latin).
- Do not run git. Do not create other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
