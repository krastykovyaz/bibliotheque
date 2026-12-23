# Cathedral Folk (Leskov, «Соборяне», 1872): status = ALL LOCAL STAGES DONE (resume notes)
Slug cathedral-folk, prefix Cathedral_Folk. FIVE parts (17+13+23+12+20 = 85 chapters); keys "I.1" ... "V.20".
Source: az.lib.ru text_1872_soboryne (1989, modern spelling) vs ru.wikisource 1902 (raw/). clean_source.py -> source_clean.json.
Pipeline: ./build_all.sh (clean_source, make_art, build_inputs, make_book_json, render, PDFs, booklets, video assets EN/RU, episode thumbs). Needs ~20 min; Chrome retries built in.
Translation: tr/ (13 blocks, style_sheet.md), check_tr.py. Art: art_N.py (people) + art_Nh.py (Haiku, no people), plan_N.json, make_art.py (+covers). Episodes: make_book_json.py EP list + episodes_text.json (titles/blurbs); episodes_notes.txt = content notes (internal, has spoilers).
Voice tables voices_gemini_en.json / voices_gemini.json are written once and never overwritten.
Not done (by order): audio, video, upload, publishing, git.

Second read done, rebuilt (10 Dec): four readers' English fixes ported; glossary (drubbing, Pole/chancery chief, Сей дух…, litany, batushka, Holy Scripture, I.2 rhyme, the Life), episode blurbs EP2/EP14 (EN+RU), names unified (Commissar Danilka; Daria Nikolaevna Bizyukina; Alexandra Ivanovna Serbolova, Metta = dwarf woman, style_sheet.md corrected), speaker codes 05b/06b/13d (POVERDOVNYA) used, "sudden death" in IV.3. Full ./build_all.sh run OK (log build4.log). Voice tables untouched. Six CHECK cut warnings are false alarms. Booklets still ~173-180 MB.
