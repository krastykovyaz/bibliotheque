# Mother («Мать», Gorky): progress notes
Slug mother, prefix Mother. Scope (set by the lead): reading edition only: source, English alignment, book.json, art, PDFs. NO voice scripts, Gemini tables, video assets, cards, thumbnails, chain_ru.sh yet.
Sources: Russian = ru.wikisource «Мать (Горький)» (Nauka 1970, 1907 text), raw/ru.wiki, compared with az.lib.ru (raw/libru.html, compare_source.py). English = Project Gutenberg #3783 (anonymous Appleton translation, 1906 magazine / 1907 book, from Gorky's FIRST version), raw/en.txt.
Pipeline: clean_source.py (43 scan fixes + 24 stray-mark removals) -> source_clean.json (58 chapters, 92,655 words); parse_en.py -> en_chapters.json (39 English chapters, 131,537 words); align.py (first draft, Gale-Church) -> review R1-R9 by 3 subagents (review/fix_R*.json: boundaries, 1,500 anchors, differences) -> align2.py (anchored) -> align_final.json -> build_translation.py -> translation_en.json (English under the 58 Russian chapters) + alignment.json (beads). Second reader of the final chapter edges: review/boundary_report.json (58 ok, 0 problems).
Art: make_art.py (18 pictures + 2 covers), render.py (Chrome; slow when the machine is loaded), make_book_json.py -> book.json.
Run everything: ./build_all.sh

## Status
Done: source_clean.json, translation_en.json, alignment.json, differences.json, book.json, art (18 pictures + cover EN/RU, art/png), A5 PDFs EN (501 pp) and RU (444 pp), A4 booklets (plain + duplex, EN + RU; about 100 MB each).
Not done on purpose (scope): voice scripts (EN/RU), voices_gemini*.json, video_assets, intro/outro, thumbnails, chain_ru.sh, episodes in book.json. Episode plan for later: about 131,500 English words = about 880 min at 150 wpm = 16-18 episodes of 40-60 min cut at chapter boundaries (about 7,500 words each).
Known: the English is a different (first, 1906) version of the novel; 109 English-only passages, 50 Russian passages not translated, 35 merges/reorders (differences.json). Russian proof-read only by diff against az.lib.ru plus reviewers' notice: shared scan errors may remain.
