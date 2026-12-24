#!/usr/bin/env python3
"""The narrator-only voice scripts (EN from translation_en.json, RU from source_clean.json): one row per paragraph, long ones cut at sentence ends."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
P = "The_Twelve_Chairs"
load = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))


def long_cut(t, lim=1500):
    out, cur = [], ""
    for x in re.split(r"(?<=[.!?…»”])\s+(?=[A-ZА-ЯЁ«“—])", t):
        if cur and len(cur) + 1 + len(x) > lim:
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    return out + [cur]


en = load("translation_en.json")
src = {c["part"]: c["paragraphs"] for c in load("source_clean.json")}
for suffix, text in (("", en), ("_ru", src)):
    rows = []
    for part in load("book.json")["parts"]:
        for n, p in enumerate(text[part], 1):
            t = re.sub(r"\s*\n\s*", " ", p[2:] if p.startswith("§ ") else p).strip()
            for piece in long_cut(t):
                rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": "NARRATOR", "text": piece})
            assert " ".join(r["text"] for r in rows if (r["part"], r["paragraph"]) == (part, n)).split() == t.split() if len(t) > 1500 else True
    json.dump(rows, open(os.path.join(HERE, f"{P}_voice_script{suffix}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(suffix or "_en", len(rows), "rows, longest", max(len(r["text"]) for r in rows), "chars,", sum(len(r["text"].split()) for r in rows), "words")
for n in ("voices_gemini.json", "voices_gemini_en.json"):
    json.dump({"NARRATOR": {"voice": "Sulafat", "style": ""}}, open(os.path.join(HERE, n), "w"), indent=1)
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"}}, open(os.path.join(HERE, "voices_kokoro.json"), "w"), indent=1)
