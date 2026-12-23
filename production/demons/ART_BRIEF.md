# Illustrations for Demons (Dostoevsky): brief for the picture makers

Demons is a very long novel (about 253,000 English words in 23 chapters, keys "1.I" ... "3.VIII"; Part One = 1.*, Part Two = 2.*, Part Three = 3.*). It is a reading edition; every picture is also placed in the PDF. Each of you draws the pictures for a RANGE of chapters.
House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly in palette, slightly stylised, NO text or letters in the pictures. Models for the code: ../the-life-of-arseniev/make_art_e03.py and ../a-gentle-creature/make_art.py (read the first 100 lines and 2-3 scenes). Read artlib.py (function list: man, woman, child, head, wall, window, table, samovar, lamp, candle, tree, hill, tufts, house, horse, rain, glow, vgrad, svg...) and chars.py (the recurring cast: USE these functions for the recurring people; any one-off person you build from artlib man()/woman()/child() with your own colours).

## What to deliver (files in this folder, production/demons/)
1. `make_art_dNN.py` (NN = your two-digit number, given in your task) that, run as `python3 make_art_dNN.py`, writes art/<name>.svg for all your pictures and `art_meta_dNN.json`:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="d03_example", fn=pic_name, part="1.V", en=57,
       alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       fig={"caption": "short English caption", "caption_ru": "короткая подпись"},   # always give one (max 6 words each)
       art_part=False),   # True only for the picture that opens a Part (1.I, 2.I, 3.I): it goes on top of that part's first page
]
if __name__ == "__main__": ... for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())) ; json.dump(meta, open("art_meta_dNN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "dNN_" prefix, letters/digits/underscores only, unique. `part` + `en` = the 0-based index of the ENGLISH paragraph (as printed by `python3 show.py <part>`, which prints "[index] text") where the scene begins; the picture sits in the book just before that paragraph. Pictures in story order, strictly increasing (part, en); never at index 0 of a chapter except for the first picture of a Part (art_part) and never on a "§ I" marker line (use the next paragraph).
2. The SVG files art/<name>.svg, checked with `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png; then LOOK at the PNG with the Read tool and fix obvious defects (figures floating off the floor, overlapping, wrong scale, an empty picture). Check every picture at least once.

## How many, and where
- Your task gives the count (about one picture per 3,500 English words) and your chapter range. A scene is a change of place, time or situation. Spread the pictures evenly through your range (no stretch of more than ~5,000 words without one); read the English text of your chapters first (`python3 show.py 1.III` etc.), then choose.
- Pick what Dostoevsky shows: the provincial Russian town of the 1860s, Skvoreshniki (the Stavrogin country house with its park, the pond, the lime avenue), Stepan Trofimovitch's room with its books and tea, the Drozdov drawing-room, the Lebyadkins' wretched lodging in the Bogoyavlensky quarter, the bridge and river, the governor's house and the fete (the great ballroom, the long tables, the tents, the quadrille, the fire), Kirillov's room with its tea and ball, Shatov's attic, Filipov's house, the woods and the Spasov monastery road, the high road with the traveller, a night train/station, the fire, the grove of the Skvoreshniki park, the town in snow/rain/mud, the Bogoroditsky convent and the gospel-woman. Use his actual objects: samovar, kerosene lamp, icon-lamp, ink-stained table, sofa, rug, ivory-handled things, books, carriage, droshky, tarantass, umbrella, lanterns, the green Tushin shawl, tea tray.
- People: use the cast in chars.py; show faces small and simply, as in the models; no close-ups needed. Varied compositions: wide landscapes with tiny figures, interiors with lamp glow, close object studies; vary the palette from picture to picture; time of day/weather as in the text.
- NO gratuitous violence, gore or nudity. The novel has murders, a suicide, a fire, a dead child, a duel: show these tactfully, from far away, in shadow, through objects (a lamp on a floor, a lantern, a bare room, the road at night, an empty chair, smoke on the horizon, a pond at dusk), never the act or a body. The Stavrogin suicide: only the empty room and the closed door/stair (or avoid it).
- PDF figures: ALL your pictures are placed in the PDF with their captions (max 6 words EN and RU, natural, no spoilers beyond the picture).
- Count of people in a picture: keep clean and readable; flat colours, soft light (glow, vignette from svg()).

## Rules
- Do not edit any file except your own make_art_dNN.py, art_meta_dNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py, render1.py. Several people draw at the same time: never run the other numbers' scripts and never run anything else in this folder. If headless Chrome exits with an error while others render, wait 20 s and retry (render1.py already retries).
- No text, letters or captions drawn inside the pictures (Cyrillic or Latin).
- Do not run git, do not publish, do not create other files, do not touch other folders.
- Final reply (max 10 lines): how many pictures, the list "name part en", anything weak.
