# The Sealed Angel (Leskov, 1873): progress notes
Slug the-sealed-angel, prefix The_Sealed_Angel. Source: ru.wikisource «Запечатленный ангел (Лесков)» (text of az.lib.ru, 1973 ed.), compared word for word with raw/az.html (compare_source.py); 16 chapters, keys "1".."16". Fixes: «нИвари»->«нивари» (ch. 7), «лОхмот»->«лохмот» (ch. 14).
Own English translation: tr/T1..T4.txt (4 translators + second readers; check_tr.py), build_inputs.py -> translation_en.json, scenes.json, voice scripts EN/RU (done before the scope change), glossary_raw.json. Inline {{@name|note}} marks a picture inside a long paragraph.
Art: make_art_a..d.py + make_art.py -> art/*.svg (64 scenes + cover EN/RU), render.py -> art/png. book.json: make_book_json.py. PDFs: run_pipe.py build_pdf.py (BOOK_LANG=ru for Russian), pipeline/make_booklet.py.
NOT done (scope): video assets, thumbnails, chain_ru.sh, Gemini voicing. voices_gemini*.json exist (default casting, 12 speakers).
