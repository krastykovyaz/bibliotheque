# Taras Bulba (Gogol, 1842 edition): progress notes (resume here)
Slug taras-bulba, prefix Taras_Bulba. Source: ru.wikisource.org "Тарас Бульба (Гоголь)/Глава I..XII" (copy of az.lib.ru/g/gogolx_n_w/text_0040.shtml, "Редакция 1842 г."; Gogol's text prepared for vol. 2 of the Collected Works, 1842), compared with az.lib.ru (raw/az.html) by compare_source.py. Fixes (clean_source.py FIXES): 6, all listed there. Wikisource spells «Сечь» where az.lib.ru has «сичь» in 5 places (kept «Сечь»).
Layout copied from the-garnet-bracelet (build_all.sh, run_pipe.py, build_inputs.py ...).

## Translation protocol (tr/*.txt)
- "== I" opens a chapter; one line per Russian paragraph, same count (check_tr.py). No blank lines, no "@".
- Speaker tags |NAME| as in the Garnet Bracelet: text before the first tag is NARRATOR; |NARRATOR| for "said Taras" attributions and narration inside a paragraph with speech; every quoted line has its own speaker tag.
- Tags (uppercase): NARRATOR TARAS OSTAP ANDRIY WIFE (Bulba's wife) YANKEL TATAR_WOMAN (the lady's servant) LADY (the Polish lady) KUKUBENKO BOVDYUG KIRDYAGA (the new Koshevoi from ch. IV) KOSHEVOI (the old Koshevoi of ch. III) TOVKACH (Dmitro Tovkach) POTOCKI; other named speakers by their name (BALABAN, PYSARENKO, MOSIY_SHILO ...); unnamed ones: COSSACK, COSSACKS (a crowd), POLE, JEW, VOIVODE, OFFICER, SERVANT ...
## Status

Status: translation, voices, art (103 pictures + covers), book.json done; PDFs/booklets/video_assets/thumbs run by ./build_all.sh (see build.log).

## Final status
All local steps done via ./build_all.sh (build.log): source_clean.json (12 chapters; 15 fixes in clean_source.py, compare_source.py shows the rest = az.lib.ru scan errors and spelling), tr/ (12 chapters + gloss/notes), translation_en.json, voice scripts EN/RU (1115 rows each), voices_gemini*.json (hand-set entries never overwritten), 103 pictures + 2 covers, book.json (106 scenes, 22 figures, 6 episodes), A5/A4 PDFs EN+RU, video_assets(+ru), 6 episode thumbnails EN+RU, series card.
Episodes (150 wpm): I-II 55.9, III-IV 43.4, V-VI 61.8, VII-VIII 61.7, IX-X 51.7, XI-XII 47.0 min. Total 321 min.
Open: the PDF back page shows the pipeline's default "NEXT ON THE SHELF" line; Sech spelled «Сечь» (az.lib.ru has «сичь» 5 times).
Nothing uploaded or published.
