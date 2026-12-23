# The Enchanted Wanderer (Leskov, 1873): progress notes (resume here)
Slug the-enchanted-wanderer, prefix The_Enchanted_Wanderer. Leskov d. 1895: public domain.
Source: ru.wikisource.org "Очарованный странник (Лесков)/Глава первая..двадцатая" (text of Н.Лесков, Повести. Рассказы, М., 1973) = raw/ch1..20.wiki; compared word for word with az.lib.ru/l/leskow_n_s/text_0029.shtml (raw/az_utf.html, same edition, OCR; its [bracketed] glosses are the editor's, ignored). compare_source.py prints the remaining differences (about 108; all are az OCR errors or real-word variants kept from Wikisource).
Done: clean_source.py (41 listed FIXES, each restores a word) -> source_clean.json (20 chapters I-XX, 1496 paragraphs, 43,270 words); tr/01..05 (EN, 5 blocks, 55,141 words) + tr/cast_*.txt; build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU 1760 rows, voices_gemini*.json: hand-set voices never overwritten); 130 pictures (make_art_*.py, art_meta_*.json) + make_art_cover.py; make_book_json.py (book.json, 7 episodes); render.py; run_pipe.py; build_all.sh.
Tools: check_tr.py (checks tr files), scene_stats.py (scene minutes), show_block.py, STYLE_SHEET.md, ART_BRIEF.md.
Run: ./build_all.sh (everything local). Nothing uploaded or published; no audio/video made.
Episodes (EN words / 150 wpm): I-III 60.5, IV-V 53.0, VI-VIII 47.0, IX-X 39.7, XI-XIII 56.5, XIV-XVII 52.7, XVIII-XX 57.8.
Known: 4 scenes longer than 4.5 min because one paragraph is that long (01g 5.5, 02b 7.0, 07c 8.0, 11a 5.9).
Status: ALL local steps done via build_all.sh (PDFs EN 219 pp / RU 211 pp, A4 booklets plain+duplex, video_assets(+_ru), 7 episode thumbs EN+RU, series card+square). Nothing uploaded or published.
