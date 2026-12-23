# Father Sergius (Tolstoy, written 1890-98, first printed 1911): progress notes (resume here)
Slug father-sergius, prefix Father_Sergius. Public domain (Tolstoy d. 1910).
Source: ru.wikisource.org «Отец Сергий (Толстой)» (= Собр. соч. в 22 т., т.12, 1978-85) -> raw/wikisource_sergius.wiki; compared with az.lib.ru text_0245 (raw/az_lib_ru_sergius.html; has its own scan errors, wikisource is better).
8 chapters I-VIII as published; section dashes inside chapters = "§ ⁂".
Fixes (7, in clean_source.py FIXES): III «в чем: бы»->«в чем бы»; III «но замечать»->«не замечать»; V «ни колена»->«на колена»; V «божки»->«божий»; VII «летали а хлопались»->«летали, хлопались»; VIII «dit être»->«doit être».
Left as is (doubtful): VIII «тот час же» (az: «тотчас»); the wiki version lacks "…" after «протягивая руку» (az has it).
## Status
- [x] raw, clean_source.py, compare_source.py -> source_clean.json (13769 RU words)
V: paragraphs 53+54 («…тот отец, который / накладывал…») merged: broken sentence in wikisource, one paragraph in az.
- [x] tr/01_I-II, 02_III-IV, 03_V, 04_VI, 05_VII, 06_VIII (EN translation, own, paragraph for paragraph; French lines are given in English)
- [x] build_inputs.py -> translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json (EN 17160 words, ~114 min at 150 wpm: two episodes I-V / VI-VIII)
- [x] make_art.py (47 pictures + 2 covers), render.py, make_book_json.py (book.json with 2 episodes: I-V, VI-VIII), build_all.sh, run_pipe.py
- [ ] ./build_all.sh run: PDFs EN/RU (A5, A4 plain+duplex), video_assets(+_ru), episode thumbs, series card; then checks (counts, contact sheet via sheet.py, PDF pages)
Run everything: ./build_all.sh (log elsewhere); if Chrome fails (exit 2) just run again.
Speaker keys: see SPK in build_inputs.py. Sergei Dmitrich (V, as published; Kasatsky is Stepan) kept as published.
- build_all.sh ran to ALL DONE: PDFs EN/RU (A5, A4 plain+duplex), video_assets(+_ru), EP thumbs EN/RU, series card+square. Checked contact sheet and PDF pages.
