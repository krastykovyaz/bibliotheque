# Illustrations for A Sportsman's Sketches (Turgenev): brief for the picture makers

The book is 25 stories ("parts" keyed I ... XXV, see `python3 show.py I` for the Russian text with the paragraph numbers [n], add the word `en` for Garnett's English: `python3 show.py I en`). Each of you draws the pictures of a run of stories. House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly in palette, slightly stylised, no text in the pictures. Models: ../the-life-of-arseniev/make_art_e01.py and ../the-life-of-arseniev/ART_BRIEF.md (read both: same workflow), ../a-gentle-creature/make_art.py. Read artlib.py (function list). There is no chars.py here: for people use artlib man()/woman()/child(); define your recurring characters (e.g. the narrator the Sportsman in a green shooting coat with a gun and a dog, Yermolai, Khor and Kalinitch) once as small functions inside YOUR OWN file so that they look the same in all your pictures.

## What to deliver (files in this folder, production/a-sportsmans-sketches/)
1. `make_art_NN.py` (NN = your group letter-number given in your task) that, when run as `python3 make_art_NN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_NN.json`. Structure as in the Arseniev brief:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="s01_hor_kalinitch", fn=pic_name, part="I", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       focus=[[0.5,0.55],[0.3,0.6],[0.72,0.5]], fx=None,   # fx: None or "flicker", "snow", "rain", "leaves"
       fig=None,    # or {"caption": "short English caption (max 6 words)", "caption_ru": "короткая подпись"} for every picture that is NOT an opener
       art_part=True),  # True only for the picture of paragraph 1 of a story (it opens the story's page; no fig for those)
]
if __name__ == "__main__": ... for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())) ; json.dump(meta, open("art_meta_NN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, prefix `sNN_` with the STORY number (s01_ ... s25_), letters/digits/underscores, unique. `part` + `para` = the Russian paragraph ([n] as printed by `python3 show.py <part>`, section marks not counted) where the scene begins. Pictures in story order, strictly increasing in (part, para). EVERY story of yours gets one opener at para=1 with art_part=True (its picture, shown full width at the top of the story's first page), plus the extra pictures: the number is given in your task per story. Every extra picture has fig={caption, caption_ru} (all of them are PDF figures, placed in the text after paragraph para-1; spread them evenly through the story, at scenes of the story, not clustered; the opener scene is the story's first image: the extras come from LATER scenes; para must be >= 3 for extras).
2. The SVGs art/<name>.svg, validated with `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png; then LOOK at the PNG with the Read tool and fix defects (figures floating off the floor, overlapping, wrong scale, empty picture). Check every picture at least once.

## What to draw
- Turgenev's Russia of the 1840s, the Orel/Tula/Kaluga country: birch groves, ravines, fields of rye and buckwheat, the river Bezhin meadow with its night fire and the horse herd, peasant izbas with thatch, the manor with columns, the tarantass, the troika, the smoky hut, the mill pond and the mill, the village inn, a horse fair, the church, the snipe-shooting marsh, the hunting dog and the gun. The Sportsman is the narrator: a gentleman with a gun, game bag and a dog.
- This is a classic: important dramatic scenes may be drawn directly, restrained and in the flat house style (not gory, nothing gratuitous): do not leave out the key dramatic scenes for caution (for example the boys round the night fire; Yakov singing at the inn; Chertop-hanov and his horse; Lukerya in her hut; the death scenes). Show a death from a respectful distance, with posture and light, no blood or wounds.
- Draw the story's actual objects and moments (read it first: at least skim the whole story, with the English if useful). Vary composition and palette: wide landscapes with small figures, interiors with lamp/stove glow, a close object study. Time of day/season/weather follow the text (sky gradients, glow, fx).
- Faces small and simple, as in the models. No text or letters in the pictures.

## Rules
- Do not edit any file except your own make_art_NN.py, art_meta_NN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py. Other people draw at the same time: never run other groups' scripts, never run render.py or make_art.py, never touch other files in this folder. Do not run git. Do not create other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
