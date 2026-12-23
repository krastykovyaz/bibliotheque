# Asya (Turgenev, 1858): progress notes (resume here)
Slug asya, prefix Asya. Source: ru.wikisource.org "Ася (Тургенев)" (raw/ws_main.wiki, a copy of turgenev.org.ru), compared word for word with az.lib.ru text_0110 (raw/az_asya.html, cp1251; compare_source.py).
Fixes to the Wikisource text (clean_source.py FIXES): missing "(" in III.1 and VI.17, doubled full stop "любит.." in X, stray stress mark in IX.8 "чт́о", doubled dashes in XIV.24 and XVI.27.
Left as published (both copies agree): IX.28 "— —", IX.49 "Да, хорошо! так же тихо" (no dash), XV.10 "послышался я старушечий голос", XII.19 is a row of dots (kept as one paragraph).
Chapters I-XXII as published; chapter titles (book.json names) are made for this edition.

Done: raw/, clean_source.py -> source_clean.json (22 chapters, 449 paragraphs), tr/*.txt (EN, paragraph for paragraph, speaker marks |X|, picture marks @name),
build_inputs.py (translation_en.json, scenes.json, Asya_voice_script.json + _ru.json, voices_gemini_en.json + voices_gemini.json, never overwrites hand-set voices),
make_art.py (48 pictures + cover EN/RU), render.py (PNGs), make_book_json.py, build_all.sh.
Episodes (book.json "episodes"): EP1 chapters I-VIII, EP2 chapters IX-XXII (about 62 + 53 minutes at 150 wpm, cut at chapter boundaries).
Run: ./build_all.sh (everything local: PDFs EN+RU, A4 booklets plain+duplex, video_assets + video_assets_ru, thumbnails, episode thumbs). Nothing uploaded, no audio, no video.
To do (not here): the pipeline stages check / audio / video / deliver.
