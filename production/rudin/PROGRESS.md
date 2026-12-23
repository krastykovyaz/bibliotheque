# Rudin (Turgenev, 1856): progress notes (resume here)
Slug rudin, prefix Rudin. Source: ru.wikisource.org «Рудин (Тургенев)» chapters 1-12 + «Эпилог» (after ilibrary.ru), compared word by word with az.lib.ru/t/turgenew_i_s/text_0010.shtml (raw/lib_rudin.html, cp1251; see compare_source.py).
Part keys: I..XII and XIII (= Эпилог / Epilogue; the pipeline wants one key per part in both languages). Two verse passages (Aibulat, VIII; Pushkin, XI) are Wikisource <dl> blocks: restored in clean_source.py.
Done: raw/, clean_source.py (28 listed fixes + 2 inserts) -> source_clean.json; tr/01..06 (EN, six translators' blocks, checked with check_tr.py), tr/gloss_*.txt; build_inputs.py (translation_en.json, scenes.json, voice scripts EN+RU, voices_gemini*.json, glossary_all.txt); make_art.py (104 pictures + covers, scenes_plan.json); make_book_json.py (book.json).
Run: ./build_all.sh (everything local; pass 1 of the PDFs etc.). Hand-set voices in voices_gemini*.json are never overwritten. No audio/video/upload/publish was done.
Episodes (book.json): I-II, III-IV, V-VI, VII-IX, X-XII, XIII. Epilogue alone ~35 min; X-XII ~61 min.

## Build status
build_all.sh finished (ALL DONE). A5 EN 182 pp (16.8 MB), A5 RU 184 pp (17.5 MB); A4 booklets EN 91/92 pp, RU 92/94 pp (~28-30 MB). Thumbnails EN/RU EP1-6 + series card/square. Spot-checked PDF pages and EP6 thumbnail.
