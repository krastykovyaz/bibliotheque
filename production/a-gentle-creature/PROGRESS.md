# A Gentle Creature («Кроткая», Dostoevsky, 1876): progress notes (resume here)
Slug a-gentle-creature, prefix A_Gentle_Creature. Source: ru.wikisource.org «Кроткая (Достоевский)» (11 pages in raw/ws_00..10.wiki: «От автора», Глава первая I-VI, Глава вторая I-IV; text of ilibrary.ru), compared word by word with ilibrary.ru/text/1/p.1..11 (raw/il_*.html, cp1251; compare_source.py). 10 fixes of obvious scan errors are listed in clean_source.py (FIXES).
Part keys: "0" = От автора, "1.I".."1.VI" = Глава первая, "2.I".."2.IV" = Глава вторая.
Done: raw/, clean_source.py -> source_clean.json, tr/*.txt (EN, all 11 parts, "|n|<<art>>" = hard break inside a paragraph so that a picture can start there), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json: 42 scenes).
Episodes planned: 2 (cut after 1.V): EP1 "0".."1.V" (about 59 min EN), EP2 "1.VI".."2.IV" (about 53 min EN).
To do: make_art.py (42 pictures + covers), make_book_json.py, render.py, build_all.sh, PDFs, video_assets(+ru), episode thumbs, checks.
Run: ./build_all.sh (everything local). Hand-set voices in voices_gemini*.json are never overwritten.

## Status (final)
All local steps done via build_all.sh: art 42 scenes + covers EN/RU (art/*.svg + art/png), book.json (2 episodes, 9 figures, glossary 13), A5 PDFs EN (70 pp) + RU (68 pp), A4 booklets plain + duplex EN + RU, video_assets + video_assets_ru, episode thumbnails EN + RU, series card + square. Nothing uploaded, no audio, no video, no git.
Voices (voices_gemini_en.json / voices_gemini.json): NARRATOR Charon, GIRL Leda, LUKERYA Gacrux, YEFIMOVICH Puck (styles left empty on purpose).
Notes: the suicide is never drawn (open window, icon, crowd from behind); the revolver scene (1.VI) shows only the sleeper and her shadow. YouTube: set the "suicide / self-harm discussion" age-restriction question carefully; the description carries a content note.
Doubtful RU places kept as in Wikisource: "всё вольные мысли" (ilibrary: "больные"), "и остался без гроша" (ilibrary: "но я остался"), "я не мог куда-нибудь на железную дорогу" (ilibrary adds "пойти").
EN audio estimate 112 min at 150 wpm: EP1 (parts 0-1.V) about 59 min, EP2 (1.VI-2.IV) about 53 min; RU is shorter (13.4k words).
