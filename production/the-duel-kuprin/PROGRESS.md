# The Duel (Kuprin, 1905): progress notes (resume here)
Slug the-duel-kuprin, prefix The_Duel_Kuprin. Source: ru.wikisource.org "Поединок (Куприн)/I..XXIII" (raw/ch*.wiki), compared with az.lib.ru/k/kuprin_a_i/text_0150.shtml (raw/az_lib_ru_text_0150.html).
Chapters: Kuprin numbers I-XXII; the report of Staff-Captain Diz is numbered XXIII in both sources and is kept as XXIII (23 parts).
Done: raw/, make_fixes.py -> fixes.json (84 fixes), clean_source.py -> source_clean.json, compare_source.py (190 residual differences = edition variants, kept as Wikisource), style_sheet.md, tr/*.txt + tr/*.scenes.txt (12 sub-translators, all checked by check_tr.py).
To do: build_inputs.py, art (cast.py + art_*.py), make_book_json.py, build_all.sh, PDFs, video assets, thumbnails, checks.
build_inputs.py ok (3027 rows, EN 83.3k words ~556 min, 194 scene names). cast.py, art_brief.md, shot.py, check_art.py written. 9 illustrators (art_01..art_09.py) were cut off by sleep: art_03.py and art_06.py missing, others partial; resume by re-running each with check_art.py.
Art done: art_01..09.py (138 pictures + 56 aliases), make_art.py (covers), PNGs rendered (render.py), contact sheets checked. make_book_json.py -> book.json (149 scenes, 34 figures, 11 episodes). build_all.sh written; running it (log build.log).
Status (final): build_all.sh ALL DONE. A5 EN 335 pp (42 MB), RU 339 pp (43 MB); A4 booklets plain+duplex EN/RU; video_assets + video_assets_ru; 11 episode thumbnails EN and RU + series card. Nothing uploaded, no audio/video made.
