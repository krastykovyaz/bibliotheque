# The Shot (Выстрел), Pushkin 1830 - slug the-shot, prefix The_Shot

Stand-alone edition (the Belkin folder was not touched or copied). Status: all LOCAL build steps done; no audio, video, upload or publishing was run.

## Source
- ru.wikisource.org «Повести покойного Ивана Петровича Белкина (Пушкин)/Выстрел» (raw/wikisource.wiki), compared token by token with az.lib.ru text_0422 (raw/az_belkin.html, cp1251).
- Differences, none fixed (all benign): az footnote numbers and roman numerals; wiki «т. е.» vs az «то есть»; «воскресенье» vs az «воскресение»; az «э теристов» (stray space, scan fault in az; wiki is right).
- FIXES in clean_source.py: none needed. Epigraph lines carry "§ " in source_clean.json / translation_en.json (PDF layout: small centred line); build_inputs.py drops the mark for the voice scripts.
- 3642 Russian words (not 5500), 61 paragraphs: part I 32 (4 epigraph lines + 28 of text), part II 29.

## Files / how to rebuild
./build_all.sh  (clean_source, build_inputs, make_art, make_book_json, render, PDFs EN+RU, booklets, video assets EN+RU, thumbnails).
- tr/shot.txt: the English translation (own; marks |S| Silvio |C| Count |W| Countess |N| narrator, @name = picture/scene start).
- build_inputs.py: writes translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json ONLY if missing (hand-set tables are never overwritten). CUTS = Russian speaker cuts (text only sliced, never changed).
- Voices: NARRATOR Charon, SILVIO Algenib, COUNT Orus, COUNTESS Leda (voices_gemini.json = voices_gemini_en.json).
- make_art.py -> art/*.svg (15 scene pictures + cover, cover_ru); render.py -> art/png; make_book_json.py -> book.json.
- run_pipe.py: retries headless Chrome (exit code 2 / hangs).

## Left for later (not done on purpose)
run_book.py stages check/audio/video/package/deliver; English voice via Gemini; upload/publish.
