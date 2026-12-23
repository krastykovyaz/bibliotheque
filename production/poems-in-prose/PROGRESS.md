# Poems in Prose (Turgenev, Senilia) - progress notes
Slug poems-in-prose, prefix Poems_in_Prose. Source: ru.wikisource (PSS order) compared with az.lib.ru (Nauka 1982); fixes listed in clean_source.py FIXES.
Done: raw/, clean_source.py, groups.json (14 parts), cuts.json, tr/*.txt (EN), build_inputs.py, scene_plan.json (58 scenes),
art (artlib/artx/art_a-d/covers/make_art.py, render.py), make_book_json.py, build_all.sh, run_pipe.py.
Resume: `sh build_all.sh > build.log 2>&1` (every step retried). No audio/video/upload/git here.
Episodes: I-V 52 min, VI-IX 42 min, X-XIV 42 min.
Hand-set voice tables (voices_gemini*.json) are never overwritten by build_inputs.py.
