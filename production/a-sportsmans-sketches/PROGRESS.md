# A Sportsman's Sketches (Записки охотника, Turgenev): progress notes
Slug a-sportsmans-sketches, prefix A_Sportsmans_Sketches. Site-only package (no voice scripts, no video assets, no thumbnails, no chain_ru.sh). Nothing committed/published.
Sources: RU = ru.wikisource (25 stories, base) cross-checked word by word against az.lib.ru text_0080 (tools/parse_ws.py, parse_ru.py, cmp_ru.py, build_ru.py; 66 fixes in source_fixes.json, full difference list raw/ru_diff_report.json). EN = Constance Garnett, Gutenberg #8597 (vol 1, stories I-XIV) and #8744 (vol 2, XV-XXV). All 25 stories exist in both.
Done: source_clean.json (105,032 RU words), raw/en_paras.json (Garnett, parsed).
Next: tools/align (sentence DP) -> translation_en.json/alignment.json; second readers; book.json; art (6 groups, ART_BRIEF.md); covers; PDFs.
Done (all local): source_clean.json (RU 105k words, 25 stories), translation_en.json (Garnett, ~141k words, 1:1 paragraphs), alignment.json, differences.json (613 entries), alignment_notes.md, book.json, art/ (58 pictures + 2 covers, svg+png), PDFs: A5 reading EN/RU (499/484 pages), A4 booklet + duplex EN/RU.
Rebuild: python3 make_book_json.py; ../pipeline/.venv/bin/python run_pipe.py build_pdf.py; BOOK_LANG=ru ... same; ../pipeline/make_booklet.py (plain, and --fold for duplex).
Known: the book source_note says the 66 source corrections are "listed in the editorial notes of this edition": they are in source_fixes.json / alignment_notes.md, not in the PDF (reword before publishing if wanted).
Nothing committed or published. No shared pipeline file edited.
