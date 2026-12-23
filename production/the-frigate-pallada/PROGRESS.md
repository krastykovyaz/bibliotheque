# The Frigate Pallada («Фрегат «Паллада»», Goncharov, 1858): status = FIRST SET (Volume I, chapters I-II) DONE LOCALLY; THE REST OF THE BOOK IS NOT STARTED

Slug the-frigate-pallada, prefix The_Frigate_Pallada. Goncharov died 1891: public domain.
## What this set contains
Keys of the source: "I" = chapter I «От Кронштадта до мыса Лизарда» (139 paragraphs: introductory letter, 1854 note, then «Письмо 1-е» as one paragraph heading), "II" = chapter II «Атлантический океан и остров Мадера» (86 paragraphs).
RU 31,450 words (spoken) / EN 41,883 words (~279 min at 150 wpm). Six episodes (ranges in make_book_json.py RANGES, titles in episodes_text.json): EP1 I 1-27 (46 min), EP2 I 28-58 (47), EP3 I 59-84 (44), EP4 I 85-139 (48), EP5 II 1-46 (47), EP6 II 47-86 (47).
Source: az.lib.ru/g/goncharow_i_a/text_0082.shtml (Том 1, cp1251) -> raw/az_0082.html, parse_az.py, clean_source.py -> source_clean.json. Second copy: ru.wikisource «Фрегат «Паллада» (Гончаров)/Том 1/I» (edition 1997, chapter I only; chapter II is not on Wikisource as a separate
page, only the page «Фрегат «Паллада». Том 1», which is the az.lib.ru text itself, so chapter II was compared with that copy: 10 trivial differences). compare_source.py -> compare_report.txt (93 differences in chapter I, nearly all spelling/edition variants, left as published).
Cleaning: the 24 editor's bracketed translations [..] and two editor footnotes removed; 12 scanning fixes (FIXES in clean_source.py); typography to « » —.
Translation: tr/01..05_*.txt (5 blocks by 5 sub-agents, style_sheet.md), check_tr.py, gloss/names/speakers files. Voice tables voices_gemini_en.json / voices_gemini.json are written once, never overwritten.
Art: art_1..5.py (people, by Sonnet-level agents), art_1h..5h.py (no people, Haiku agents), plan_N.json, fp_common.py (cast: goncharov, unkovsky, officer, baron, ded, sailor, faddeev, englishman...), make_art.py (+covers), render.py (parallel: render.py i n).
92 pictures (~3.0 min per scene), 20 PDF figures, covers EN/RU.
Pipeline: ./build_all.sh (clean_source, make_art, build_inputs, make_book_json, render, PDFs EN/RU, booklets, video assets EN/RU, episode thumbs), logs build*.log.
Not done (by order): audio, video, upload, publishing, git.

## WHAT REMAINS (not started)
Volume I: III «Плавание в Атлантических тропиках» (RU ~8.5k words), IV «На мысе Доброй Надежды» (Капштат + Капская колония ~40k words), V Ява (4k), VI Сингапур (10k), VII Гон-Конг (3k), VIII Бонин-Сима (5.5k).
Volume II: I Русские в Японии (18k) + Дневник (9k), II Шанхай (17k), III Русские в Японии (17k), IV Ликейские острова (9k), V Манила (20k), VI От Манилы до берегов Сибири (17k), VII Обратный путь через Сибирь (13k),
VIII Из Якутска (12k), IX До Иркутска (4k), «Через двадцать лет» (7 short sections, 9k), and the Author's preface of 1879 (596 words, az.lib.ru text_0082 first section; not included in this set).
Total about 255k Russian words (~28 hours): about 30 more episodes. Suggested parts by voyage stage: I England, II Atlantic and Madeira, III Tropics, IV Cape, V Java and Singapore, VI Hong Kong and Bonin, VII Japan (1), VIII Shanghai, IX Japan (2) and Lew-Chew, X Manila, XI Siberia.
To continue: extend source (parse_az.py gives az sections; az_0084 = Volume II is in raw/), add keys to clean_source.py (chapters dict), blocks.json, translate with the same style_sheet.md, art blocks with art_brief.md, RANGES/episodes_text.json, then ./build_all.sh.
Doubtful: the translation was produced fast by sub-agents (not second-read); Pushkin quotation in I.80 not identified; "Nervinsky light" (I) unidentified; spelling "Kridner" kept as the az text has it (real name Kryudner); art is flat/schematic, a few pictures are stiff (see art agents' notes).

## 2026-12-13: SECOND SET STARTED (user: continue up to 15 episodes = chapters III and IV of Volume I)
Done: clean_source.py extended to keys III (69 paragraphs) and IV (302 paragraphs; the headings «Капштат.» and «Капская колония.» are paragraphs 21 and 67; "R" -> "°"; 10 scanning fixes in FIXES), source_clean.json rebuilt (80,218 words, new 48,768). blocks.json entries 6-14 (one per new episode, 4.7-5.9k Russian words, 41-52 min):
EP7 III 1-40 | EP8 III 41-IV 17 | EP9 IV 18-55 | EP10 IV 56-103 | EP11 IV 104-147 | EP12 IV 148-176 | EP13 IV 177-221 | EP14 IV 222-262 | EP15 IV 263-302 (episode number = block number + 1).
New: tr/style_sheet_2.md, tr/brief_translate_2.md, art_brief_2.md, tr/titles_02.txt (III, IV titles), fp_common.py cast of the Cape (posyet, avvakum, zelyony, mr_ben, vandyk, hottentot, malay, dutch_farmer, tint), make_art.py loops art_1..art_14.
Running in this step: 9 translators (tr/06..14_*.txt, gloss/names/speakers_NN) and 9 art agents (plan_N.json, art_N.py). NEXT: Haiku helpers write art_Nh.py from plan_N.json (no-people scenes); check_tr.py; make_art.py; build_inputs.py; make_book_json.py (RANGES for 15 episodes, episodes_text.json titles, texts about 15 episodes, volume I chapters I-IV); build_all.sh; one English reader pass per block; one rebuild agent; then user decides about publishing (add the-frigate-pallada to data/pdf2-slugs.json first).

## 2026-12-13 (later): book.json and build for 15 episodes DONE
make_book_json.py: RANGES for 15 episodes (EP7-15 = blocks 6-14; thumbs 607, 709, 804, 913, 1010, 1112, 1213, 1312, 1418), book-level texts for chapters I-IV (22 scanning fixes; III and IV az.lib.ru only), episodes_text.json now 15 entries. build_all.sh ran clean (build3.log, no warnings, no retries).
Result: 278 scenes/pictures, 54 figures, 482 glossary entries; 11.63 h EN (EP minutes 46.8 47.0 44.1 47.9 47.4 47.0 46.3 51.8 45.6 46.6 45.6 42.7 49.8 48.6 40.6, all inside 40-60; EP15 closest to the lower limit). A5 reading EN 369 pages (32.8 MB), RU 347 (33.6 MB); booklets EN 185/186 (49 MB), RU 174/176 (51 MB). 30 episode thumbnails. video_assets has art PNGs + strip_I..IV + title_card (RU: strips and title card only).
Picture sheets: scratchpad .../the-frigate-pallada/sheets/new1..16.png. Weak pictures: see the report of this step (608, 722, 918, 1008, 1207, 1212, 1216, 1217, 1411).
Not done: English reader pass, publishing (add slug to data/pdf2-slugs.json first), audio.

## 2026-12-13 (rebuild after the English reader pass on blocks 6-14)
Done: supporting files fixed (gloss_06/09/10/11/12/13/14, names_06/10/12/14, speakers_13: Raper "probably", Thomson "probably", Foxandhounds key, "cattleness" gloss added, pipes key, Sandilis consistent, full cock, dicynodont and baboon glosses, no authorship guesses for romances, Goshkevich no longer near-sighted, "seven of them" key, Mackinnon/Meklin noted as probably one colonel). episodes_text.json EP7, 8, 10, 12-15 blurbs (EN and RU) made true to the text; EP12 title now "Stellenbosch and a Dutch Farm" / "Стелленбос и голландская ферма". check_tr.py OK (blocks 1-14), build_inputs.py no ADD CUTS (only the old known CHECK lines), build_all.sh ALL DONE (build4.log, no retries). Voice tables complete for EN and RU; SAVICH changed Algenib -> Orus (clashed with TIKHMENEV in EP8).
Result: 11.63 h EN; EP minutes 46.8 47.0 44.1 47.9 47.4 47.0 46.3 51.8 45.6 46.6 45.6 42.8 49.8 48.6 40.6 (all within 40-60). A5 EN 369 pages (31 MB), RU 347 (32 MB); booklets EN 185/186 (48 MB), RU 174/176 (49 MB).
Open: PUBLISHING NOT DONE. Add the slug the-frigate-pallada to data/pdf2-slugs.json and commit it BEFORE running publish_to_site.py. Audio (Gemini voices) not yet made. The book-level DESC_EN in make_book_json.py still says "Boer farms" (not changed). Art file names 1217 (zelyony_afraid_of_abyss) and 1408 (colonel_and_nabob) still carry the old wording; the pictures themselves were not checked against the corrected blurbs.
