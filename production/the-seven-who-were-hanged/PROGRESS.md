# The Seven Who Were Hanged (Andreyev, 1908): progress notes (resume here)
Slug the-seven-who-were-hanged, prefix The_Seven_Who_Were_Hanged. Subject: state executions and terrorism: mark mature for YouTube.
NOTE: the story has 12 numbered chapters (not 22), about 21,500 tokens / ~19,500 words in the Russian; chapters titled by the author (kept as names).
Source: az.lib.ru text_0400.shtml (raw/az_lib_ru_text_0400.html, cp1251) compared with ru.wikisource.org (raw/ws_00..11.wiki, copy of lib.ru with typing errors); compare_source.py / cmp output: lib.ru is the clean one.
Done: raw/, clean_source.py -> source_clean.json (fixes listed in its docstring), tr/*.txt (EN, all 12 chapters).
Speakers: N narrator, M minister, W Werner, U Musya, S Sergei, V Vasily, T Tanya, J Yanson, Z Tsiganok, X OFFICIAL (judges, wardens, guards, doctor, chief of guard), F VISITOR (Sergei's father), R MOTHER.
To do: build_inputs.py, make_art.py, make_book_json.py, build_all.sh, PDFs, video_assets, thumbs, checks.


## Final state
- Source: lib.ru text_0400 (cp1251), 5 misprints of the Wikisource copy not taken over. 12 chapters, 21,513 RU words. EN translation complete, paragraph counts match for all 12 chapters. 957 voice rows.
- 60 pictures + 2 covers (art/, art/png), 64 scenes, 7 PDF figures. A5 EN 111 pp, A5 RU 112 pp; A4 booklets 56/58 pp.
- 4 episodes: I-III, IV-VII, VIII-X, XI-XII. video_assets and video_assets_ru built, episode thumbnails, series card/square.
- Subject: state executions and terrorism: mark mature on YouTube.
