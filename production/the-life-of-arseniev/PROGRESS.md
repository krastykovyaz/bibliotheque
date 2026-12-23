# The Life of Arseniev (Жизнь Арсеньева, Bunin): progress notes
Slug the-life-of-arseniev, prefix The_Life_of_Arseniev. All local; nothing committed/uploaded.
Source: azbyka.ru/fiction/zhizn-arseneva (Sovetskaya Rossiya 1982 text), parsed to raw/azbyka_parsed.json; lib.ru (az.lib.ru text_2532) checked as a second copy: it is an older/shorter text with scan errors and omissions, so not used. Wikisource has no copy.
Step 0 result: all five books present (21+19+14+22+31 = 107 chapters), 85,205 RU words, 982 paragraphs. EN estimate ~95k words ~ 10.5 h of audio ~ 11 episodes.
Done: source_clean.json (clean_source.py, 7 fixes), tr/STYLE.md, tr_check.py.
Scope change (from the lead): site package only; voice scripts, Gemini tables, video assets, thumbnails, chain_ru.sh, episodes are NOT built (art_meta_*.json keeps 128 pictures with part+paragraph anchors for a later video).
Done: tr/01..10 (EN translation by 10 translators in parallel, then 10 second readers: tr/review_NN.txt, 59 fixes), build_inputs.py -> translation_en.json + titles.json (107 parts, 982 paragraphs, 107,001 EN words ~ 713 min), make_cover.py (cover EN+RU), make_art_e*.py/make_art_NN.py (+ art_meta) 128 pictures (67 in the PDF: 5 book openers + 62 figures), make_book_json.py -> book.json, PDFs EN+RU (A5 reading + A4 booklets plain/duplex).
Rebuild: python3 build_inputs.py; python3 make_book_json.py; ../pipeline/.venv/bin/python run_pipe.py build_pdf.py; BOOK_LANG=ru ... same; make_booklet.py.
Pipeline edit: build_pdf.py reads optional book.json "toc_num_mm" (contents number column width; default 12 = no change for other books).
Video episode plan (if wanted later): raw/episodes_plan.json (15 episodes by chapter, 38-61 min).
