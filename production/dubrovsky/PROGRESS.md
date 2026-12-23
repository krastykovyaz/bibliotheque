# Dubrovsky (Pushkin, 1832-33, unfinished, publ. 1841): progress notes (resume here)
Slug dubrovsky, prefix Dubrovsky. Source: ru.wikisource.org "Дубровский (Пушкин)/Глава I..XIX" (Blagoy et al., 1959-62, via rvb.ru; modern spelling), compared with lib.ru/LITRA/PUSHKIN/dubrowskij.txt (older spelling, Kolesnikov CD).
Two volumes: Том первый = chapters I-VIII, Том второй = IX-XIX (continuous numbering as published). Volume headings are "§ " lines at the start of I and IX.
Status: see bottom.

## Done
- clean_source.py -> source_clean.json (19 chapters, 21,274 RU words incl. headings). No fixes needed: Wikisource and lib.ru agree word for word apart from old/new spelling and lib.ru's own scan slips (compare_source.py).
- tr/*.txt (9 files) = English translation; build_inputs.py -> translation_en.json, scenes.json (66), voice scripts EN/RU (927 rows each), voices_gemini*.json (never overwritten). cuts.json = manual speaker cuts for Russian paragraphs.
- make_art.py (66 scenes + covers), make_book_json.py, render.py, chk.py, sheet.py, run_pipe.py, build_all.sh (copied/adapted from the-garnet-bracelet).
- Episodes: I-V, VI-XI, XII-XIX.
## To run
sh build_all.sh (retries each step). Rendering PNGs is slow on a busy machine (render.py skips PNGs that are already fresh).
- ALL DONE ran: PDFs, booklets, video_assets(_ru), episode thumbs, series card.
