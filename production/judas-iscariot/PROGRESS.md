# Judas Iscariot (Leonid Andreyev, 1907): progress notes (resume here)
Slug judas-iscariot, prefix Judas_Iscariot. Andreyev d. 1919: public domain. 9 numbered parts I-IX (as the author numbers them), 573+2 paragraphs, RU 18,754 words, EN 23,163 words, about 154 min at 150 wpm.
Content note for the YouTube description: antisemitic tropes in the characters' mouths and in the portrait of Judas ("the red-headed, ugly Jew"), part of the 1907 text, not endorsed.

Source: ilibrary.ru/text/1203 (raw/il_1..9.html, base) compared word by word with az.lib.ru/a/andreew_l_n/text_0830.shtml (raw/az.html; same as ru.wikisource "Иуда Искариот (Андреев)").
ilibrary is the base because az.lib.ru/Wikisource lost paragraph breaks after speech and broke paragraphs mid-sentence and has many "." for "," ("ты. Иуда"). Fixes (clean_source.py): несмыкаюшимся->несмыкающимся (II), попа́ дали->попадали (VI), stray quote in II, missing opening dash in V ("— Они? Эти трусливые собаки"),
two paragraph splits (VII "Петр повернул голову...", IX "— Будь сам проклят, сатана!"). Left out: the date line "24 февраля 1907 г. Капри".

Done: raw/, clean_source.py, compare_source.py, tr/01_I..09_IX.txt (EN, my own translation), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json; hand-set voices never overwritten),
artlib.py + jart.py + make_art.py (55 pictures + 2 covers), render.py (PNG), make_book_json.py, build_all.sh.
Episodes (book.json): EP1 parts I-III (~50 min), EP2 IV-VI (~47), EP3 VII-IX (~58).
Run everything local: ./build_all.sh (retries each step). Checks: chk.py (svg xml), sheet.py <dir> (contact sheets).
Nothing uploaded, no audio/video made.
