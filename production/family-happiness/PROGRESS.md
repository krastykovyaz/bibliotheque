# Family Happiness (Tolstoy, 1859): progress notes
Slug family-happiness, prefix Family_Happiness. All local build steps done (./build_all.sh; tail steps can be re-run alone if headless Chrome fails on a busy machine).
Source: ru.wikisource.org «Семейное счастие (Толстой)» (1979 ed., 22 vols, vol. 3), compared word for word with az.lib.ru (old orthography; ~86 spelling/edition variants left alone). 11 scan fixes in clean_source.py FIXES, each restores a word. 9 chapters, keys 1.I-1.V, 2.VI-2.IX. RU 27,417 words (27,953 tokens incl. numerals/punctuation count differ by method), EN 33,418.
Translation: tr/*.txt, own, paragraph for paragraph (508 paragraphs, 817 voice rows).
Audio estimate 222.8 min, 5 episodes at chapter boundaries: 1.I-1.II 40.5; 1.III-1.IV 49.5; 1.V-2.VI 52.0; 2.VII-2.VIII 53.2; 2.IX 27.7 (short finale).
74 pictures + 2 covers; PDFs A5/A4/duplex EN+RU; video_assets and video_assets_ru; episode thumbs EN/RU, series card and square.
Not done by design: audio, video, publishing, git.
Doubtful: longest scene 5.7 min (single long paragraphs cannot be split); episode 5 is short.
