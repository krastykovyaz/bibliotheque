# Dead Souls (Мёртвые души, Gogol, 1842): progress notes
Slug dead-souls, prefix Dead_Souls. Scope (lead): site-only reading edition; no voice scripts, no speakers, no Gemini tables, no video assets, no intro/outro cards, no thumbnails, no chain_ru.sh. Nothing committed, pushed, deployed or uploaded.
Sources: RU = ru.wikisource.org "Мёртвые души (Гоголь)", Том I гл. I-XI, Том II гл. I-IV and "Одна из последних глав" (raw/ws/*.html, fetched 2026-12-22). EN = D. J. Hogarth, Project Gutenberg #1081 (raw/pg1081.txt); translator year not stated in the file.
Chapter keys: "I".."XI" (Volume One); "2.I".."2.V" (Volume Two; 2.V = the second half of Hogarth's Part II chapter IV after his "[hiatus]" line = Wikisource "Одна из последних глав").
Pipeline: parse_ru.py -> raw/ru_paras.json; clean_source.py -> source_clean.json + source_fixes.json; parse_en.py -> raw/en_paras.json; align.py -> alignment_machine.json (dynamic programming);
make_review_inputs.py -> review/in/*.txt; nine second readers (subagents, by chapters) -> review/readerA..I.json; apply_review.py -> alignment.json + raw/en_paras_fixed.json + review/ru_fixes_accepted.json (then rerun clean_source.py);
make_book_json.py -> translation_en.json + book.json; make_art.py + render.py -> art/ and art/png/; build_all.sh (build_pdf.py via run_pipe.py, make_booklet.py).
Order to rebuild: python3 parse_ru.py; python3 parse_en.py; python3 clean_source.py; python3 align.py; python3 apply_review.py; python3 clean_source.py; python3 make_book_json.py; python3 make_art.py; render.py; ./build_all.sh
run_pipe.py tightens the contents list in memory (16 parts must fit one page); the shared build_pdf.py is not edited.
Reports: review/differences_all.json (823 differences), review/notes_all.json, review/en_fixes_applied.json (40), source_fixes.json (11).
Not done: voice scripts, speakers, video scenes, thumbnails, episodes in book.json.
