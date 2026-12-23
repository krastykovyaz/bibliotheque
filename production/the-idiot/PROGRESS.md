# The Idiot (Идиот, Dostoevsky, 1868-69): progress notes
Slug the-idiot, prefix The_Idiot. All local; nothing committed, pushed, uploaded or published. Scope (lead): site package only; NOT made: voice scripts, voices tables, video assets, intro/outro, thumbnails, chain_ru.sh.
Sources: RU = ru.wikisource.org "Идиот (Достоевский)", 50 chapter pages (raw/ws/), keys 1.I..4.XII (16+12+10+12), cross-checked against az.lib.ru text_0070 (raw/lib_u.html, raw/lib_paras.json: older orthography, OCR damage, some omissions: not used as text).
EN = Eva Martin, Project Gutenberg #2638 (raw/pg2638.txt). The file names the translator but no year; 1915 is Wikipedia's year for her translation (1913 is Garnett's). Publisher/edition not verified.
Pipeline (rebuild order): python3 clean_source.py (source_clean.json, source_fixes.json) ; python3 parse_en.py ; python3 align.py (sentence-level DP, alignment_machine.json) ; python3 make_review_inputs.py ;
16 second readers (review/INSTRUCTIONS.md, review/in/chunk_NN.txt -> review/reader_NN.json) ; python3 apply_review.py (splits, English typo fixes, realign blocks -> translation_en.json, alignment.json, differences_all.json, ru_fixes_accepted.json) ; python3 fill_gaps.py (our translation of Martin's omissions, data in gaps_ours.py) ; python3 clean_source.py again (applies reader's Russian fixes) ; python3 make_cover.py ; art: make_art_s01..s09.py (+ art_meta_s*.json, ART_BRIEF.md, chars.py, artlib.py) ; ../pipeline/.venv/bin/python render1.py <names> ; python3 make_book_json.py ;
PDFs: ../pipeline/.venv/bin/python run_pipe.py build_pdf.py ; BOOK_LANG=ru ... same ; make_booklet.py (plain and --fold, EN and RU).
run_pipe.py = the models' Chrome-retry wrapper plus one in-memory patch of build_pdf.py (empty English paragraphs are not printed but still counted for the figure positions); the shared pipeline files are untouched.
Results: RU 206,758 words / 4,413 paragraphs; EN 241,424 words, paragraph n of translation_en.json = Russian paragraph n; 392 differences in differences.json.
Headings are "Part One · Chapter I" (no editorial chapter titles). 66 pictures in art/ (4 part openers + 49 PDF figures + 13 extra for a later video), covers EN/RU. A5 reading 836 pages EN, 898 RU.
Not done / not verified: see the lead's report.

2026-12-23: Martin's omissions filled with Claude's translation (gaps_ours.py, fill_gaps.py, gaps_filled.json; her text alone: translation_en_martin.json). No English paragraph is empty now. EN PDFs rebuilt. The site (commit faa4e3f) still carries the Martin-only English until republished.
