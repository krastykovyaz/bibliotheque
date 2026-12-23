# In the Ravine (Chekhov, 1900): progress notes (resume here)
Slug in-the-ravine, prefix In_the_Ravine. Source: ru.wikisource.org «В овраге (Чехов)» (from FEB, PSS vol. 10), compared with az.lib.ru (raw/az_lib_ru.html).
Chapters I-IX as published. Fixes: "на допил" -> "не допил" (V), two stray stress marks removed. Nothing deleted.
Done: raw/, clean_source.py, compare_source.py, tr/*.txt (EN, 9 chapters), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json).
To do: make_art.py (+ artlib.py), make_book_json.py, render.py, build_all.sh, PDFs, video_assets, episode thumbs, checks.
Run: ./build_all.sh. Hand-set voices in voices_gemini*.json are never overwritten.
Art: make_art.py (41 pictures + covers), make_book_json.py, build_all.sh done; running build_all.sh

## Status (final)
All local steps done via build_all.sh: 41 pictures + 2 covers (art/png), book.json (2 episodes: I-IV about 45 min, V-IX about 57 min), A5 reading PDFs EN (69 p) and RU (66 p), A4 booklets plain+duplex EN/RU, video_assets + video_assets_ru, episode thumbnails EN/RU, series card + square.
Nothing run for audio/video/upload; nothing published; no git. Voice tables voices_gemini_en.json / voices_gemini.json are hand-editable and never overwritten.
Note for YouTube settings: a small child dies (scalding shown only as steam and two shadows in the picture 30_steam_and_shadow); text itself narrates it.
