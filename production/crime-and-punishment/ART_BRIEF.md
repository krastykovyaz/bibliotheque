# Illustrations for Crime and Punishment: brief for the picture makers

Each of you draws the pictures of ONE Part (a run of chapters = keys like "2.I", "2.VII"). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly in palette, slightly stylised, NO text or letters in the pictures. Models: ../a-gentle-creature/make_art.py (Dostoevsky's Petersburg: read its first 120 lines and 2-3 scenes), ../the-life-of-arseniev/make_art_e01.py (local helpers pattern) and artlib.py (function list) and chars.py here (the recurring cast: USE these functions for the recurring people; any one-off person you may build from artlib man()/woman()/child()).
Petersburg, July 1865-ish: yellow-grey stucco houses, five-storey tenements around the Haymarket (Sennaya), canals with stone embankments and wooden bridges, narrow dirty stairs, a garret like a cupboard (Raskolnikov's yellow-papered room), tavern and cellar interiors, the Neva at dusk, the Nikolaevsky bridge, the cathedral dome, heat, dust, whitewash, a pale summer sky; Siberia in the epilogue (a wide river, steppe, a fortress shed).

## What to deliver (files in this folder, production/crime-and-punishment/)
1. `make_art_pN.py` (N = your part number: 1-6, or `pE` for the Epilogue) that, when run as `python3 make_art_pN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_pN.json`. Structure:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="p2_marmeladov_stairs", fn=pic_name, part="2.I", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       fig={"caption": "short English caption", "caption_ru": "короткая подпись"},   # EVERY picture gets a caption (max 6 words each language)
       art_part=False),  # True ONLY for the opening picture of your Part (first chapter, para 1): it goes on top of the Part's page
]
if __name__ == "__main__": ... for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())) ; json.dump(meta, open("art_meta_pN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "pN_" prefix (N = 1-6 or e), letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based, as printed by `python3 show.py <part>` in the "[RU n]" headings) where the scene begins. Pictures in story order, strictly increasing in (part, para). Your first picture is at your first chapter, para 1, with art_part=True.
2. Check: `python3 chk.py` (XML validity), then render with `../pipeline/.venv/bin/python render1.py <name> [<name>...]` (writes art/png/<name>.png) and LOOK at every PNG with the Read tool; fix obvious defects (figures floating off the floor, overlap, wrong scale, empty picture). Render only your own pictures.

## How many, and where
- Count: about one picture per 3,000 words of the Russian text (your target number is in your task); one scene per place/time change; where a long scene stays in one room, pick the most visual moment. Read your chapters in English with `python3 show.py <part>`.
- Draw Dostoevsky's actual objects and places: the garret, the stairs, the yellow wallpaper, the sofa, the tavern, the Haymarket crowd, the canal, the bridge, the pawnbroker's flat from the DOORWAY (never the crime), the courtyard, the police office, Sonia's room with the candle and the Gospel, the Marmeladovs' room with the children, Porfiry's office, the garret-flat of Razumihin, the Crystal Palace tavern, Svidrigailov's hotel...
- THE MURDER IS NEVER DRAWN. No axe, no blood, no body, no violence: for the crime and its aftermath use the street at dusk, the staircase, the closed door, the courtyard, the bridge, the canal, a feverish room, a shadow, an empty doorway. Svidrigailov's suicide and Katerina Ivanovna's death and Marmeladov's accident: only from a distance, from behind, through an object (the crowd's backs, a candle, an empty chair, a window). No nudity; the dream of the beaten mare is shown tactfully (a village road, a cart, a crowd from far, a small boy's back, no cruelty).
- People: faces small and simple, as in the models; no close-ups needed; the same person looks the same everywhere (use chars.py).
- Vary the composition (wide streets with tiny figures, interiors with lamp glow, close object studies: the candle and the book, the cross and the icon, the gate, the clock) and the palette from picture to picture. Weather/time as in the text.

## Rules
- Do not edit any file except your own make_art_pN.py, art_meta_pN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py, show.py (if you need a new helper, define it inside your own file). Several people draw at the same time: never run the other parts' scripts and never run render.py or other make_art scripts.
- No text, letters or captions drawn in the pictures (Cyrillic or Latin).
- Do not run git, no network, do not create other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.

## ADDENDUM (supersedes the "murder is never drawn" rule; the user wants these classic scenes drawn)
The murder, the mare dream, Marmeladov's accident, Katerina Ivanovna's death and Svidrigailov's pistol MUST now be drawn, in the same flat house style: dramatic and readable but NOT gory: no blood detail, no wounds shown, no gratuitous cruelty (silhouettes, raised arm, a figure falling or lying, a dropped object, shadows, red used sparingly as a cloth or a sky, never as blood). Faces small and simple. Replace (delete the svg and png of) any earlier substitute picture of yours that the new scene makes redundant, and keep meta consistent (art_meta_pN.json is the only list: pictures in strict story order by (part, para); every picture a caption in both languages and alt text; the opening art_part picture stays).
