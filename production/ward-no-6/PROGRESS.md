# Ward No. 6 (Chekhov, 1892): progress notes (resume here)
Slug ward-no-6, prefix Ward_No_6. Source: ru.wikisource.org "Палата № 6 (Чехов)/Глава I..XIX" (raw/ch1..19.wiki, via fetch.py), compared with az.lib.ru (raw/az_1892_94.html, anchor 10) by compare_source.py.
Differences found: only ё/е, dots, 12 000/12000, spelling variants (матрацом/матрацем etc.), edition variants (пьют/льют, стройно/странно, ты/вы) and scan errors of az (я кричит, По он); Wikisource kept.
The only fix: chapter XVI "раздражением, — Редкий" -> "раздражением. — Редкий" (clean_source.py FIXES).
Done: clean_source.py -> source_clean.json (19 chapters, 372 paragraphs); tr/*.txt (EN, all 19 chapters); build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json);
make_art.py (+art_base.py, artlib.py): 51 pictures + 2 covers; make_book_json.py (book.json with 3 episodes); build_all.sh runs everything local.
Voices: hand-set tables in voices_gemini*.json are never overwritten by build_inputs.py.
Run: ./build_all.sh. Nothing uploaded, no audio/video made, no git.

## Status (final)
build_all.sh ran clean: 51 pictures + covers, book.json (3 episodes: I-VI, VII-XII, XIII-XIX), A5 PDFs EN 98 / RU 97 pages, A4 booklets (plain+duplex) EN+RU, video_assets(+_ru), episode thumbnails EN+RU, series card and square. Nothing uploaded or published.
