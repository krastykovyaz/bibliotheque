# The Cossacks (Tolstoy, 1863): progress notes (resume here)
Slug the-cossacks, prefix The_Cossacks. Source: ru.wikisource.org «Казаки (Толстой)» (PSS in 90 vols, vol. 6, 1936; raw/wikisource_kazaki.html) compared with az.lib.ru text_0160 (raw/az_lib_ru_kazaki_utf8.html).
Base = Wikisource; fixes listed in fixes.json (scan errors restored from az; 6 page-break splits merged; stress marks removed). Author's footnotes inline in [brackets]; editor translations of French omitted (raw/ws_editor_notes.json).
## Done
- [x] raw/, extract_ws.py, clean_source.py -> source_clean.json (42 chapters, 1321 paragraphs, 47.4k words), compare_source.py, fixes.json
- [x] translation: 8 blocks tr/01..08 by sub-translators (notes/style_sheet.md, check_tr.py), notes/terms_block*.txt
- [x] build_inputs.py (translation_en.json, scenes.json from scenes_plan.json, voice scripts EN+RU, voices_gemini*.json)
## To do
- [ ] consistency pass on the translation (see notes/consistency.txt), scene plan (scenes_plan.json, notes/scenes_desc.txt), art, book.json, build_all.sh, PDFs, video assets, episode thumbs
Run: ./build_all.sh (all local). Hand-set voices in voices_gemini*.json are never overwritten.
- [x] translation consistency (kaymak); scenes_plan.json (161 scenes, 160 pictures), notes/scenes_desc.txt; art_p1..p8.py by sub-illustrators; make_art.py (+covers); make_book_json.py (8 episodes); build_all.sh
## Status (final)
All local steps done via ./build_all.sh (ALL DONE): art 160 pictures + 2 covers (art_p1..p8.py), book.json (8 episodes, 161 scenes), A5/A4 PDFs EN+RU, video_assets(+_ru), episode thumbnails, series card/square. Nothing uploaded or published.
Known: 6 single paragraphs run over 4 min with one picture (II.6, II.8, IV.2, XX.2, XX.3, XXXIII.3 up to 7.6 min). Translation doubts are in the sub-translators' notes (see report). Titles of chapters are made for this edition.
