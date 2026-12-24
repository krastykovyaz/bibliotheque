#!/usr/bin/env python3
"""The two voice scripts: one narrator, one row per paragraph, the first row announces the book, each part starts with its heading.
The texts are copied unchanged (asserted). Run after make_book_json.py, in this folder."""
import json
B = json.load(open("book.json", encoding="utf-8"))
RU = {r["part"]: r["paragraphs"] for r in json.load(open("source_clean.json", encoding="utf-8"))}
EN = json.load(open("translation_en.json", encoding="utf-8"))
for name, T, title, names, word in (("In_Bad_Company_voice_script.json", EN, "In Bad Company. A story by Vladimir Korolenko.", B["names"], "Part"),
                                    ("In_Bad_Company_voice_script_ru.json", RU, "В дурном обществе. Повесть Владимира Короленко.", B["ru"]["names"], "Глава")):
    rows = [{"part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": title}]
    for n, p in enumerate(B["parts"], 1):
        rows.append({"part": p, "paragraph": 0, "speaker": "NARRATOR", "text": f"{word} {n}. {names[p]}."})
        rows += [{"part": p, "paragraph": i, "speaker": "NARRATOR", "text": t} for i, t in enumerate(T[p], 1)]
    rows = [{"id": i, **r} for i, r in enumerate(rows, 1)]
    assert [r["text"] for r in rows if r["paragraph"]] == [t for p in B["parts"] for t in T[p]]
    json.dump(rows, open(name, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, len(rows), "rows")
json.dump({"NARRATOR": {"voice": "Charon", "style": ""}}, open("voices_gemini.json", "w"), indent=1)
