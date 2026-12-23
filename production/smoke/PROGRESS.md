# Smoke (Дым), Turgenev 1867: progress

Scope (per lead): site package only (texts, book.json, art, PDFs, second-reader check). Voice scripts, Gemini voice tables, video assets, cards, thumbnails, chain_ru.sh: NOT made (voicing later).

Done
- Russian text: ru.wikisource.org, 28 chapters, 51,150 words -> source_clean.json (28 parts, I..XXVIII).
- English: Constance Garnett, 1896 (edition Heinemann/Macmillan 1906), Project Gutenberg #40813, public domain (translator d. 1946) -> translation_en.json, 63,987 words, paragraph for paragraph with the Russian (same paragraph count in every chapter).
- Alignment: automatic sentence aligner (tools/), then six second-reader subagents checked every paragraph pair, moved boundaries only (no English words lost or added; checked), listed divergences in alignment_notes.md.
- book.json (summary, site_description, glossary, tags, hashtags, ru block, translation_credit, 9 episodes with title_ru/blurb_ru).
- art/*.svg (9 scenes + cover + cover_ru) and art/png/.
- PDFs: A5 reading EN/RU, A4 booklet (single + duplex) EN/RU.

Not done (by scope): voice scripts, voices_*.json, video assets, intro/outro, thumbnails, chain_ru.sh.
Episode plan (for later voicing, ~150 wpm, total about 7.1 h): I-IV 43 min, V-VII 55, VIII-X 49, XI-XIII 44, XIV-XV 52, XVI-XVIII 49, XIX-XXI 48, XXII-XXV 49, XXVI-XXVIII 32.
