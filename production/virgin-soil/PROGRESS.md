# Virgin Soil (Новь), Turgenev 1877: progress

Scope: site package only (texts, book.json, art, PDFs, second-reader check). No voice scripts, video assets, cards, thumbnails, chain_ru.sh.

Done
- Russian: ru.wikisource.org (38 chapters, 80,595 words), cross-checked word by word against az.lib.ru (the source of Wikisource) and azbyka.ru (modernised edition). 52 source fixes in source_fixes.json. -> source_clean.json
- English: Project Gutenberg #2466, translator R. S. Townsend (NOT Garnett), 94,558 words, raw/en_paras.json.
- Draft alignment: tools/salign.py + tools/assign.py -> raw/T2.json (EN reflowed to RU paragraphs).
- Second reader inputs: review/in, review/INSTRUCTIONS.md, review/groups.json (12 groups).

To do: second readers -> review/out/gNN.json; apply (check word sequence); translation_en.json, alignment.json, book.json, art, PDFs.

Update (all stages done)
- 12 second-reader subagents finished; applied with tools/apply_review.py (word-sequence check passed for all 38 chapters) -> translation_en.json (94,561 words, 23 empty paragraphs), review/differences_all.json (258 differences, 25 scan fixes), review/captions_scenes.json.
- alignment.json from tools/make_alignment.py; alignment_notes.md.
- art: make_art.py (33 pictures + covers), render.py -> art/png; book.json by make_book_json.py (16 chapter openers + 17 inline figures).
- PDFs: A5 reading EN/RU (366/380 pages), A4 booklet and duplex EN/RU.
