# The Death of Ivan Ilyich (Tolstoy, 1886): progress notes (resume here)
Slug the-death-of-ivan-ilyich, prefix The_Death_of_Ivan_Ilyich.
Source: ru.wikisource.org "Смерть Ивана Ильича (Толстой)" (the az.lib.ru text, Собр. соч. в 12 т., т. 11, М., 1984), raw/wikisource.wiki (via the MediaWiki API);
second copy az.lib.ru text_0136.shtml (raw/az_0136.html, cp1251), compared by compare_source.py (about 110 remaining differences: punctuation, ё/е, slips in both copies).
Fixes in clean_source.py (FIXES list, 30 entries, each applied exactly once; plus "space-hyphen-space" set as an em dash in 16 places): obvious scan errors of the wikisource copy
confirmed by az.lib.ru or by the sense (was kept as published otherwise). 12 chapters I-XII as published; editors' footnotes (Prim.), note marks <"n"> and the "Примечания" dropped.
RU 17,725 words (17,363 by the build counter), EN 21,921 words, about 146 min at 150 wpm.
Episodes (cut at chapters): EP1 I-II (about 41 min), EP2 III-VI (about 54 min), EP3 VII-XII (about 50 min).
Done: raw/, clean_source.py, tr/*.txt (EN, 12 chapters, with @scene marks and |speaker| marks), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU,
voices_gemini*.json; CUTS table for Russian paragraphs with mixed speakers), make_art.py (54 pictures + covers EN/RU), make_book_json.py (book.json), render.py (PNG), build_all.sh.
Run: ./build_all.sh (everything local; headless Chrome is retried). Hand-set voices in voices_gemini*.json are never overwritten.
Nothing uploaded or published; no audio or video made.

STATUS: full local build done (build_all.sh, no failures). 54 pictures + 2 covers, A5 PDF EN 99 pp (18.9 MB) / RU 97 pp (19.3 MB), A4 booklets plain+duplex EN/RU (~24-25 MB),
video_assets (EN) and video_assets_ru, 3 episode thumbnails EN + 3 RU, series card/square. Not done by design: audio, video, upload, publish, git.
