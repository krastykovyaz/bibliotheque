# The Eternal Husband (Dostoevsky, 1870): progress notes (resume here)
Slug the-eternal-husband, prefix The_Eternal_Husband. Source: ru.wikisource.org «Вечный муж (Достоевский)» (imported from az.lib.ru), compared word for word with az.lib.ru/d/dostoewskij_f_m/text_0310.shtml
(raw/ws_index.html, raw/lib_eh.html; compare_source.py): the two copies are identical in every word. 17 chapters as published (I..XVII, titles in source_clean.json).
clean_source.py: 19 scan fixes (each restores a word) + drops one stray page number paragraph (XV "116") + leaves out Wikisource's footnote marks/notes -> source_clean.json (1118 paragraphs, 45,144 words).
Left unfixed (doubtful, kept as published): I.6 «гфеостроумной» (garbled), XVI.32 «и? промотавшийся», IX.37 stray capital, XII.4 stray quote mark, XIV.29 «Федосея Семеновича» (author's slip for Петровича), VIII.19 begins with a closing » (opening lost).
Done: tr/01..08 (EN, eight translators' blocks, style_sheet.md, gloss_*.txt, checked with check_tr.py); speakers.py (codes + Gemini voices); build_inputs.py (dp_cut splits Russian paragraphs by speaker; CUTS for 3 hand cases);
art_1..7.py + characters.py + covers.py (146 pictures, 148 scenes) -> make_art.py (art/*.svg, scenes_plan.json); render.py (art/png); make_book_json.py (book.json, 7 episodes, 25 PDF figures).
Run: ./build_all.sh (everything local). Hand-set voices in voices_gemini*.json are never overwritten. No audio/video/upload/publish was done.
Episodes (EN minutes at 150 wpm): I-II 46.8, III-V 63.7, VI-VIII 53.4, IX-XI 56.5, XII-XIII 60.8, XIV-XV 40.1, XVI-XVII 40.7 (total about 362 min, 54,300 words).
Scene notes: two single paragraphs are longer than one scene should be (I.2 about 6.7 min, XII.4 about 5.1 min): they cannot be split inside.
