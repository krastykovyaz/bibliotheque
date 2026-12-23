# The Portrait (Gogol, 1842 version): progress notes (resume here)
Slug the-portrait, prefix The_Portrait. Source: ru.wikisource.org "Портрет (Гоголь)" (1842 text, second/final edition, from the 1967 seven-volume Collected Works; two parts, no numbered chapters inside), compared with ilibrary.ru/text/77 (raw/).
Done: raw/, clean_source.py -> source_clean.json (21 scan-error fixes, listed in clean_source.py), compare_source.py, tr/*.txt (EN, all of both parts), marks.py (scene marks into tr/), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json).
To do: make_art.py (49 pictures + covers), make_book_json.py, render.py, build_all.sh, PDFs, video_assets, thumbs, checks.
Run: ./build_all.sh (everything local). Hand-set voices in voices_gemini*.json are never overwritten.
Episodes: 3 (I 1-66, I 67-115, II), cut inside Part I at paragraph 66/67 (the book has no chapter numbers).

## Status (final local build)
- Text, translation (155 paragraphs, 318 voice rows EN=RU), 49 pictures + 2 covers, book.json (3 episodes), A5 PDFs (EN 83 p, RU 84 p), A4 booklets plain/duplex EN+RU, video_assets, video_assets_ru, 3+3 episode thumbnails: done via build_all.sh.
- Not made here: series_card/square (package stage), audio, video.
