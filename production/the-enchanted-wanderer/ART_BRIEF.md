# Art brief: pictures for The Enchanted Wanderer (Leskov)

Flat-colour, warm 19th-century storybook style (like production/the-garnet-bracelet/make_art.py: read a few of its pictures, e.g. storm_coast, luka_fish, family_council, to see the level; you may read that file).
Each picture is 1600x900 SVG produced by Python code. Use the shared kit:  `from art_common import *`  (read art_common.py and artlib.py first: people, horse, tree, hill, house, sea, boat, rain, glow, vgrad, table, lamp, candle ...; the CAST functions flyagin_young, flyagin_old, count, prince, grusha, gypsy, tatar, khan, evgenia, magnetiser, priest, monk keep the people looking the same in all pictures).
You may add your own helpers (yurt/felt tent, tarantass, whip, steppe, Volga, monastery, icon, ...) in YOUR OWN file only; do not edit art_common.py or artlib.py.

## What to deliver (only these files; do not touch anything else in the folder)
1. `make_art_<CH>.py`  (CH as given in your assignment, e.g. make_art_I-II.py): defines the pictures and writes art/<name>.svg  (`artlib._ids[0] = 0` before each; `open(f"art/{n}.svg","w").write(svg(body))`).
   Name pictures `<chapter number 2 digits><letter>_<slug>`, e.g. `07a_felt_tents`, `07b_nick_and_natasha`. Run it from the book folder with ../pipeline/.venv/bin/python make_art_<CH>.py (works from there; it must run alone, importing only art_common).
2. `art_meta_<CH>.json`: the list of scenes IN STORY ORDER: {"name", "part" (roman numeral), "para" (the paragraph number, 1-based, in which this picture starts), "alt" (one-sentence description for blind readers/alt text), "focus": [[x,y],[x,y],[x,y]] (three points of interest as fractions 0-1 of the picture where the video camera moves to: a wide start, then close shots), "fx": "" or "rain" | "snow" | "flicker" (flicker = candle/fire light; rain, snow where the story has weather), "caption": "short English caption for the printed edition", "caption_ru": "то же по-русски"}.
3. Render and LOOK at your pictures: `../pipeline/.venv/bin/python render.py <prefix>` (prefix of the file names, e.g. 07 ) writes art/png/*.png; open a few PNGs with the image Read tool; fix anything ugly (figures floating, overlapping, wrong colours, nothing drawn). Make a contact sheet in YOUR OWN scratch folder only if useful. Chrome is slow/flaky on this machine: if render.py fails, rerun it.
4. Run `python3 scene_stats.py art_meta_<CH>.json` and fix every warning.

## Scenes: how many and where
- A scene = a change of place or time in the story, tied to the paragraph where it begins. One scene per 2-4 minutes of audio (150 English words = 1 minute): so about every 300-600 English words a new picture. scene_stats.py prints the minutes of every scene: none over 4.5 minutes, none under 1.5.
- Every chapter's FIRST scene starts at paragraph 1 of that chapter.
- Read the English translation of your chapters (tr/0*.txt; the file for your chapters; the lines are paragraphs, numbered from 1 within each "== CHAPTER" in order, #RU lines do not count) and choose the images from what is actually told: the Tatar steppe, the horse, the whip, the Volga, Grusha, the gypsies, the Prince, the monastery... Show what the story shows; the sudden violence in the book (the whipping death of the monk, the Tatar killed in the duel, the whip) is never drawn graphically: show the moment before or after, from a distance, a silhouette, the aftermath (no blood, no wounds, no corpses in view).
- Use the people from the cast kit when they appear; keep Flyagin huge and unmistakable (the giant), young and dark-haired in his coachman years; grey, in black cassock and kolpak, as the old monk in the frame on the Ladoga steamer and in the monastery chapters.
- No text or lettering inside the pictures. No modern things. Keep them calm, beautiful, readable at thumbnail size, with a clear main subject, lit/colour mood to match (dawn, steppe heat, snow, night). Backgrounds with real depth: sky gradient, far hills, middle ground, foreground figures.
- Several shots per picture will be taken by the camera: leave interest at the three focus points.

## Final reply (short)
List of your pictures (name, chapter, paragraph, minutes) and anything doubtful. Do not claim a picture is good unless you have looked at its PNG.
