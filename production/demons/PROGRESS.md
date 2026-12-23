# Demons (Бесы, Dostoevsky, 1871-72): progress notes
Slug demons, prefix Demons. Scope (lead): site-only reading edition. Nothing committed, published or uploaded. No voice scripts, speakers, Gemini tables, video assets, intro/outro cards, thumbnails, chain_ru.sh, episodes.
Sources: RU = az.lib.ru text_0080 (Collected Works in 15 vols, vol. 7; raw/az_u.html), three parts, 23 chapters, keys "1.I".."3.VIII"; EN = Constance Garnett, Project Gutenberg #8117 "The Possessed" (raw/pg8117.txt; Heinemann 1913, the PG title page says 1916). The Gutenberg edition does NOT contain "At Tikhon's" ("У Тихона"), so it is not included in either language.
Rebuild order: clean_ru.py (raw/ru_parts.json); parse_en.py (raw/en_parts.json); build_inputs.py (applies review/ru_fixes.json, en_fixes.json; writes source_clean.json, raw/en_fixed.json, titles.json); cp raw/en_fixed.json translation_en.json;
align.py (alignment_machine.json); make_review_inputs.py (review/in/*.txt for the readers); nine second readers (review/reader1..9.json, instructions in review/INSTRUCTIONS.md);
apply_review.py (alignment.json, review/ru_fixes.json, review/en_fixes.json, review/differences_all.json); make_cover.py; make_art_d01..d09.py (74 pictures, picture makers; ART_BRIEF.md); make_book_json.py (book.json);
PDFs: `../pipeline/.venv/bin/python build_pdf_verse.py` (EN) and `BOOK_LANG=ru ... build_pdf_verse.py` (RU), then ../pipeline/make_booklet.py A5 A4 [--fold].
build_pdf_verse.py is a local wrapper (publish_to_site.py picks it up): it runs the shared build_pdf.py and, in the Russian build, places figures by "after_ru" (EN and RU chapters differ in paragraph count), with Chrome retries.
Epigraphs (Pushkin, Luke) are the first two '§ ' paragraphs of 1.I in both languages (machine alignment had them as 12 RU / 11 EN paragraphs: apply_review.py and make_book_json.py translate the numbers).
Not done: voicing, speakers, scenes, episodes, thumbnails, "At Tikhon's".
