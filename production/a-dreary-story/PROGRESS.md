# A Dreary Story (Chekhov, 1889): progress notes (resume here)
Slug a-dreary-story, prefix A_Dreary_Story. Source: ru.wikisource.org "Скучная история (Чехов)" (after PSS vol. 7, 1985; «Северный вестник» 1889 no. 11), compared word for word with az.lib.ru
(raw/wikisource.wiki, raw/az.html + raw/az_utf8.html). The story has SIX numbered chapters I-VI in both copies (not eight). Two Wikisource typos fixed in clean_source.py (чго, светлыми радостным).
Done: clean_source.py -> source_clean.json (428 paragraphs); tr/01_I.txt..06_VI.txt (my own EN translation, one line per paragraph, |X| speaker marks, @name picture marks); build_inputs.py
-> translation_en.json, scenes.json (49 scenes), voice scripts EN+RU, voices_gemini*.json (hand-set voices never overwritten).
## Status (final)
All local steps done via ./build_all.sh (about 5 min): art 49 pictures + 2 covers (art/*.svg, art/png), book.json, A5/A4 PDFs EN (89 pp) and RU (93 pp), video_assets(+_ru), episode thumbnails EN+RU, series card/square.
Nothing uploaded, no audio/video. Episodes in book.json: EP1 I - II para 52, EP2 II para 53 - III, EP3 IV-VI (split_episodes.py supports from_paragraph/to_paragraph).
Left for the main pipeline: check/audio/video/deliver. Hand-set voices in voices_gemini*.json are never overwritten by build_inputs.py.
