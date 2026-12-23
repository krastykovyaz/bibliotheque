# Anna Karenina (Анна Каренина, Tolstoy, 1875-1877): progress notes
Slug anna-karenina, prefix Anna_Karenina. All local; nothing committed, pushed, uploaded or deployed. Scope (lead): site-only reading package (no voice scripts, speakers, Gemini tables, video assets, intro/outro cards, thumbnails, chain_ru.sh).
Sources: RU = ru.wikisource.org «Анна Каренина (Толстой)» (Nauka 1970 via FEB), raw/ws/<part>.<chapter>.wiki, 239 chapters (34/35/32/23/33/32/31/19); second Russian source az.lib.ru text_0080 (raw/lib_0080.html, raw/lib_chapters.json, diffs raw/cmp_lib_diffs.json). EN = Constance Garnett, Project Gutenberg #1399 (raw/pg1399.txt; year 1901 not in the file, see book.json translation_credit.year_note).
Epigraph "Мне отмщение, и аз воздам" (lib.ru has it; Wikisource chapter pages do not) added as first paragraph of 1.I; EN "Vengeance is mine; I will repay." added by us.
Pipeline (run in this folder): python3 fetch_ru.py (once) -> parse_en.py -> align.py (machine) -> 25 second readers review/reader01..25.json (groups in review/groups.json, brief review/READER_BRIEF.md) + 8 cross-checks against lib.ru review/reader_x1..8.json (brief XCHECK_BRIEF.md) -> apply_review.py -> clean_source.py (applies raw/source_fixes.json) -> apply_review.py (idempotent) -> make_book_json.py (translation_en.json + book.json) -> pictures -> render.py (art/png) -> PDFs.
Counts: RU 280,5xx words, 7,597 paragraphs; EN 349,2xx words, 7,436 paragraphs; 7,281 alignment groups; 57 RU source fixes (review/ru_fixes_accepted.json), 17 EN fixes (review/en_fixes_applied.json), 248 differences (review/differences_all.json).
Pictures: make_cover.py (cover, cover_ru), make_art_p1..p8.py (one per part, art_meta_pN.json), ART_BRIEF.md.
PDFs: run_pipe.py build_pdf.py (EN; BOOK_LANG=ru for RU), make_booklet.py (plain and --fold). If Chrome exits with status 2 wait 20 s and retry.
Status: see the end of this file.

STATUS (done, local): source_clean.json, translation_en.json, alignment.json, book.json, 89 pictures + 2 covers (art/*.svg, art/png), six PDFs (A5 reading EN/RU 1297/1274 pages, A4 booklet and duplex EN/RU). Nothing committed or published.
Rebuild order after any text change: apply_review.py; clean_source.py; apply_review.py; make_book_json.py; render.py; run_pipe.py build_pdf.py (and BOOK_LANG=ru); make_booklet.py (plain and --fold).
