# Sevastopol Sketches (Tolstoy, 1855-56): progress notes (resume here)
Slug sevastopol-sketches, prefix Sevastopol_Sketches. Public domain (Tolstoy d. 1910).
Source: ru.wikisource.org «Севастополь в декабре месяце (Толстой)» (12-vol. Collected Works 1972-76), «Севастополь в мае (Толстой)», «Севастополь в августе 1855 года (Толстой)» (lib.ru text), raw/*.wiki
(via index.php?action=raw), compared word for word with az.lib.ru text_0260 / 0270 / 0280 (raw/lib_*.html, windows-1251) by compare_source.py.
Part keys: "I" = December (unnumbered, one part), "II.1".."II.16" = May, "III.1".."III.27" = August (44 parts, 884 paragraphs, ~36.6k RU words).
Fixes made in clean_source.py (all restore a letter/word, none deletes a word): "Чтo" (Latin o) -> "Что" (I.31); Polish phrase in II.6 "Pójdç ... со tam" -> "Pójdę ... co tam" (ç for ę, Cyrillic с,о for Latin).
Left out: wiki header/notes/categories, the editors' Russian translations of French/Polish/Latin phrases (wiki footnotes), rows of dots between sections (a row after a sentence became "…"). Author's own footnotes
are kept in square brackets (Tolstoy's notes: «Константин», палить, мортира, «Алла», Балзак, «Москва», «Дуванка»).
Wiki vs lib.ru: only lib.ru scan errors and edition variants (наш/ваш ялик, вылущена в/и плече, спустясь/опустясь, всех вас/нас, набрызганном/забрызганном, ведено/велено, ¼/к часа); wiki text kept.

Done: raw/, clean_source.py, compare_source.py, tr/01..06 (six translators, one per group of chapters; style sheet in the scratchpad), build_inputs.py (translation_en.json, scenes.json, meta.json,
voice scripts EN+RU, voices_gemini*.json; Russian cuts per speaker with CUTS), artlib.py/sevlib.py/scenes_a.py/scenes_b.py/covers.py/make_art.py (116 pictures + 2 covers), render.py, make_book_json.py, build_all.sh, run_pipe.py.
Run: ./build_all.sh (everything local; Chrome retries). Hand-set voices in voices_gemini*.json are never overwritten.
Episodes (6, cut at chapter boundaries): I-II.2 | II.3-II.9 | II.10-III.2 | III.3-III.10 | III.11-III.19 | III.20-III.27.
Nothing uploaded or published.

## Status
Final (build_all.sh ran to ALL DONE, build2.log): art 116 pictures + covers EN/RU (art/png), book.json (6 episodes, 23 opening pictures, 4 figures, glossary 36), A5 PDFs EN 189 pp (18 MB) + RU 190 pp (19 MB),
A4 booklets plain + duplex EN + RU (95-96 sheets sides, 40-44 MB), video_assets + video_assets_ru, episode thumbnails EN + RU, series card. series_square.png not made (make_series_square.py needs an argument).
Checks: counts per part match, 1551 EN rows = 1551 RU rows, contact sheets and PDF pages viewed. Obzhogov is only named in the text, never speaks (no voice). Nothing uploaded or published.
