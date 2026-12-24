# Illustration assignment: A Hero of Our Time (Lermontov), audiobook-video pictures

You draw a batch of pictures (flat-colour SVG, 1600x900, the same storybook style as the helper libraries) for a long audio-video: the picture stays on screen for about 3-4 minutes
while the story is read, and the camera pans/zooms over it, so each picture must reward looking: a clear main subject, a layered background, believable props, light that matches
the time of day, details in the corners the camera can move to. Work only inside production/a-hero-of-our-time (no git, no web).
Python for everything: ../pipeline/.venv/bin/python (cd into the book folder first).

## What to read
* art_assign.json: your list of picture names (key = your letter). scene_briefs.json: for each picture, "notes" (the translator's SCENE sentences; a picture can cover several merged scenes: draw the
  first or the most visual one, and put cues of the others in the background if natural), "part", "paragraph" (where the scene starts in the English text translation_en.json / tr/A*.txt),
  "words". For accuracy read the English paragraphs of the scene in tr/A1.txt .. tr/A4.txt (find the "@name" marker) before drawing it. Names tell the place.
* artlib.py (people: man(), woman(), head, horse(), rooms: wall(), window(), table(), lamp(), candle(), rug(), glow(), hill(), tree(), rain(), svg() ...), scenery.py (sky, stars, moon, mountains,
  mist, ground, road, conifer, chinar, cliff, boulders, saklya, aul, wallhouse, fortress, carriage, cart, ox, boat, waves, fire, fence, snow, gallery ...), heroes.py (ONE function per character, the same
  look everywhere: pechorin, maxim, narrator, bela, kazbich, azamat, old_prince, grushnitsky, werner, mary, ligovskaya, vera, vera_husband, vulich, dragoon, yanko, undine, blind_boy, old_woman,
  cossack, soldier, servant), art_example.py (two small worked examples). Read these files first (they are short). You may add your own helper functions in your own module; you may NOT edit
  artlib.py, scenery.py, heroes.py (other painters use them). If a helper you need is missing, write it in your module.
* The existing look: figures are simple flat shapes, feet at (x, y); draw order is far to near; people are about 300-380 px tall at s=1 (scale s to put them nearer/farther).
  Use hats/cloaks (hat=, cloak= parameters), seat= and sit=True, arm= to pose. Mirror with flip=-1 so that people face each other and the main subject.

## Deliverable
A module make_art_<letter>.py (your letter from art_assign.json) with
    PICTURES = {"<name>": function_returning_svg_string, ...}     # every name of your list, exactly
    META = {"<name>": {"alt": "one sentence describing the picture for a screen reader (plain, concrete)", "focus": [[x, y], [x, y], [x, y]], "fx": None}, ...}
where focus = three points of interest as fractions of the picture (x 0-1 left to right, y 0-1 top to bottom) for the camera (a wide establishing look is added automatically): the faces/hands/objects that matter;
fx = "rain" | "snow" | "flicker" (candle, lamp, hearth, fire) | None, only where the scene has that weather/light.
and a main block that writes art/<name>.svg for each (see art_example.py). Validate with  ../pipeline/.venv/bin/python chk.py  (prints nothing when every SVG is well-formed).
Look at your work: ../pipeline/.venv/bin/python render.py name1 name2 ...  renders only those PNGs (art/png/<name>.png; headless Chrome, can fail on the busy machine: just rerun), then
../pipeline/.venv/bin/python contact.py <tmp> name1 name2 ... makes a contact sheet; open the sheet and single PNGs with the Read tool and fix what looks wrong
(figures floating, missing legs, overlaps, wrong light, empty areas). Look at every picture at least once. Do not render everything at once; render in batches of about 8.

## Rules of drawing
* Accuracy to the text first: right place, right people (only those present), time of day, weather, objects the text names. Period: 1830s Caucasus and Russian provincial spa life; costumes by the
  heroes.py descriptions (officers in frock-coats and forage caps, cadets in grey greatcoats, Circassians in cherkeskas with papakhas and burkas, ladies in 1830s dresses, Cossacks in blue).
* Violence with restraint: never draw a blow, a shot being fired, blood, a body falling or a death. For abductions, killings, the duel and the Fatalist's murder draw the place, the people waiting or
  reacting, the moment before or the quiet after (a rider on the ridge, a horse alone, figures at the cliff edge from far away, a hut door with a lantern). Bela's death and Grushnitsky's fall are never shown.
* Variety: don't repeat the same composition. Mix wide landscapes with small figures, medium two-shots, close interiors; vary horizons, light and colour keys (dusk purple, dawn orange, snow grey,
  sulphur-spring green, candle gold, moon blue, storm slate). Use the full 1600x900 frame; foreground silhouettes and framing elements (tree trunks, arches, doorframes, curtains) give depth.
* Keep each SVG under about 250 KB; avoid thousands of tiny elements. Everything must be valid XML (no stray '&' or unescaped text; no text in the pictures at all: no lettering).
* Don't leave a picture as only a background: every scene has its people or the object that the scene is about.
* People: faces are small flat profiles; fine. Don't try photorealism; try good composition, colour and atmosphere.
When done, reply with 5-8 lines: how many pictures, which (if any) you consider weak, which helper functions you added. Don't write other report files.
