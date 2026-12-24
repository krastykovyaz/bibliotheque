# The Duel: brief for the illustrators (each takes a group of chapters and writes ONE module art_NN.py)

Folder: production/the-duel-kuprin (book folder). Python: ../pipeline/.venv/bin/python. Only create/edit YOUR module art_NN.py (and files in YOUR own scratch folder);
no git, no network, never edit other files. Do not run render.py/build scripts of other people.

## What exists
- tr/NN_ROMAN.scenes.txt: one line per scene name: `name | description` (the places, light, people, mood). The scene names of your chapters are the pictures to cover.
- artlib.py + the extra helpers at the end of cast.py (starsky, sofa, bed, room, dusk_sky) (drawing helpers: rect, ell, circ, path, line, g, glow, vgrad, svg, wall, window, table, lamp, candle, samovar, tree, hill, house, horse, rain, man, woman ...), read it first.
- cast.py: THE PEOPLE (romashov, nazansky, shurochka, nikolaev, shulgovich, bek, vetkin, lbov, osadchy, sliva, archakovsky, bobetinsky, peterson, lekh, brem, officer(...), soldier(...), gaynan, khlebnikov, raisa, lady(...), general, soldiers_row ...).
  `from cast import *` brings them and artlib. People are always drawn by these functions so they look the same in every picture; do not redefine them (you may add small props in your module).
- Style model: ../the-double/make_art.py and ../the-double/art/png/*.png (look at 4-6 PNGs with the Read tool): flat-colour figures, painterly skies and light, 1600x900, vignette via svg(body).
  Also ../the-garnet-bracelet/make_art.py (outdoor scenes: sea, cliff, sky functions) for ideas.
- shot.py: `../pipeline/.venv/bin/python shot.py in.svg out.png` renders an SVG to PNG (headless Chrome with retries; if it hangs or errors, just run it again). View the PNG with the Read tool.

## Your module art_NN.py
```
from cast import *
def p_name(): ... return svg(body)        # one function per drawn picture, 1600x900, returns the full SVG text
PIC = {"01a_drill_parade_ground": p01a, ...}     # picture name -> function; the picture name is one of the scene names of your chapters
ALIAS = {"01d_bek_among_officers": "01c_bek_golden_horse", ...}   # scene names that you do not draw separately -> the PIC name that shows them
if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())
```
Every scene name listed in the scenes files of your chapters must be in PIC or ALIAS (check: `../pipeline/.venv/bin/python check_art.py art_NN.py FIRST LAST` with the chapter numbers). While working, write SVGs into YOUR OWN scratch folder
(`python art_NN.py <scratch>/svg`), never into art/ (the build script writes art/ later). Make your scratch folder under <tmp> with a new unique name (e.g. duel_art_NN).

## How many pictures
Scenes change every ~3 minutes in the video; the camera moves across a picture in 3 shots (wide, close, close), so ONE picture can serve two or three consecutive scenes of the same place and light.
Draw a picture for every scene that changes place, time of day or subject; ALIAS the others (same room, same light, same people) to the nearest drawn picture. Target about one drawn picture per 1.7-2 scene names
(for example 21 scene names -> 11-12 pictures). Do not alias scenes that differ in place or time of day. Do not skimp on quality: every picture should be a composed scene (depth, light, 2-6 figures
at a sensible scale, a few props from the description), not a diagram. Leave empty room in the composition for the slow camera moves; people mostly in the lower two thirds.

## Content rules (the user's)
- The same person always looks the same (use cast.py). Period: a provincial Russian garrison town about 1905; dark-green uniforms; low whitewashed houses, poplars, dust, sandy streets, acacias, the officers' Club with a veranda;
  the camp of tents; railway cutting; a mill and a river dam; a Jewish tavern/brothel quarter at night.
- RESTRAINT: no violence, no death, no corpse, no hanging, no blows, no pointed gun, no blood; the duel is never drawn; Khlebnikov's suicide is never drawn (the aftermath only: an empty yard, a closed door, a lantern, a grave mound seen from far).
  A beaten soldier: draw the ranks from a distance, not the blow. Love scenes: quiet silhouettes, an embrace seen from behind or in the dark, a hand on hair; nothing explicit.
- No text in the pictures except what a prop naturally shows (a tiny sign is OK); no logos. Colours: warm dust and green uniforms in daylight, deep blue-violet nights with lamp glow, never garish.
- Moving parts like candle flicker/rain are added later by the pipeline: do not draw falling snow/rain streaks except as light texture.

## Finish
Make sure every picture renders (view all of them once in a contact sheet or one by one; fix anything wrong: figures floating, overlaps, wrong colours, empty pictures).
`../pipeline/.venv/bin/python check_art.py art_NN.py FIRST LAST` must report no missing names. Final report (short): module, chapters, number of drawn pictures, number of aliases, anything doubtful.
