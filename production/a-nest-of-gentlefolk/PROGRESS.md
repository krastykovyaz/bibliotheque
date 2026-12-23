# A Nest of Gentlefolk (Turgenev, 1859): progress notes (resume here)
Slug a-nest-of-gentlefolk, prefix A_Nest_of_Gentlefolk. Source: ru.wikisource.org «Дворянское гнездо (Тургенев)» chapters 1-45 + «Эпилог» (raw/w1..w45.html, wE.html), compared word by word with az.lib.ru/t/turgenew_i_s/text_0020.shtml (raw/lib_nest.html; compare_source.py).
Keys: I..XLV chapters and XLVI = Эпилог (the published novel has 45 chapters + epilogue, not 44). Only 2 listed fixes in clean_source.py (Araшины -> Агашины; "любовью..»Повторите»" -> "любовью. «Повторите»"). "Х<омяко>в" (XXXIII) is the author's/ed. spelling and stays in the Russian; the English says Khomyakov.
Done: clean_source.py -> source_clean.json; tr/01..09 (EN translation by nine translators, style_sheet.md, gloss_*.txt, scenes_*.txt, new_speakers_03.txt); speakers.txt; check_tr.py; cuts_1-3.json (where to cut the Russian paragraphs with several speakers; cutinfo.py shows them);
build_inputs.py (translation_en.json, scenes.json, scenes_plan.json, voice scripts EN+RU, voices_gemini*.json (hand-set voices never overwritten), glossary_all.txt); ¦ in a tr line = cut of a long paragraph into several rows so the picture can change inside it (scene `PART PARA.K`);
art: artlib.py, artbase.py (people), art_01..09.py + art_10.py (extra splits) -> make_art.py -> art/*.svg; render.py -> art/png; make_book_json.py (+ episodes_def.py, figures_def.py) -> book.json.
Run: ./build_all.sh (everything local). No audio/video/upload/publish was done.
Pictures shorter than 45 words on screen are dropped by build_inputs (the previous picture stays).

## Build status
All local steps finished (build_all.sh, then rest.sh for video assets and thumbnails). 8 episodes in book.json (I-VII 52 min, VIII-XII 49, XIII-XIX 51, XX-XXVI 52, XXVII-XXXIII 50, XXXIV-XXXVIII 50, XXXIX-XLII 45, XLIII-XLVI 45; 393 min at 150 wpm, EN 59,003 words, RU 46,802 words).
270 pictures (art/*.svg + art/png) + covers EN/RU; 13 figures in the PDF; A5 EN 260 pp (34.6 MB), A5 RU 256 pp (35.4 MB); A4 booklets ~67-68 MB each; thumbnails EN/RU EP1-8 + series card/square.
Doubtful: faces/poses of the flat-colour figures are simple (some floating or odd legs: 01_gedeon_street, 05_night_carriage); "Х<омяко>в" in XXXIII kept as published in the Russian; a few narrator rows keep inscriptions/prayers in quotes (V 1).
