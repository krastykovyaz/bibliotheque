# Illustrations for The Brothers Karamazov (Dostoevsky): brief for the picture makers

Each of you draws the pictures of ONE segment (a run of chapters = "parts", keys like "1.VII", "5.V", "12.XI", "E.II"; the number is the BOOK of the novel (1-12, E = Epilogue), the numeral the chapter; key "0.I" is the author's preface). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly, slightly stylised, no text in the pictures. Models (best first): ../the-idiot/make_art_s01.py and ../the-idiot/make_art_s03.py, ../a-gentle-creature/make_art.py and ../a-common-story/make_art_cs_1.py (read the first 120 lines and 2-3 scenes), ../the-life-of-arseniev/make_art_e03.py. Read artlib.py (function list) and chars.py (the recurring cast of The Brothers Karamazov: USE these functions for the recurring people; any one-off person you may build from artlib man()/woman()/child()).

## What to deliver (files in this folder, production/the-brothers-karamazov/)
1. `make_art_kNN.py` (NN = your segment number, two digits) that, when run as `python3 make_art_kNN.py`, writes art/<name>.svg for all your pictures and writes `art_meta_kNN.json`. Structure:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
def pic_name(): ... return body_svg_string   # artlib.svg(body) is applied by the runner
ITEMS = [  # in story order
  dict(name="k03_station_platform", fn=station_platform, part="1.I", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       focus=[[0.5,0.55],[0.3,0.6],[0.72,0.5]],   # 3 camera targets as fractions of width,height: a wide one first, then two close shots on the points of interest
       fx=None,   # or "flicker" (candle/lamp/stove night interiors), "snow", "rain", "leaves"
       fig=None,  # or {"caption": "short English caption", "caption_ru": "короткая подпись"} if it is a PDF key illustration
       art_part=False),  # True only for the picture that opens a Book of the novel (first chapter of a Book, paragraph 1): it goes on top of that Book's first page
]
if __name__ == "__main__": for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg","w").write(svg(it['fn']())); json.dump(meta, open("art_meta_kNN.json","w"), ensure_ascii=False, indent=1)
```
   Names: lower-case, "kNN_" prefix, letters/digits/underscores only, unique. `part` + `para` = the Russian paragraph (1-based, as printed by `python3 show.py <part>`: section headings are not counted) where the scene begins. Pictures in story order, strictly increasing in (part, para). Your first picture sits at the first chapter of your segment, paragraph 1 (or, if the segment opens a Book of the novel, the opening picture with art_part=True).
2. The SVG files art/<name>.svg, checked: `python3 chk.py` (XML validity) and viewed: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png (use the pipeline venv python for render1.py; it needs Pillow; if Chrome exits with an error wait 20 s and retry), then LOOK at the PNG with the Read tool and fix obvious defects (figures floating off the floor, overlapping, wrong scale, empty picture). Check every picture at least once.

## How many, and where
- Count: given in your task (about one picture per 4,000 Russian words; the Book openers count among them). Read your chapters with `python3 show.py <part>` (long: skim the Russian; the English reading text is in translation_en.json, same paragraph numbers; paragraphs starting with "§" are sub-headings and are not counted) and choose the scenes a reader would remember: places and moments of the story, spread evenly. No picture may cover more than about 5,500 Russian words.
- Each Book of the novel starts with an opener (art_part=True, first chapter of the Book, paragraph 1): a wide picture that sets the Book (Book I the Karamazov house and the town; Book II the monastery and the elder's cell; Book III the lodge and the garden; Book IV the monastery hermitage/Khokhlakov house; Book V the tavern "Metropolis"; Book VI the elder's cell and the visitors; Book VII the monastery night; Book VIII the road to Mokroe and the troika; Book IX the inn at Mokroe; Book X the schoolboys and the snowy square; Book XI Ivan and Smerdyakov; Book XII the court-room; Epilogue the hospital and the funeral at the stone). Your openers are listed in your task.
- Dostoevsky's world: the small provincial town Skotoprigonyevsk of the 1860s-70s (wooden houses, fences, a river, a bridge, the market square, a cathedral), the Karamazov house with its lodge and garden and the bath-house at the back, the monastery with its hermitage, the elder Zosima's cell (icons, lamp, bed, a simple table), the pine and the birches, the Plotnikov shop, Katerina Ivanovna's house, the Khokhlakov house, the Morozova house of Grushenka, the road to Mokroe with a troika at night, the Mokroe inn with its yard and rooms, the court-room with the jury, the boys' snowy square and Ilyusha's poor flat, the stone near the cemetery. Draw the actual objects of the text.
- People: use chars.py; show faces small and simply as in the models. No gore, no nudity. Tragic moments are shown tactfully: the murder of Fyodor Pavlovitch is NOT drawn (draw the lit window in the dark garden, a lantern, the fence, the open door, an empty room, a brass pestle on the path from afar); Smerdyakov's death only as the lodge and a closed door; the Grand Inquisitor: restrained, an old cardinal in a red robe in a stone cell lit by a lamp facing the silent Christ in a plain robe (soft light), no violence, no flames of the auto-da-fe seen close (a crowd and a pyre far off in the street at most); Ivan's devil as a gentleman by the lamp at the table, subtle; the corpse of the elder only as the coffin, candles and monks; Ilyusha's illness and funeral gently (a small coffin with flowers, boys around); the trial as the room, the jury, the speaker at the lectern.
- Time of year/day/weather: follow the text (late summer and early autumn in the first books; frost and snow in Book X and the Epilogue; the dark rainy night at Mokroe; the cold sunlit morning of the funeral); sky gradients, hills, trees from artlib; atmosphere (glow, vignette via svg(), fx).
- Variety: vary compositions (wide street views with tiny figures, interiors with lamp glow, close object studies) and the palette from picture to picture.
- PDF key illustrations: mark with fig={...} about two thirds of your pictures (the best, spread across your segment; caption max 6 words EN and RU; the others are only for later). Every opener (art_part=True) has fig=None.

## Rules
- Do not edit any file except your own make_art_kNN.py, art_meta_kNN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py, chars.py (if you need a new helper, define it inside your own file). Several people draw at the same time: never run the other segments' scripts and never run render.py or make_art.py.
- No text, letters or captions drawn in the pictures (Cyrillic or Latin).
- Do not run git. Do not create other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
