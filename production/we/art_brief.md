# We («Мы»): brief for the illustrators (8 blocks, one per translation block; same flat-colour style as the other books of the project)

Book folder: production/we (work only here; write only your own files; no git; never pkill/killall; Python ../pipeline/.venv/bin/python;
temporary PNGs only in your own new folder under <tmp> , e.g. .../scratchpad/art_N/).
Read first: artlib.py (the helpers), we_common.py (THE CAST and the PLACES; its docstring lists every function: d503(), i330(variant), o90(), r13(), s4711(), u_monitor(), benefactor(), second_builder(), doctor(), plapa(), guard(), poet(),
number_man(), number_woman(), old_woman(), crowd(), column(); glass_city(), avenue(), glass_room(), ancient_room(), dock(), cube_square(), auditorium(), gas_bell_room(), operating_hall(), tunnel(), wall_blown_up() ... and the props and effects),
and one finished block of another book for the level of work: ../on-the-eve/art_1.py. 1600x900 pictures (svg() adds a vignette), no text in the pictures (the INTEGRAL's name is the one exception already inside the helper).
The same person looks the same everywhere: use the cast functions; do not redraw the characters. You may add small helpers in your own module (prefix their names with b<N>_ to avoid clashes). If a we_common function has a flaw you need
fixed, do NOT edit we_common.py: write your own variant in your module.

## What to draw
Block N: the Russian is printed by  ../pipeline/.venv/bin/python show_block.py N ; the English translation is tr/<file>.txt (blocks.json gives the file). Read the whole block (in the English).
A SCENE is a change of place, time or situation. One picture per scene, 1 scene per 2-4 minutes of audio: each block is about 45-55 minutes (7,000-8,500 English words at 150 words a minute), so draw 17-20 scenes,
evenly spread (never more than about 4 minutes = 600 words between two pictures; a record of 2,000 words needs at least 3). Each scene is tied to the RUSSIAN paragraph where it starts: (record key like "7", 1-based paragraph number
from show_block.py; the paragraph numbers are identical in the English file lines). The first scene of the block starts at paragraph 1 of its first record; every record start inside the block starts a scene unless it is very short.
Each picture shows what the scene is about: people in action, the place, a telling object (the glass table with the pink ticket, the INTEGRAL on its dock, the red piano of the Ancient House, the Green Wall, the Gas Bell, the Table of Hours,
rows of numbers in the Auditorium, the old woman with her sleeping-sickness eyes, the staircase into the Mephi tunnels...). Vary the shots (wide, medium, a close detail, from behind, from above), the times of day, the light, the colours.
Colour logic of the book: blue-grey and clear glass for the One State's order; pink for O-90; black, yellow, red-orange and violet for I-330 and the Ancient House; green for the wild beyond the Wall; the final chapters turn to dark, fire, wind, birds.

## PEOPLE / NO-PEOPLE (the user's rule)
Pictures with NO people at all (the glass city, an empty avenue, the INTEGRAL on the dock, the Green Wall and the forest, the Ancient House facade, a room with a pink ticket on the table, the Gas Bell, the night city, the wall blown up...) will be drawn by Haiku helpers from your
written specification; pictures with people you draw yourself (you are on Sonnet). Aim for 5-7 no-people scenes per block, the rest with people.
STEP 1 (do this FIRST, within your first few minutes): write plan_N.json: a list of ALL scenes of your block in order:
 {"part": "7", "paragraph": 12, "name": "407_bath_cart", "func": "bath_cart", "people": false, "desc": "...", "minutes": 3.2}
 name = "<block N><two-digit running number>_<short_english_slug>" e.g. block 4: 401_..., 402_..., (picture file name, unique); func = the Python function name (a valid identifier);
 for a no-people scene `desc` is a detailed, drawable specification for the Haiku helper: place, time of day, light, the objects and their positions, the colours and mood, anything from the text
 (3-6 sentences; the helper does NOT read the book; tell it which we_common functions to use as the base), and the helper writes  def <func>(): ...  returning the SVG body string. For a people scene `desc` is a one-line note.
STEP 2: write art_N.py (for block N) with all the people scenes as functions  def <func>(): return <svg body string>  (you do NOT call svg(): artprev.py/make_art.py wrap it) and the lists the master needs:
   try:
       import art_Nh as H     # the Haiku module for the no-people scenes (written later from your plan; it defines every no-people func of your plan)
   except ImportError:
       H = None
   SCENES_N = [(part, paragraph, name, function), ...]   in book order (no-people functions as H.<func>; when H is None use a placeholder function that returns a plain blue rect so the module still imports)
   PART_ART_N = {record key: picture name}   for every record that STARTS in the block (the picture of the record opening in the PDF; choose a typical, handsome picture of that record; each name used once as a record picture)
   FIGURES_N = [{"part": "7", "after": 12, "art": "<picture name>", "caption": "short English caption", "caption_ru": "короткая подпись по-русски"}, ...]  the key illustrations for the PDF: about one per
              2,000 words of the block, never two in the same few paragraphs; "after" = the paragraph number after which the picture goes.
 The module must be importable without side effects.
STEP 3: look at your pictures: ../pipeline/.venv/bin/python artprev.py N <tmp> [names...] writes svg+png of the pictures (the Haiku ones are skipped
 until art_Nh.py exists; headless Chrome is slow on this busy machine and may need retries) -- Read the PNGs and fix what looks wrong (people floating, overlapping, off the picture, wrong scale, wrong colour, blank sky, unreadable composition).
 Do NOT draw the pictures of other blocks. Quality bar: like the best pictures of On the Eve / A Nest of Gentlefolk: composed, readable, expressive, recognisable characters, a mood.
Content: no gore; show violence (the Operation, a killing, the Gas Bell, the Benefactor's executions) at a distance, by silhouette, by aftermath, never explicit; the lobotomy-like Operation is shown by the hall, the white gowns, the sleeping calm. No nudity: bodies are always clothed (unifs, gowns).

## Contract for the Haiku module (what the editor will give the helper)
 art_Nh.py:  from we_common import *  ;  def <func>(): return "<svg body>"  using artlib and we_common helpers, coordinates 0..1600 x 0..900 (W, H constants). No people at all in these functions.

## Final report (short)
Number of scenes (with and without people), the list of names, plan_N.json written (yes), art_N.py written and importable (say whether the Haiku import was available), which pictures you checked by eye and fixed, what is doubtful.
Do not report before art_N.py is complete and every people picture was looked at.
