# Spring Torrents (Turgenev, 1872): progress notes (resume here)
Slug spring-torrents, prefix Spring_Torrents. Source: ru.wikisource.org «Вешние воды (Тургенев)» subpages /0 (unnumbered opening, key "0") and /1../44 (chapters I-XLIV), epigraph from the index page; compared word by word with az.lib.ru/t/turgenew_i_s/text_0140.shtml (raw/lib_spring.html, cp1251). Paragraphs/chapter breaks are Wikisource's (az.lib.ru runs dialogue lines together and has a mis-placed XII/XIII break and mis-typed chapter numbers).
Part keys: 0, I..XLIV (45 parts). 40,931 Russian words.
Done: raw/, clean_source.py (homoglyph normalisation of Latin/Cyrillic scan mix + 11 listed fixes) -> source_clean.json; compare_source.py (127 remaining differences, all az.lib.ru scan errors).
Translation: tr/01..08 (8 blocks, checked with check_tr.py: all OK), tr/gloss_*.txt, tr/style_sheet.md. EN 48.8k words (~325 min at 150 wpm).
Rows: build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json never overwritten, glossary_all.txt). Russian rows cut by ru_split + automatic DP cutter (cuts_auto.json) + 61 hand cuts in cuts_manual.json (the CUTS table). 1985 EN rows = 1985 RU rows.
Art: make_art_base.py (people/props), art_1..8.py (one module per block: 160 scenes, 159 pictures), make_art.py (joins them, covers, scenes_plan.json, art_meta.json). render.py makes art/png.
Episodes (book.json, cut at chapter boundaries): 0-X 53.9 min, XI-XX 55.3, XXI-XXVI 55.5, XXVII-XXXII 51.1, XXXIII-XXXVIII 51.0, XXXIX-XLIV 58.2.
To do / done after this line: see "Build status" below.

## Build status (final)
Everything local is done (./build_all.sh; its last steps, RU video assets and episode thumbnails, were run by hand after the script was interrupted by a duplicate start). A5 EN 209 pp (16.8 MB), A5 RU 209 pp (16.6 MB); A4 booklets EN 105/106 sheets-sides (42 MB each), RU (24.8 MB each). Thumbnails EN/RU EP1-6 + series card. video_assets (205 files) and video_assets_ru (46). No audio/video/upload/publish was done.
Doubtful: very short scenes (b5_16_trisette ~0.1 min, b7_16_candelabrum_stairs ~0.2, b2_10_dinner_call, b2_15_gemma_waits ~0.3 min); longest scene 8.7 min (b5_12_practical_talk); no mid-chapter PDF figures (book.json "figures" empty); part "0" = the unnumbered opening; Russian cuts in 33 paragraphs have small (<40 char) mismatches listed by build_inputs.py (MISMATCH lines), 5 CHECK-cut lines are false positives.
