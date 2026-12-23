#!/usr/bin/env python3
"""voices_gemini.json and voices_gemini_en.json for a book that has only the Kokoro table: the gender comes from the Kokoro voice (bf_/af_ female, bm_/am_ male), the
narrator is Charon, the characters get distinct Gemini voices of their gender in the order of how much they speak (a small role reuses a voice when the pool is used up).
    make_voices_gemini.py <slug>        run from production/. An existing Gemini table is never overwritten."""
import collections, json, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", sys.argv[1])
book = json.load(open(os.path.join(D, "book.json"), encoding="utf-8")); P = book["prefix"]
FEM = ["Leda", "Gacrux", "Kore", "Zephyr", "Aoede", "Vindemiatrix", "Sulafat", "Callirrhoe", "Autonoe", "Despina", "Erinome", "Laomedeia", "Achernar", "Pulcherrima"]
MAL = ["Puck", "Orus", "Fenrir", "Enceladus", "Algenib", "Iapetus", "Umbriel", "Achird", "Alnilam", "Sadaltager", "Rasalgethi", "Schedar", "Zubenelgenubi", "Algieba", "Sadachbia"]
kok = json.load(open(os.path.join(D, "voices_kokoro.json"), encoding="utf-8"))
cnt = collections.Counter()
for f in (f"{P}_voice_script.json", f"{P}_voice_script_ru.json"):
    fp = os.path.join(D, f)
    if os.path.exists(fp):
        for r in json.load(open(fp, encoding="utf-8")):
            cnt[r["speaker"]] += 1
out, fi, mi = {"NARRATOR": {"voice": "Charon", "style": ""}}, 0, 0
for sp, _ in cnt.most_common():
    if sp == "NARRATOR":
        continue
    v = (kok.get(sp) or {}).get("voice", "bm_")
    if v[1] == "f":
        out[sp] = {"voice": FEM[fi % len(FEM)], "style": ""}; fi += 1
    else:
        out[sp] = {"voice": MAL[mi % len(MAL)], "style": ""}; mi += 1
for fn in ("voices_gemini.json", "voices_gemini_en.json"):
    fp = os.path.join(D, fn)
    if os.path.exists(fp):
        print(fn, "exists, kept")
    else:
        json.dump(out, open(fp, "w", encoding="utf-8"), indent=1); print(fn, "written:", len(out), "speakers")
