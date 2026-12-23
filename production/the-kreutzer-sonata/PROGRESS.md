# The Kreutzer Sonata (Tolstoy, 1889): progress notes (resume here)
Slug the-kreutzer-sonata, prefix The_Kreutzer_Sonata. Source: ru.wikisource.org «Крейцерова соната (Толстой)» (copy of az.lib.ru text_0240), 28 chapters I-XXVIII; compared word for word with az.lib.ru (raw/az_lib_ru_cp1251.html): all differences are scanning errors on lib.ru (полу мужском, оп, н я, том, намокаешь...), Wikisource text is correct, so NO fixes were made (clean_source.py FIXES is empty). The «Послесловие» is a separate piece and is not included.
Open point: Wikisource has «женщина-жено — утлый сосуд» (ch. I), lib.ru has «женоутлый»; kept as Wikisource.
Done: raw/, clean_source.py -> source_clean.json; tr/*.txt (EN, 4 files; own translation by 4 translators; epigraph rewritten in own words); build_inputs.py (+ cuts.json for 14 hand-cut Russian paragraphs, scenes_plan.py -> scenes_plan.json) -> translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json; make_art.py (70 pictures + 2 covers); make_book_json.py -> book.json (4 episodes).
Speaker codes in tr/: N frame narrator, P Pozdnyshev, L lawyer, D lady, M merchant, C clerk, W wife, T Trukhachevsky, K doctor, X other.
Run: ./build_all.sh (everything local; every step retried). Hand-set voices in voices_gemini*.json are never overwritten.
Nothing uploaded or published; no audio/video made.
Series card + square, PDFs, video_assets(+ru), episode thumbs done via build_all.sh. Episodes: I-VIII, IX-XVI, XVII-XXII, XXIII-XXVIII (~51/56/48/56 min at 150 wpm).
