# Illustrations for War and Peace (Tolstoy): brief for the picture makers

A reading edition; 361 chapters, keys "<vol>.<part>.<chapter>" such as 1.1.I, 2.3.XV, 5.2.XII (vol 5 = the epilogues). Parts: 1.1-1.3 (Book 1-3, 1805), 2.1-2.5 (Books 4-8, 1806-1812), 3.1-3.3 (Books 9-11, 1812), 4.1-4.4 (Books 12-15, 1812-13), 5.1 first epilogue (1813-20), 5.2 second epilogue (Tolstoy's essay on history and free will). The English is the Maude translation, translation_en.json.
House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly, slightly stylised, NO text or letters in the pictures. Models: ../demons/make_art_d01.py ... d09 (read the first 80 lines and 2-3 scenes) and ../the-life-of-arseniev/make_art_e03.py. artlib.py here is a copy (functions: man, woman, child, head, wall, window, table, samovar, lamp, candle, tree, hill, tufts, house, horse, rain, glow, vgrad, svg, rug, frame, piano, cup, plate ...). chars.py (recurring cast; USE it for the recurring people; build one-off people with man()/woman()/child()).

## Deliver (files in this folder, production/war-and-peace/)
1. `make_art_wNN.py` (NN = your two-digit number) that, run as `python3 make_art_wNN.py`, writes art/<name>.svg for all your pictures and `art_meta_wNN.json`:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="w03_example", fn=pic_name, part="1.2.V", en=17,
       alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       fig={"caption": "short English caption", "caption_ru": "короткая подпись"},   # max 6 words each
       art_part=False),   # True only for the picture that opens a Part (chapter key ending .I): it goes on top of that chapter's first page
]
if __name__ == "__main__": for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())) ; json.dump(meta, open("art_meta_wNN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "wNN_" prefix, letters/digits/underscores only, unique. `part` + `en` = the 0-based index of the ENGLISH paragraph (as printed by `python3 show.py <part>`, which prints "[index] text") where the scene begins; the picture sits just before that paragraph. Story order, strictly increasing (part, en); `en` never 0 except for the opener (art_part=True, en=0, the first chapter of a Part). Each Part opener in your range MUST have an art_part picture (an establishing scene typical of that Part).
2. SVGs checked with `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png; LOOK at every PNG with the Read tool and fix obvious defects (figures floating, overlapping, wrong scale, empty picture).

## How many, and where
- Your task gives the chapter range and the count (about one picture per 6,500 English words, plus the Part openers). Read the English of your chapters first (`python3 show.py 1.1.III`), choose scenes of the story (a change of place/time/situation), spread evenly (no stretch over ~9,000 words without one).
- Draw what Tolstoy shows: Petersburg drawing-rooms (Anna Pavlovna's soiree), the Rostovs' Moscow house, the Bolkonskys' Bald Hills, Pierre's study and the Freemason lodge, Otradnoe (hunt, wolf, the Christmas sleigh, the moon night), Natasha's first ball, the opera, the field of Austerlitz at dawn, Schongraben, Tilsit raft, Borodino (Raevsky battery, the Shevardino redoubt, smoke, Kutuzov on the hill), the council in Fili hut, Moscow burning, Pierre in the burning city, the French retreat, the snowy road, Karataev, the capture and march, Petya's night camp, Prince Andrei's wound under the sky of Austerlitz, the dying Andrei in the Rostovs' cart, Nikolai and Marya, the last epilogue family scenes. Use real objects: samovar, candles, icon-lamp, carriage, troika, droshky, cannon, tents, bivouac fire, snow.
- People: the cast in chars.py, simply and small. Uniforms: Russian green coats and white breeches, French dark blue; hussars' dolmans. Varied compositions: wide landscapes with tiny figures, interiors with lamp glow, close object studies; vary palette and time of day.
- Battles and burning Moscow may be drawn, restrained and flat: smoke, lines of men, cannon, glow, distance. NO gore, no wounds shown in close-up, no bodies in the foreground, nothing gratuitous. Andrei's wound = a figure lying looking at the sky; Petya's death = a quiet dawn camp or the empty horse/road, not the act.
- ALL your pictures go into the PDF with their captions (max 6 words EN and RU, natural, no spoilers beyond the picture).

## Rules
- Edit only your own make_art_wNN.py, art_meta_wNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py, render1.py. Many people work at the same time: never run others' scripts. If headless Chrome exits with an error while others render, wait 20 s and retry (render1.py retries too).
- No text or letters inside the pictures. Do not run git, publish, or touch other folders.
- Final reply (max 8 lines): how many pictures, the list "name part en", anything weak.
