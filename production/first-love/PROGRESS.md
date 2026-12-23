# First Love (Turgenev, 1860): progress notes (resume here)
Slug first-love, prefix First_Love. Source: ru.wikisource.org "Первая любовь (Тургенев)/Глава 1..22" (a copy of the ilibrary.ru text), compared word for word with az.lib.ru
(raw/az_lib_ru_first_love.html, windows-1251) by compare_source.py. Turgenev d. 1883: public domain.
Done: raw/, clean_source.py -> source_clean.json (22 chapters I-XXII; the dedication "Посвящено П. В. Анненкову" is the first paragraph of I, marked "§ "), tr/*.txt (own EN translation,
all 22 chapters), build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json), make_art.py (54 pictures + 2 covers), make_book_json.py (3 episodes).
Run: ./build_all.sh (everything local). Hand-set voices in voices_gemini*.json are never overwritten.

## Source fixes (the only changes to the Wikisource text; the az.lib.ru copy has the right word in each case)
I   «Рассказывайте,» -> «Рассказывайте.» (stray comma);  «ветх, в мал, и низок» -> «ветх, и мал, и низок»
XII «Взберусь, бывала,» -> «бывало»;  «не смотрите не меня» -> «не смотрите на меня»
XIII «чтобы меня утешит» -> «утешить»
XV  «это поездка оказалась» -> «эта поездка оказалась»
XVII «начал караулить. ,» -> «начал караулить.» (stray comma)
XXI «довернул за угол» -> «повернул за угол»
XXII «— в только с последней искрой» -> «— и только»
Also: wiki indent colons before the two verse lines of XXII removed; the two verse lines Maidanov declaims in IX are joined to the line they run into (as in az.lib.ru).
Left as published although the other copy differs: ё/е, «счастие/счастье», «наверное/наверно», «Пробила одиннадцать» (XVII), «жалиться» (XVI, same in both copies), Princess's deliberate misspellings in III.
az.lib.ru drops four short passages (in XI, XIII, XVI and XXI) that Wikisource has; the Wikisource text is the complete one.

## Status
EN 23.4k words (~156 min at 150 wpm) -> 3 episodes cut at chapters: I-VII (50.9 min), VIII-XV (52.0), XVI-XXII (53.4).
build_all.sh ran to ALL DONE. PDFs: A5 EN 113 pp (22.1 MB), A5 RU 114 pp (22.5 MB), A4 booklets plain+duplex EN/RU (~30-32 MB each). Episode thumbnails and series card made EN/RU.
Not done by design: audio, video, upload, site publish (run_book.py stages).
