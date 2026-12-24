# The Frigate Pallada (Goncharov): brief for the illustrators (5 blocks, one per translation block; same style as the other books of the project)

Book folder: production/the-frigate-pallada (work only here; write only your own files; no git; never pkill/killall; Python ../pipeline/.venv/bin/python;
temporary PNGs only in your own new folder under <tmp> , e.g. .../the-frigate-pallada/art_NN/).
Read first: artlib.py (helpers: svg, rect, circ, ell, path, line, g, vgrad, glow, man, woman, child, tree, house, hill, horse, rain ...; NOTE path(d, fill, stroke, width, e) : pass opacity as e=op(.5)),
fp_common.py (THE CAST and places: goncharov(), unkovsky(), officer(), baron(), ded(), sailor(), faddeev(), englishman(), englishwoman(), portuguese(); sky_day/sky_dusk/sky_night, cloud, sun, moon, sea, frigate,
distant_ship, deck, cabin, lantern, lighthouse, rocks, quay_houses). Reference of finished work: ../cathedral-folk/art_1.py and ../cathedral-folk/leskov_common.py.
Flat-colour 1600x900 pictures, soft gradients, a vignette (svg() adds it), no text in the pictures. The same person looks the same everywhere: use the cast functions; do not redraw the characters (you may pass
colour arguments, e.g. goncharov(kind="white") for the tropics). Add small helpers in your own module (prefix their names with b<N>_ to avoid clashes).

## What to draw
Block N: the Russian text of the block is printed by  ../pipeline/.venv/bin/python show_block.py N  (read ALL of it; paragraph numbers are those of the printout); the episode is 41-55 minutes of audio (about 150 spoken
English words a minute). A SCENE is a change of place, time or subject of the story. Draw one picture per scene, 1 scene per 2-4 minutes of audio (never more than about 600 Russian words = 4 minutes between two
pictures, and never a gap of one picture for a long stretch). Goncharov's letters change place and mood often: use it (the farewell, the frigate at Kronstadt, the wardroom, the gulf, the rolling cabin, Sound and Kronborg,
the North Sea, a wreck at sea, the Channel, London street / Wellington's funeral / the Crystal-type exhibitions, the English at table, the old hulk Kemperdown, Portsmouth, Spithead at Christmas, the Biscay storm,
the first sight of Madeira, Funchal, the consul's dinner, the mountain ride in a palanquin...). Each picture shows what the scene is about: people in action, the place, a telling object. Vary shots (wide, medium, close detail),
times of day, weather, colours. Each scene is tied to the RUSSIAN paragraph where it starts: (key "I" or "II", 1-based paragraph number from show_block.py). The first scene of the block starts at the block's first paragraph.

## PEOPLE / NO-PEOPLE (the user's rule)
Pictures with NO people at all (sea, sky, ship alone, harbour, town view, empty room, object) are drawn by Haiku helpers from your written specification; pictures with people you draw yourself (you are on Sonnet).
Aim for 5-7 no-people scenes per block, the rest with people (the cast, sailors in numbers, Englishmen).
STEP 1 (do this FIRST, within your first few minutes): write plan_N.json: a list of ALL scenes of your block in order:
 {"part": "I", "paragraph": 12, "name": "107_london_street", "func": "london_street", "people": false, "desc": "...", "minutes": 3.2}
 name = "<block N><two-digit running number>_<short_english_slug>" e.g. block 4: 401_..., unique picture file name; func = Python function name (valid identifier, unique);
 for a no-people scene `desc` is a detailed, drawable specification for the Haiku helper: place, time of day, weather, light, objects and their positions, colours and mood, anything from the text
 (3-6 sentences; the helper does NOT read the book; it will import fp_common and artlib helpers), and the helper writes  def <func>(): ...  returning the SVG body string. For a people scene `desc` is a one-line note.
 Report to the editor as soon as plan_N.json is written? NO: just keep working; the editor reads plan_N.json from disk.
STEP 2: write art_N.py (block N) with all the people scenes as functions  def <func>(): return <svg body string>  (not wrapped in svg(): artprev.py/make_art.py wrap it) and the lists the master needs:
   try:
       import art_Nh as H     # the Haiku module for the no-people scenes (written later by the editor from your plan; defines every no-people func of your plan)
   except ImportError:
       H = None
   SCENES_N = [(part, paragraph, name, function), ...]   in book order; no-people functions as H.<func> (when H is None put a placeholder lambda: ... that raises, e.g. `getattr(H, "f", None)` is fine)
   PART_ART_N = {chapter key: picture name}   for every chapter that STARTS in the block (blocks 1 and 4 only: "I" / "II": a typical handsome picture of the chapter; used as the chapter opening picture in the PDF)
   FIGURES_N = [{"part": "I", "after": 12, "art": "<picture name>", "caption": "short English caption", "caption_ru": "короткая подпись по-русски"}, ...]  the key illustrations for the PDF: about one per
              2,000 Russian words of the block (3-4 per block), never two within a few paragraphs; "after" = the paragraph number after which the picture goes (a paragraph number of the block).
 The module must be importable without side effects.
STEP 3: look at your pictures: ../pipeline/.venv/bin/python artprev.py N <tmp> [names...] writes svg+png of the pictures (Haiku ones are skipped
 until art_Nh.py exists). Read the PNGs and fix what looks wrong (people floating, overlapping, off the picture, wrong scale, blank sky, unreadable composition). Do NOT draw pictures of other blocks.
Quality bar: like the best pictures of On the Eve / A Nest of Gentlefolk / Cathedral Folk: composed, readable, expressive, characters recognisable, a mood. Content: no gore; show violence or death (a man overboard, cholera,
a wreck) at a distance, by silhouette, by aftermath; kind faces; respectful.

## Contract for the Haiku module
 art_Nh.py:  from fp_common import *  ;  def <func>(): return "<svg body>"  using artlib / fp_common helpers, coordinates 0..1600 x 0..900 (W, H constants). No people at all in these functions.

## Final report (short)
Number of scenes (with and without people), list of names, plan_N.json written (yes), art_N.py written and importable (say whether the Haiku import was available), which pictures you looked at and fixed,
what is doubtful. Do not report before art_N.py is complete and every people picture was looked at.
