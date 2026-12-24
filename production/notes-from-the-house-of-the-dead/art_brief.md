# Notes from the House of the Dead: brief for the illustrators (17 blocks, one per translation block; same style as the other books of the project)

Book folder: production/notes-from-the-house-of-the-dead (work only here; write only your own files; no git; never pkill/killall; Python ../pipeline/.venv/bin/python;
temporary PNGs only in your own new folder <tmp> (NN = your block number as two digits)).
Read first: artlib.py (helpers: svg, rect, circ, ell, path, line, g, vgrad, glow, man, woman, child, tree, house, horse, hill, candle, table, window, wall...), dead_common.py (THE CAST and common places:
goryanchikov(), akim(), petrov(), sirotkin(), gazin(), isai(), aley(), orlov(), baklushin(), skuratov(), major(), officer(), sergeant(), doctor(), pole(), tatar(), soldier() with musket, nastasya(), peasant(),
peasantwoman(), lad(); convict() for any other convict (grey jacket, leg-irons: pass chained=False inside the hospital bed etc.); places: snow_ground, sky_winter, palisade, gate, barrack_wall, plank_bed,
barrack_beds, tallow, stove, window_barred, snowfall), and for the level of work ../cathedral-folk/art_1.py and ../cathedral-folk/art_1h.py (read-only; do not copy the cast). Flat-colour 1600x900 pictures, soft
gradients, a vignette (svg() adds it), no text in the pictures. The same person looks the same everywhere: use the cast functions; do not redraw the characters. You may add small helpers in your own module
(prefix their names with b<N>_ to avoid clashes; if you need a help that belongs in dead_common.py, define it in your own module instead: do not edit dead_common.py).

## What to draw
Block N: the Russian text of the block is printed by  ../pipeline/.venv/bin/python show_block.py N ; the English is tr/<file>.txt (blocks.json gives the file; the paragraph numbers are those of the Russian = lines of the English).
Read the whole block. A SCENE is a change of place, time, or a clearly new episode of the story. Draw one picture per scene, 1 scene per 2-4 minutes of audio: the block is about T minutes (150 spoken words a minute;
T and the target number of scenes S are given in your task); aim at S scenes, evenly spread (never more than about 4 minutes = 600 English words between two pictures, and never one picture for a whole
long chapter). Every chapter start inside the block starts a scene. The convict prison is a closed world, so use its places and its times fully: the gate and the palisade in winter, the yard and the snowdrifts, the
barrack at night under tallow candles, the plank-beds, the kitchen, the bath-house, the workshops, the river bank and the work parties, the fortress ramparts, the hospital ward, the market and the holiday fair,
the theatre in the barrack, the guard-house, the town seen from the fortress, the steppe, the Irtysh in spring, the forge, the kiln, the Christmas feast. Each picture shows what the scene is about: people in
action, the place, a telling object (a pair of leg-irons, a kalach on a plank, a samovar of tea, a book, the knife). Vary the shots (wide, medium, close detail), the times of day, the weather, the colours.
Each scene is tied to the RUSSIAN paragraph where it starts: (chapter key like "I.7", 1-based paragraph number as show_block.py prints it).

## PEOPLE / NO-PEOPLE (the user's rule)
Pictures with NO people at all (landscape, yard, empty barrack, a building, an object, a night sky over the palisade) will be drawn by a Haiku helper from your written specification; pictures with people you
draw yourself (you are the Sonnet-level artist). Aim for about a quarter of the scenes without people (at least 3), the rest with people.
STEP 1 (do this FIRST, within your first few minutes): write plan_N.json: a list of ALL scenes of your block in order:
 {"part": "I.7", "paragraph": 12, "name": "607_bath_cart", "func": "bath_cart", "people": false, "desc": "...", "minutes": 3.2}
 name = "<block N><two-digit running number>_<short_english_slug>" e.g. block 4: 401_..., block 17: 1701_... (picture file name, unique across the book); func = the Python function name (a valid identifier, unique);
 for a no-people scene `desc` is a detailed, drawable specification for the Haiku helper: place, time of day, weather, light, the objects and their positions, the colours and mood, anything from the text
 (3-6 sentences; the helper does NOT read the book), and the helper writes  def <func>(): ...  returning the SVG body string (see "Contract"). For a people scene `desc` is a one-line note.
STEP 2: start a Haiku helper: call the Agent tool with model "haiku" (a plain general-purpose agent), giving it the exact task: read artlib.py and dead_common.py and ../cathedral-folk/art_1h.py (as the model of a
 no-people module), read your plan_N.json, and write art_Nh.py in the book folder with  from dead_common import *  and one function per no-people scene of your plan (name = func, returns the svg body string,
 coordinates 0..1600 x 0..900, no people at all, no text), importable without side effects, and look at them with artprev.py (it needs your art_N.py to exist: so wait to start it until the SCENES_N list of STEP 3
 exists, or tell the helper to preview by a tiny script of its own); never pkill/killall; temp files in your own scratchpad folder. Tell it to report the functions written. Start it as soon as your plan is written
 (run it in the background) and carry on with the people scenes. Spot-check its pictures when it reports (render them and look; ask for a fix, or fix a small fault yourself).
STEP 3: write art_N.py (for block N) with all the people scenes as functions  def <func>(): return <svg body string>  (svg() is NOT called by you: artprev.py/make_art.py wrap it) and the lists the master needs:
   import art_Nh as H    # at the top (inside try/except ImportError: H = None while it does not exist; the final art_N.py must list all scenes)
   SCENES_N = [(part, paragraph, name, function), ...]   in book order (functions of the Haiku module as H.<func>)
   PART_ART_N = {chapter key: picture name}   for every chapter that STARTS in the block (the picture of the chapter opening in the PDF; choose a typical handsome picture of that chapter; each name used once as a chapter picture)
   FIGURES_N = [{"part": "I.7", "after": 12, "art": "<picture name>", "caption": "short English caption", "caption_ru": "короткая подпись по-русски"}, ...]  the key illustrations for the PDF: about one per
              2,000 words of the block, never two in the same few paragraphs; "after" = the paragraph number after which the picture goes.
STEP 4: look at ALL your pictures: ../pipeline/.venv/bin/python artprev.py N <tmp> [names...] writes svg+png (the module is
 art_N.py: `artprev.py 6 ...` imports art_6) -- Read the PNGs and fix what looks wrong (people floating, overlapping, off the picture, wrong scale, blank sky, unreadable composition). Do NOT draw the pictures of other
 blocks. Check that every SVG parses (artprev does).
Quality bar: composed, readable, expressive, characters recognisable, a mood; the palette of a Siberian prison: grey-brown jackets, whitewash, tallow-candle gold, snow blue, dark timber. Content: the book is about
punishment and death, but NO gore: show violence (a flogging, a fight, a death) at a distance, by silhouette, by the aftermath, by the faces of those who watch; hospital scenes quiet; kind faces for the kind people;
the prison is poor and cold but human.

## Final report (very short)
Number of scenes (with and without people), the list of names, plan_N.json written (yes), art_N.py and art_Nh.py written and importable, which pictures you looked at and fixed, what is doubtful. Do not report before
art_N.py is complete (with the Haiku module in place) and every people picture was looked at.
