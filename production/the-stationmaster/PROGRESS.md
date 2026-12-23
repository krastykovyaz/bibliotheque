# The Stationmaster: progress notes

Slug `the-stationmaster`, prefix `The_Stationmaster`. Python: `../pipeline/.venv/bin/python`. Run everything local with `./build_all.sh`
(retries headless Chrome via `run_pipe.py`). Stand-alone edition; the Belkin Tales folder was neither read for the translation nor edited.

## Done
- Source: ru.wikisource.org (Повести покойного Ивана Петровича Белкина (Пушкин)/Станционный смотритель, after РВБ 1959), compared word for word with
  az.lib.ru text_0422 (cp1251). Only spelling differs (подъячим/подьячим, в течении/в течение, фельд-егерь/фельдъегерь, уме моем/моем уме ...).
  Wikisource spelling kept. No scanning errors found: `FIXES` in `clean_source.py` is empty. Raw copies in `raw/`.
  Epigraph kept (2 paragraphs: verse + «Князь Вяземский.»); the three-line verse insert about the kisses is kept as three paragraphs as in both copies.
  The author does not divide the tale: 3 parts made for this edition (I: essay and first visit, II: Vyrin's tale, III: the grave).
- RU: 3,454 words, 37 paragraphs (10 + 14 + 13). EN translation `tr/stationmaster.txt` (own, paragraph for paragraph): 4,541 words, about 30 min.
- `build_inputs.py`: translation_en.json, scenes.json, voice scripts EN/RU (132 rows each, same rows), voices_gemini_en.json / voices_gemini.json
  (created only when missing; never overwrites hand-set voices). Marks in tr: |V| Vyrin, |D| Dunya, |M| Minsky, |W| maid, |C| coachman, |R| driver,
  |Y| young man, |B| brewer's wife, |K| Vanka; `@name` = new scene (in mid-line also a new row). Russian cut points: QSPK / CUTS in build_inputs.py.
  Lady's words inside Vanka's story (III 9) are tagged to DUNYA.
- Art: `make_art.py` + `artlib.py`: 30 scene pictures + `plate_prodigal` + covers EN/RU. `render.py` -> art/png, `sheet.py <dir>` contact sheets.
  Five German prints of the Prodigal Son: 04..08, drawn small on the wall of the room pictures and as a plate (PDF figure).
- `make_book_json.py` -> book.json (34 scenes, glossary, picture_cycle).
- PDFs EN/RU (A5), A4 booklets plain and duplex, video_assets (EN), video_assets_ru, thumbnails: by build_all.sh.

## Doubtful / to decide
- The tale is about 3,450 Russian words (not 5,000): about 30 minutes of English audio, one video.
- Pushkin describes four pictures (departure, revelry, swine, return with the calf and the elder brother in the background); five are drawn
  (the fatted calf / elder brother is split off as the fifth, as asked).
- The doctor has no direct speech in the text, so he has no voice.
- A trailing dash sometimes stays at the end of a Russian row (the dash that begins the next speaker's line); text is unchanged.
- Parts and their titles are made for this edition (the author's text has none).

## Not done (not allowed here)
No audio, no video, no upload, no site publishing, no git.

## Build result (build_all.sh finished)
A5 EN 25 pages (5.1 MB), A5 RU 25 pages (5.4 MB), A4 booklets plain/duplex EN 6.0 MB, RU 6.3 MB; video_assets (30 pictures, 3 strips, title card),
video_assets_ru (strips, title card), thumbnails EN/RU. EN glossary trimmed so the last page fits. All steps done; only audio/video/upload remain (not allowed here).
