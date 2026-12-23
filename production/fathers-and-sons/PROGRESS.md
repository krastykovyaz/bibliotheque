# Fathers and Sons (Отцы и дети, Turgenev, 1862): progress notes
Slug fathers-and-sons, prefix Fathers_and_Sons. Scope (lead): only what the site needs; no voice scripts, no video assets, no thumbnails, no chain_ru.sh yet.
Sources: RU = az.lib.ru text_0040 (Khudozhestvennaya literatura 1979, OCR Zmiy; raw/lib_u.html; no letter yo). Wikisource was down (maintenance) when fetched. EN = Hogarth 1921, Gutenberg #47935 (raw/pg47935.txt).
Pipeline: clean_source.py -> source_clean.json (28 chapters "I".."XXVIII"); parse_en.py -> raw/en_paras.json; align.py -> alignment_machine.json (dynamic programming); six second readers (review/reader1..6.json);
apply_review.py -> alignment.json + raw/en_paras_fixed.json + review/ru_fixes_accepted.json; make_book_json.py -> translation_en.json + book.json; make_art.py + render.py -> art/; build_pdf.py (EN, BOOK_LANG=ru) + make_booklet.py.
Order to rebuild: python3 parse_en.py; python3 apply_review.py; python3 clean_source.py; python3 make_book_json.py; then the PDFs (run_pipe.py build_pdf.py) and booklets.
Differences between Hogarth and Turgenev found by the readers: review/differences_all.json (196 entries). Hogarth is a free translation; the chapters are complete (no chapter missing), with a few omitted sentences and some mistranslations.
Not done: voice scripts and speakers (translation_en.json keeps Hogarth's own paragraphs, alignment.json pairs them with the Russian paragraphs), Gemini voice tables, video assets, intro/outro cards, thumbnails, chain_ru.sh, scenes (episodes are planned in book.json: 10).
