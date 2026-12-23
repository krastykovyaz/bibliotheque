# Illustrations for Oblomov (Goncharov): brief for the picture makers

Each of you draws the pictures of ONE segment (a run of Russian chapters; keys like "1.VII", "2.IV", "4.XI": the digit is the Part, the numeral the chapter). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly, slightly stylised, no text in the pictures. Models: ../the-idiot/make_art_s01.py (read the first 120 lines and 2-3 scenes) and ../the-life-of-arseniev/make_art_e03.py. Read artlib.py (function list) and chars.py (the recurring cast of Oblomov: USE these functions for the recurring people; any one-off person you may build from artlib man()/woman()/child()).

## What to deliver (files in this folder, production/oblomov/)
1. `make_art_sNN.py` (NN = your segment number, two digits) that, when run as `python3 make_art_sNN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_sNN.json`. Structure:
```python
import os, json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="s03_station_platform", fn=pic_name, part="1.I", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       focus=[[0.5,0.55],[0.3,0.6],[0.72,0.5]],   # 3 camera targets as fractions of width,height: a wide one first, then two close shots on the points of interest
       fx=None,   # or "flicker" (candle/lamp/stove night interiors), "snow", "rain", "leaves"
       fig=None,  # or {"caption": "short English caption", "caption_ru": "короткая подпись"} if it is a PDF key illustration
       art_part=False),  # True only for the picture that opens a Part of the novel (first chapter of Parts 1-4, paragraph 1): it goes on top of that Part's page
]
if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_sNN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "sNN_" prefix, letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based, as printed by `python3 show.py <part>`) where the scene begins. Pictures in story order, strictly increasing in (part, para). Your first picture sits at the first chapter of your segment, paragraph 1, unless your task says otherwise; if the segment opens a Part of the novel (1.I, 2.I, 3.I, 4.I), that opening picture has art_part=True and fig=None.
2. The SVG files art/<name>.svg, checked: `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png (use the pipeline venv python for render1.py; it needs Pillow; if Chrome exits with an error wait 20 s and retry), then LOOK at the PNG with the Read tool and fix obvious defects (figures floating off the floor, overlapping, wrong scale, empty picture). Check every picture at least once.

## How many, and where
- Count: given in your task (about one picture per 3,000 Russian words). Read your chapters with `python3 show.py <part>` (long: skim the Russian) and choose the scenes a reader would remember: places and moments of the story, spread evenly. No picture may cover more than about 4,500 Russian words, and do not cluster. NOTE: the English text (C. J. Hogarth) is a heavily abridged version: many stretches of the Russian have no English at all, so the pictures follow the Russian chapters, not Hogarth.
- Goncharov's world: St Petersburg, 1840s-50s. Gorokhovaya Street (the big house, the second floor flat), Oblomov's study with the sofa, the dusty window-sills, cobwebs, the round table with the dinner plates, the faded dressing-gown and slippers (a pair of 'soft slippers' by the bed), Zakhar's anteroom with the bench and the stove couch, the dark kitchen; the Neva and the Summer Garden in spring, the Nevsky, the opera, the countryside dacha at Pargolovo / Kolomyagi birch groves, lilac, a hill and a fir wood, a boat on a lake; the Vyborg side (Vyborgskaya storona): wooden houses, a yard with hens, a vegetable garden, a kitchen with a lively mistress; the Neva bridge raised in winter, the sledges; Stolz's carriage; Oblomovka (only in Part I chapter IX which others make). Draw the actual objects of the text: the lilac branch, the dressing-gown, the patched sleeve, the coffee mill, the sofa, the clock on the wall, the samovar, the biscuit pies, the ice on the Neva, the quiet Vyborg yard.
- People: use chars.py; show faces small and simply as in the models. Nothing gratuitous: Oblomov's decline, the illness and death (Part IV) are shown tactfully (a closed door, the sofa with the gown thrown over it, an empty armchair, a candle, a grave cross from far).
- Time of year/day/weather: follow the text (the May day, the spring thaw, the bright June, the grey autumn rain, the first snow, the winter Vyborg side); sky gradients, trees, hills from artlib; atmosphere (glow, vignette via svg(), fx).
- Variety: vary compositions (wide street views with tiny figures, interiors with window light, close object studies) and the palette from picture to picture.
- PDF key illustrations: mark with fig={...} about two thirds of your pictures (the best, spread across the segment; caption max 6 words EN and RU; the others are only for later). The Part-opening picture is art_part=True and fig=None.

## Rules
- Do not edit any file except your own make_art_sNN.py, art_meta_sNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py (if you need a new helper, define it inside your own file). Several people draw at the same time: never run the other segments' scripts and never run render.py or make_art.py.
- No text, letters or captions drawn in the pictures (Cyrillic or Latin).
- Do not run git. Do not create other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
