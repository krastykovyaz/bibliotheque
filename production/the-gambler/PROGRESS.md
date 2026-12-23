# The Gambler (Dostoevsky, 1866): progress notes (resume here)
Slug the-gambler, prefix The_Gambler. Source: ru.wikisource.org «Игрок (Достоевский)/Глава I-XVII» (raw/ch*.wiki; checked there against Собр. соч. в 10 т., 1957), compared word for word with az.lib.ru (raw/az_lib_ru_igrok.html, text_0050; compare_source.py: the remaining differences are az.lib.ru scan errors, ё/е, footnote numbers). Only fix: ten words in chapter XVII with a Latin p (clean_source.py FIXES). The wiki "----" rules (above the footnotes) are not text and were removed.
Done: source_clean.json (17 chapters, 1006 paragraphs, 46,121 RU words), tr/01..07 (EN, translated in blocks by chapter groups; check_tr.py), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json; CUTS = hand-set cuts of the Russian where speakers change inside a paragraph), plan.py (scene plan: scenes_plan.json, art_brief.json), art_1..5.py + gam_lib.py + artlib.py + make_art.py (111 pictures + covers), make_book_json.py, build_all.sh (run_pipe.py retries Chrome).
Run: ./build_all.sh (everything local, no audio/video). Hand-set voices in voices_gemini*.json are never overwritten.
Episodes (book.json "episodes"): 7, cut at chapter boundaries: I-III, IV-VI, VII-IX, X-XI, XII-XIII, XIV-XV, XVI-XVII.
Theme: gambling addiction (set the YouTube audience/age settings accordingly).

## Status (final)
All local steps done via build_all.sh (ALL DONE): 117 scenes / 111 pictures + covers EN/RU, book.json (7 episodes, 26 figures), A5 PDFs EN 213 p / RU 215 p, A4 booklets (plain + duplex, EN and RU), video_assets(+ru), 7 episode thumbnails EN + RU, series card. Nothing uploaded, no audio/video, no git.
