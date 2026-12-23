# The Garnet Bracelet (Kuprin, 1911): progress notes (resume here)
Slug the-garnet-bracelet, prefix The_Garnet_Bracelet. Source: ru.wikisource.org "Гранатовый браслет (Куприн)/Глава 1..13" (copy of lib.ru, Избранные сочинения, 1985), compared word for word with lib.ru (raw/lib_ru_garnet.txt).
Done: raw/, clean_source.py -> source_clean.json (epigraph = "§ " line at the start of part I; the 13 chapters I-XIII), tr/*.txt (EN, all 13 chapters), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json).
To do: make_art.py (44 pictures + covers), make_book_json.py, render.py, build_all.sh, PDFs, video_assets, thumbs, checks.
Run: ./build_all.sh (everything local). Hand-set voices in voices_gemini*.json are never overwritten.

## Status (final)
All local steps done via build_all.sh: art 44 scenes + covers, book.json, A5/A4 PDFs EN+RU, video_assets(+ru), episode thumbnails, series card/square. Nothing uploaded or published.
