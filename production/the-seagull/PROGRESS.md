# The Seagull (Чайка), Chekhov, 1896 — progress

Slug `the-seagull`, prefix `The_Seagull`. All local; no audio, no video render, no server, no git.

Source: ru.wikisource.org (FEB / PSS vol. 13), compared with http://az.lib.ru/c/chehow_a_p/text_0120.shtml (cp1251). Raw copies in raw/.
Fixes (clean_source.py, `inline()`): U+0301 stress marks removed, two Latin "c" in "Ну-c, c чего", html entities, `.:` -> `:`. 24 benign differences listed by compare_source.py.

Done: source_clean.json, tr/*.txt (EN translation) + check_tr.py, build_inputs.py (translation_en.json, scenes.json, drama.json, voice scripts EN/RU, voices_gemini*.json),
make_art.py (46 pictures + 2 covers) + render.py, make_book_json.py (book.json), build_pdf_verse.py (play typesetting), build_all.sh (full local chain), run_pipe.py.

Resume: `./build_all.sh` (every step retries; Chrome may fail on a busy machine). Outputs: The_Seagull_A5_reading[_ru].pdf, A4_booklet[_duplex][_ru].pdf,
video_assets/, video_assets_ru/, The_Seagull_EP{1,2}_thumbnail.png, The_Seagull_RU_EP{1,2}_thumbnail.png, The_Seagull_series_card.png.

Episodes: EP1 Acts I-II (~57 min EN), EP2 Acts III-IV (~54 min EN). Voices are Gemini (voices_gemini_en.json / voices_gemini.json), never overwritten.
Not done by design: audio, video, upload, publish.
