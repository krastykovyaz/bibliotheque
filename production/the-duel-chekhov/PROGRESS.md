# The Duel (Chekhov, 1891): progress notes (resume here)
Slug the-duel-chekhov, prefix The_Duel_Chekhov. Source: ru.wikisource.org/wiki/Дуэль_(Чехов) (PSS text), raw/ws_duel.html; compared with lib.ru/LITRA/CHEHOW/duel.txt (1968 ed., OCR) raw/lib_ru_duel.txt.
NOTE: the text has 21 chapters (I-XXI) and ~30,700 words, not 24 / 38,000, in BOTH sources.
Fix: дькон->дьякон (XVI). Variants of the two copies: numerals (лет 28 / двадцати восьми, 22 рубля, 32 лет, 10 или 15, все 30), «г. Лаевский» / «господин», «скудно» / «скучно» (XVI), «продолжает/продолжала». Wikisource kept.
Done: raw/, clean_source.py -> source_clean.json.
Done: tr/*.txt (EN, all 21 chapters, scene marks @name). Next: build_inputs.py, make_art.py (+art svgs), make_book_json.py, render.py, build_all.sh, PDFs, video_assets, thumbs.
Speaker codes: N narr, L Laevsky, F Nadezhda, S Samoylenko, K von Koren, D deacon, M Marya Konst., T Katya, X Nikodim, R Kirilin, A Achmianov, O Olga, Y Kerbalay, H Sheshkovsky, P postmaster, U Ustimovich, B Boyko, W medical assistant, E orderly, C clerk, Q oarsman.
Doubtful: Kirilin is «Егор Алексеич» (VI) and «Илья Михайлыч» (XIV) in both copies; XVII para 22 voice in carriage is unnamed (given to Sheshkovsky); XIX 20 reply «Вы поговорите с фон Кореном» given to Boyko.

## Status (build complete)
- Scenes rebalanced: 102 scenes, 102 pictures (1.0-4.3 min each). 5 episodes (I-III 48.9, IV-VII 49.2, VIII-XII 59.7, XIII-XVI 45.7, XVII-XXI 51.5 min).
- make_art.py (+duel_cast.py, artlib.py), make_book_json.py, build_all.sh all run ("ALL DONE"). Re-run: sh build_all.sh.
- Outputs: A5 PDFs EN 165 / RU 164 pp, A4 booklets (plain, duplex) EN/RU, video_assets, video_assets_ru, EP1-5 thumbnails EN+RU, series card.
- Not done by design: audio, video, upload, git.
