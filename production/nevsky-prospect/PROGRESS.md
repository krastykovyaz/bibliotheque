# Nevsky Prospect (Gogol, 1835): progress notes

Done:
- raw/ (ru.wikisource + az.lib.ru text_0090), clean_source.py + parts_def.json -> source_clean.json (10 parts made for this edition; the story has no sections)
- tr/01_I-II.txt, tr/02_III-V.txt, tr/03_VI-X.txt: the English, paragraph for paragraph (my own translation)
- build_inputs.py -> translation_en.json, scenes.json, voice scripts EN/RU, voices_gemini_en.json, voices_gemini.json (never overwrites hand-set voices)
Order of work: clean_source.py, build_inputs.py, make_art.py, make_book_json.py, render.py, PDFs, booklets, video assets, episode thumbs (build_all.sh does all, with retries)
Episodes: EP1 = parts I-III (45 min), EP2 = IV-X (45 min)

All local steps DONE via ./build_all.sh (log: build.log): 42 pictures + covers EN/RU, book.json (2 episodes), A5 PDFs EN (63 p) / RU (64 p), A4 booklets plain + duplex, video_assets, video_assets_ru, episode thumbnails EN/RU, series card.
Not done by design: audio, video, upload, site publishing (run_book.py stages). Voices: voices_gemini_en.json / voices_gemini.json (hand-editable, never overwritten).
Source: ru.wikisource + az.lib.ru text_0090 (10,997 whitespace words in source_clean.json). Fixes listed in clean_source.py.
Doubtful: «Лунц» corrected to «Кунц» (both copies read Лунц); the story is ~11k Russian words, not 14k.
