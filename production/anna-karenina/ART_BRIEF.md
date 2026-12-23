# Illustrations for Anna Karenina (Tolstoy): brief for the picture makers

Each of you draws the pictures for ONE Part of the novel (keys part.chapter, like "1.XIV"; your part number is N). House style: flat-colour vector scenes in SVG, 1600x900, drawn by Python code with the helper library artlib.py in this folder (people, rooms, trees, skies, horses, lamps, glow, rain...), warm and painterly in palette, slightly stylised, NO text or letters in the pictures. Models: ../resurrection/make_art_r01.py (local helpers for the cast, the ITEMS list, the runner at the bottom; read the top 120 lines and 2-3 scenes), ../resurrection/ART_BRIEF.md, ../a-gentle-creature/make_art.py. Read artlib.py (function list). The text: `python3 show_ru.py 1.XIV 1.XV` prints the Russian chapters with 1-based paragraph numbers [n]; English (Garnett) is in raw/en_paras_fixed.json (or `python3 show.py <chapter>` shows both). Read (at least skim) all your chapters before choosing scenes.

## Deliverables (files in this folder, production/anna-karenina/)
1. `make_art_pN.py` that, run as `python3 make_art_pN.py`, writes art/<name>.svg for all your pictures and `art_meta_pN.json`. Same structure as the Resurrection models:
```python
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
def scene_fn(): ... return body_svg_string      # the runner applies artlib.svg(body)
ITEMS = [  # in story order
  dict(name="p3_mowing", fn=scene_fn, part="3.IV", para=1, alt="one plain sentence describing the picture for a blind reader (max 170 chars)",
       fig={"caption": "short English caption (max 6 words)", "caption_ru": "короткая подпись (до 6 слов)"},   # every picture is a PDF illustration, except the part opener
       art_part=False),   # True ONLY for the picture that opens the Part (first chapter N.I): it goes on top of that part's page; its fig is None
]
if __name__ == "__main__": for each item: artlib._ids[0] = 0; write art/<name>.svg = svg(fn()); write art_meta_pN.json = list of {name, part, para, alt, fig, art_part}
```
   Names: lower-case, "pN_" prefix, letters/digits/underscores, unique. `part` + `para` = Russian paragraph (1-based as printed by show_ru.py) where the scene begins (picture placed just before it); strictly increasing in (chapter, para); the opener uses part "N.I" and para 1 (in Part 1 the first paragraph is the epigraph: use para 2).
2. Check XML validity with `python3 chk.py`, and LOOK at each picture: `../pipeline/.venv/bin/python render1.py <name> [<name>...]` renders art/png/<name>.png, then open the PNG with the Read tool and fix defects (figures floating, overlap, wrong scale, empty picture). If Chrome exits with an error while other agents run it, wait 20 s and retry (up to 5 times).

## How many, and which
Number of pictures for your part (INCLUDING the opener): P1 12, P2 13, P3 13, P4 9, P5 12, P6 13, P7 11, P8 6. Spread evenly through the part's chapters (about one per 4,000 words of English). Each picture shows a place or an event from the text with Tolstoy's actual objects (Moscow house, skating rink, snowy trains, Petersburg drawing rooms, race course, hayfield and mowers, hunting marsh, winter fields, Vronsky's villa, the railway). Suggested key scenes (choose by reading; you may pick others):
- P1: Oblonsky's study and the leather sofa (opener); skating rink; restaurant Oblonsky and Levin; Levin and Kitty with the chalk table; the Moscow station with the arriving train and the watchman's accident only suggested from far (a small crowd, a covered shape far off, no detail); Anna at Dolly's; the ball (black dress, lilac Kitty); the snowstorm night train and Vronsky on the platform; Karenin meeting Anna.
- P2: Kitty's consultation, Vronsky's regiment camp, Anna and Karenin in Petersburg, Levin in the village with the cows, Levin and his brother Koznyshev, the Princess Betsy's salon, the race course (Frou-Frou: show the race running or the crowd, NOT the horse's broken back), Anna telling Karenin at the carriage.
- P3: Levin mowing with the peasants, Levin at the bees, Dolly in the country with her children (covered boat/bathing), Levin visits her, the Kitty carriage on the road, the hay, the thunderstorm, Anna/Seryozha birthday morning visit in Petersburg.
- P4: Karenin's study, the Karenins' house, Anna's illness: the sick-room with candle and doctors' chairs, Vronsky and Karenin, the prince in Moscow, Levin and Kitty at the church (wedding scene), the departure.
- P5: Moscow/Italy: Vronsky and Anna in Italy, the painter Mikhailov, Nikolai's death (only through the room: the iron bed, window, candle, the cross), Levin and Kitty, Dolly with the children, Seryozha's visit.
- P6: the hunting trip, the marsh with dogs and Veslovsky, Anna in the country house, Dolly visits Anna at Vozdvizhenskoe, the English hospital/parks, the haymaking, the Kitty/Dolly dinner, the Oblonsky country.
- P7: Moscow opera, Anna's drawing-room, Levin's and Kitty's Moscow house, Kitty's confinement night (lamp, corridor, closed door only), Anna's last day: the telegram, the carriage, the station platform at dusk (Obiralovka/Nizhegorod station: the coming train, the red reticule on the platform edge, signal lights, Anna in black seen small and from behind; her death is NOT drawn, no body, no tracks with blood: the picture shows only the empty platform and the oncoming lights, a single lantern).
- P8: the church / Koznyshev at the station with volunteers going to Serbia, Levin's summer with the peasants, the stormy rain scene with Kitty and the child under the tree (thunder), the night sky starry (Levin's faith).
The key dramatic scenes may be drawn, restrained, flat house style, nothing gratuitous.
- People: faces small and simple as in the models. Cast (same look everywhere): Anna: tall, dark curly hair, dark eyes, full figure, in black velvet at the ball, later light dresses or dark travelling clothes; Vronsky: dark short hair, thick neck, small moustache, officer's tunic, later civil dress; Karenin: tall, stooped, thin, large ears, black frock coat, grey cheeks; Levin: big, brown beard, rough build, brown or grey country coat, peasant shirt when mowing; Kitty: young, fair-brown hair, bright, pink or lilac dresses; Stiva Oblonsky: handsome, ruddy, sidewhiskers, well fed; Dolly: tired, kind, brown hair; Koznyshev: tall, stout, bald; the old Prince Shcherbatsky: white whiskers; Seryozha: boy of 8 in a sailor-like blouse.
- Tact: no gore, no nudity, no gratuitous violence; sad moments through objects and distance. Vary composition (wide landscapes with tiny figures, interiors with lamp glow, close object studies) and palette.
- Every picture must have a different composition from the others in your set.

## Rules
- Edit no file except your own make_art_pN.py, art_meta_pN.json, art/<your names>.svg and art/png/<your names>.png. Do not edit artlib.py. Never run other people's scripts, render.py or make_art*.py of other parts. Need a helper? define it in your own file.
- No text/letters drawn in the pictures. No git, no network, no other files.
- Final reply (max 8 lines): how many pictures, the list "name part para", anything weak.
