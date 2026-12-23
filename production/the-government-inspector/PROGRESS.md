# The Government Inspector (Gogol, 1836 / final text 1842): progress notes (resume here)
Slug the-government-inspector, prefix The_Government_Inspector. A PLAY: parts I-V = Acts I-V (front matter: epigraph, characters, remarks to the actors, are the first 35 paragraphs of part I).
Source: ru.wikisource.org «Ревизор (Гоголь)» (cast page + Действие I-V; Academy edition 1951), raw/w_*.html; compared word for word with az.lib.ru/g/gogolx_n_w/text_0070.shtml (raw/lib.html, cp1251; 1967 edition): see compare_source.py. Only editorial spelling/word variants, no scan errors: FIXES empty.
Unit = one paragraph = one speech or one stage direction (raw/units.json via clean_source.py -> source_clean.json). Speech = «Label (remark). text» in source_clean/translation; headings «§ …»; direction paragraphs «(…)».
tr/01_I.txt..05_V.txt: English, one line per paragraph, speaker marks |MA| |KH| … (codes in playlib.py), |N| (direction) pieces; tr/style_sheet.txt; tr/gloss_*.txt. check_tr.py tr/0*.txt must print OK.
build_inputs.py (translation_en.json, drama.json, scenes.json, both voice scripts, voices_gemini*.json (never overwritten, new speakers added), glossary_all.txt); the speaker's name is never in a voice row; directions are read by the narrator; Russian headings «Явление I» are read as «Явление первое» (numerals only), English «Scene one».
make_art.py (59 pictures + 2 covers, scenes_plan.json: part + unit number), render.py (PNGs), make_book_json.py (book.json; 4 episodes at act boundaries), build_pdf_verse.py (play typesetting; name kept so publish_to_site.py finds it).
Run everything local: ./build_all.sh (log build.log). No audio, video, upload, publish or git was done.
Episodes: EP1 Act I 35.6 min; EP2 Acts II-III 60.8; EP3 Act IV 43.7; EP4 Act V 29.5 (170 min at 150 wpm, 25,449 English spoken words).
Pugovitsyn is named in the play but has no lines (voice entry only). «Пашлепкина» in the Locksmith’s Wife’s own speech is kept as published.
