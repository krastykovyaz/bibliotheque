# The Devil (Tolstoy) - progress

Slug the-devil, prefix The_Devil. Everything is local; nothing published, no audio/video made.

Text: ru.wikisource.org "Дьявол" (main), checked against lib.ru text_0140 (cp1251). 26 scan fixes listed by `clean_source.py`; editors' bracket notes dropped.
Endings: first ending ends chapter XXI (part XXI); second ending is a separate last part XXI-B ("The Other Ending"). Both are in the audio and the PDFs.

Order of work (all in build_all.sh, each step retried): clean_source.py -> build_inputs.py (reads tr/*.txt, writes voice scripts; voice tables are kept if they exist)
-> make_art.py -> make_book_json.py -> render.py -> pipeline build_pdf.py (EN, BOOK_LANG=ru) -> make_booklet.py (plain and --fold) -> make_video_assets.py (EN, RU) -> make_episode_thumbs.py (EN, RU).
Scene marks live in tr/*.txt as "@picture" lines; scene_plan.py rewrites them (edit PLAN, rerun, then build_inputs.py).
Episodes: I-VI (40 min), VII-XIV (42 min), XV-XXI-B (38 min); total about 119 min.
Next (not done here): voices (Gemini) for EN and RU, check/audio/video stages of run_book.py, upload. YouTube: adult themes, a violent ending (suicide in the first ending, murder in the second); not for kids.
