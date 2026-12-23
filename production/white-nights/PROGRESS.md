# White Nights (Белые ночи, Dostoevsky 1848) — progress notes

Resume with: `sh build_all.sh` (everything local; each step retried). Python: ../pipeline/.venv/bin/python

## Done
- Source: ru.wikisource.org «Белые ночи (Достоевский)» (action=raw), compared with az.lib.ru/d/dostoewskij_f_m/text_0230.shtml (az copy is a rougher scan). raw/ holds both. clean_source.py -> source_clean.json (6 parts: I Ночь первая, II Ночь вторая, III История Настеньки, IV Ночь третья, V Ночь четвёртая, VI Утро; the epigraph is the first line of part I, marked "§ "). The list of scan fixes is FIXES in clean_source.py.
- Translation: tr/01_I.txt .. 06_VI.txt (one paragraph a line; "@name" starts a picture; "|2@name|" cuts a paragraph and starts a picture). build_inputs.py -> translation_en.json, scenes.json, voice scripts EN/RU, voices_gemini_en.json / voices_gemini.json (never overwrites hand-set voices).
- Episodes planned (3): EP1 I + II to paragraph 45; EP2 II from paragraph 46 + III; EP3 IV-VI.

## To do (in order)
art (make_art.py), make_book_json.py, render.py, PDFs, booklets, video assets EN/RU, episode thumbs, series card; checks.

## Status (later)
- Art: make_art.py (58 pictures + covers EN/RU), render.py -> art/png; make_book_json.py -> book.json (episodes, figures, glossary, ALT, FX).
- build_all.sh started (log: build_all.log). When it prints ALL DONE: check PDFs (A5 EN/RU, A4 booklets plain/duplex), video_assets(_ru), EP thumbnails, series card.
- Doubtful: the episode cut inside part II (EP1 ends at II p45 "Now I shall not say a word", EP2 starts "I continue: there is, my friend Nastenka, in my day one hour..."): no night boundary gives 40-60 minute episodes (Night 2 alone is ~61 min). EN text is ~20,400 words, ~136 min at 150 wpm.

## FINAL (build_all.sh finished: ALL DONE)
EN 20,387 words (~136 min at 150 wpm), RU 16,861 words. Episodes: EP1 I + II to p45 (~42.5 min), EP2 II p46 + III (~48 min), EP3 IV-VI (~45 min). 58 pictures (scene lengths 0.6-4.5 min). A5 PDFs 82 pages EN and RU; A4 booklets 41/42 sheets sides. Nothing run beyond local build scripts (no audio, video, upload, git).
Scan fixes made to the Russian text: see FIXES in clean_source.py (comma/period/quote-mark repairs, «залепили»->«залечили», footnote mark [1] removed).
