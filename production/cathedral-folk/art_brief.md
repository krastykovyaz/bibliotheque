# Cathedral Folk: brief for the illustrators (13 blocks, one per translation block; same style as the other books of the project)

Book folder: production/cathedral-folk (work only here; write only your own files; no git; never pkill/killall; Python ../pipeline/.venv/bin/python;
temporary PNGs only in your own new folder under <tmp> , e.g. .../scratchpad/art_NN/).
Read first: artlib.py (the helpers: svg, rect, circ, ell, path, line, g, vgrad, glow, man, woman, child, tree, house, horse, ...), leskov_common.py (THE CAST: tuberozov(), zakhary(), akhilla(), natalya(),
varnava(), prosvirnya(), dwarf(), marfa(), termosesov(), bornovolokov(), bizyukina(), tuganov(), porokhontsev(), daryanov(), poverdovnya(), pugovkin(), danilka(), peasant..., and the common places and skies),
and one finished block of another book for the level of work: ../on-the-eve/art_1.py and ../on-the-eve/eve_common.py. Flat-colour 1600x900 pictures, soft gradients, a vignette (svg() adds it), no text in the pictures.
The same person looks the same everywhere: use the cast functions; do not redraw the characters. You may add small helpers in your own module (prefix their names with b<N>_ to avoid clashes).

## What to draw
Block N: the Russian text of the block is printed by  ../pipeline/.venv/bin/python show_block.py N ; the English is tr/<file>.txt (blocks.json gives the file). Read the whole block.
A SCENE is a change of place or time in the story. Draw one picture per scene, 1 scene per 2-4 minutes of audio: the block is about 55 minutes of audio (about 150 spoken words a minute, 8,000-10,000
words), so draw 16-20 scenes, evenly spread (never more than about 4 minutes = 600 words between two pictures, and never a gap of one picture for a whole chapter of 2,000 words). Leskov's chronicle
changes place often: use it (the cathedral and the clergy quarter by the river, the archpriest's little house, the deacon's hut at the edge of Zarechye, the police captain's house, the bathing river
with its carts, the Plodomasov manor and its dwarfs, the postmistress's ball, the storm in the woods, the bishop's dinner, the cemetery by night...). Each picture shows what the scene is about: people
in action, the place, a telling object. Vary the shots (wide, medium, a close detail), the times of day, the weather, the colours.
Each scene is tied to the RUSSIAN paragraph where it starts: (chapter key like "I.7", 1-based paragraph number from show_block.py). The first scene of the block starts at the first paragraph of the block;
every chapter start inside the block should start a scene (keep the previous picture only for a very short chapter).

## PEOPLE / NO-PEOPLE (the user's rule)
Pictures with NO people at all (landscape, town view, empty interior, an object, a building) will be drawn by Haiku helpers from your written specification; pictures with people you draw yourself
(you are on Sonnet). Aim for 5-7 no-people scenes per block (the river at dawn, the empty cathedral, the manor from the road, the storm over the wood, a cemetery, a desk with the diary...), the rest with people.
STEP 1 (do this FIRST, within your first few minutes): write plan_N.json: a list of ALL scenes of your block in order:
 {"part": "I.7", "paragraph": 12, "name": "407_bath_cart", "func": "bath_cart", "people": false, "desc": "...", "minutes": 3.2}
 name = "<block N><two-digit running number>_<short_english_slug>" e.g. block 4: 401_..., 402_..., block 13: 1301_... (picture file name, unique); func = the Python function name (a valid identifier);
 for a no-people scene `desc` is a detailed, drawable specification for the Haiku helper: place, time of day, weather, light, the objects and their positions, the colours and mood, anything from the text
 (3-6 sentences; the helper does NOT read the book), and the helper writes  def <func>(): ...  returning the SVG body string (see "Contract" below). For a people scene `desc` is a one-line note.
STEP 2: write art_N.py (for block N) with all the people scenes as functions  def <func>(): return <svg body string>  (call svg() is NOT done by you: artprev.py/make_art.py wrap it) and
 the three lists the master needs:
   import art_Nh as H     # at the top: the Haiku module for the no-people scenes (written by the editor from your plan; it will define every no-people func of your plan; until it exists, wrap the import in
                            try/except ImportError: H = None and only list the H functions when H is not None -- the final art_N.py must list them all)
   SCENES_N = [(part, paragraph, name, function), ...]   in book order (functions of H as H.<func>)
   PART_ART_N = {chapter key: picture name}   for every chapter that STARTS in the block (the picture of the chapter opening in the PDF; choose a typical, handsome picture of that chapter; each name used once as a chapter picture)
   FIGURES_N = [{"part": "I.7", "after": 12, "art": "<picture name>", "caption": "short English caption", "caption_ru": "короткая подпись по-русски"}, ...]  the key illustrations for the PDF: about one per
              2,000 words of the block, never two in the same few paragraphs; "after" = the paragraph number after which the picture goes.
 The function names in a people scene must return the svg BODY (string), built like the Eve blocks do (sky/background + cast + props), the module must be importable without side effects.
STEP 3: look at your pictures: ../pipeline/.venv/bin/python artprev.py N <tmp> [names...] writes svg+png of the pictures (the Haiku ones are skipped
 until art_Nh.py exists) -- Read the PNGs and fix what looks wrong (people floating, overlapping, off the picture, wrong scale, a figure the wrong colour, blank sky, unreadable composition). Do NOT draw the
 pictures of other blocks.
Quality bar: like the best pictures of On the Eve / A Nest of Gentlefolk: composed, readable, expressive, characters recognisable, a mood. Content: no gore; show violence (a beating, a death, a fight) at a distance,
by silhouette, by aftermath; church interiors respectful; kind faces for the kind people.

## Contract for the Haiku module (what the editor will give the helper)
 art_Nh.py:  from leskov_common import *  ;  def <func>(): return "<svg body>"  using artlib helpers (rect, circ, ell, path, line, g, vgrad, glow, sky(), grass(), tree(), house(), hill(), window ...),
 coordinates 0..1600 x 0..900 (W, H constants). No people at all in these functions.

## Final report (short)
Number of scenes (with and without people), the list of names, plan_N.json written (yes), art_N.py written and importable (say whether the Haiku import was available), which pictures you checked by eye and fixed,
what is doubtful. Do not report before art_N.py is complete and every people picture was looked at.
