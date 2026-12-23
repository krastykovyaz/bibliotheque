# Illustrations for Resurrection (Tolstoy): brief for the picture makers

Each of you draws the pictures for ONE range of chapters (keys part.chapter, like "1.XIV", "2.III", "3.XXVII"). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py in this folder (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly in palette, slightly stylised, NO text or letters in the pictures. Models: ../a-gentle-creature/make_art.py (read its first 120 lines and 2-3 scenes), ../the-life-of-arseniev/make_art_e01.py (local helpers, the ITEMS list, the runner at the bottom) and ../the-life-of-arseniev/ART_BRIEF.md (same layout of deliverables as below). Read artlib.py (the function list). The text: `python3 show_ru.py 1.XIV 1.XV` prints the Russian chapters with 1-based paragraph numbers [n]; the English (Maude) is in raw/en_paras_fixed.json (or `python3 show.py <chapter>` for both languages, groups). Read your chapters (at least skim them all in the Russian or English) before choosing scenes.

## Deliverables (files in this folder, production/resurrection/)
1. `make_art_rNN.py` (NN = your number, two digits) that, run as `python3 make_art_rNN.py`, writes art/<name>.svg for all your pictures and `art_meta_rNN.json`. Structure (as in the Arseniev models):
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
def scene_fn(): ... return body_svg_string      # the runner applies artlib.svg(body)
ITEMS = [  # in story order
  dict(name="r03_trial_hall", fn=scene_fn, part="1.IX", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       fig={"caption": "short English caption (max 6 words)", "caption_ru": "короткая подпись (до 6 слов)"},   # every picture is a PDF illustration, except an art_part opener
       art_part=False),   # True ONLY for the picture that opens a Part of the novel (first chapter 1.I, 2.I, 3.I): it goes on top of that part's page
]
if __name__ == "__main__": for each item: artlib._ids[0] = 0; write art/<name>.svg = svg(fn()); write art_meta_rNN.json = list of {name, part, para, alt, fig, art_part}
```
   Names: lower-case, "rNN_" prefix, letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based as printed by show_ru.py) at which the scene begins (the picture is placed just before it); pictures strictly increasing in (chapter order, para); the picture for a chapter's start uses para 1 (in 1.I the first four paragraphs are the Gospel epigraphs: its picture uses para 5).
2. Check XML validity with `python3 chk.py`, and LOOK at each picture: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png, then open the PNG with the Read tool and fix defects (figures floating off the floor, overlap, wrong scale, empty picture). If Chrome exits with an error while other agents run it, wait 20 s and retry.

## How many, and which
- 6 or 7 pictures for your range (about one per 3,000 words of English): spread them evenly through the range, in different places of the story. A picture shows a place or an event from the text: draw Tolstoy's actual objects (the prison corridor, the court room with the portrait of the Tsar and the mirror with the "Zertsalo", the kitchen, the Easter night mist and the breaking river ice, the cab, the manor, the village hut, the railway, the convoy road, the cell with its bunks, the church, drawing-rooms, a Siberian tracks).
- People: faces small and simple as in the models. Recurring cast (same look everywhere): Nekhludov: tall, well-built, short dark-brown beard and moustache, dark frock coat (in 1.XII-1.XVIII, set 10 years earlier: young, clean-shaven or only a light moustache, a student's or an officer's tunic); Maslova/Katusha: young, black hair, dark eyes, pale face, as a girl a white dress with a pink ribbon in a black plait, as a prisoner a grey long gown and a white kerchief on her head (later a grey-brown jacket and kerchief on the road); the two old aunts; the Korchagin family in fashionable dress; prisoners in grey coats and caps. Keep the scene tactful: no gore, no nudity; the seduction (1.XVII), the flogging (1.XLVI), the dead convict, and sad moments are shown from afar, through objects (a window with a lamp and fog, the ice on the river, a rod on the floor, a lantern), never directly.
- Variety: vary composition (wide landscapes with tiny figures, interiors with lamp glow, close object studies) and palette from picture to picture.
- Every picture must have a different composition from the others in your set.

## Rules
- Do not edit any file except your own make_art_rNN.py, art_meta_rNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py. Never run other people's scripts, render.py or make_art.py. If you need a new helper, define it inside your own file.
- No text, letters or captions drawn in the pictures (Cyrillic or Latin).
- Do not run git. Do not create other files. No network.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
