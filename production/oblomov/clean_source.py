#!/usr/bin/env python3
"""raw/ws_chapters.json (ru.wikisource.org, «Обломов (Гончаров)», raw wikitext of the 46 chapter pages; the text of the Peskin public library) -> source_clean.json (46 chapters, keys "1.I".."4.XI")
and raw/notes_ru.json (the editors' footnotes: Russian renderings of French/Latin/German/Italian phrases; not part of the text).
Mechanical changes only: wiki markup, page template, categories removed; footnotes kept apart; no-break spaces -> ordinary spaces; italics marks removed.
Obvious scan errors fixed: FIXES below (listed in source_fixes.json)."""
import json, re
ROM = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
raw = json.load(open("raw/ws_chapters.json", encoding="utf-8"))
CH = [(1, 11), (2, 12), (3, 12), (4, 11)]
FIXES = json.load(open("raw/fixes_ru.json", encoding="utf-8")) if __import__("os").path.exists("raw/fixes_ru.json") else []   # (chapter, old, new)
src, notes, log = [], {}, []
for p, n in CH:
    for c in range(1, n + 1):
        key = f"{p}.{ROM[c]}"
        t = raw[f"Обломов (Гончаров)/Часть {p}/Глава {c}"].replace("\xa0", " ").replace("&nbsp;", " ").replace("\r", "")
        t = re.sub(r"^\{\{Отексте.*?\n\}\}\n", "", t, count=1, flags=re.S)
        t = re.split(r"\n== Примечания ==", t)[0]
        t = re.split(r"\n\[\[Категория:", t)[0]
        nts = [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"<ref[^>]*>(.*?)</ref>", t, flags=re.S)]
        t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
        t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
        t = re.sub(r"\{\{lang\|\w+\|(.*?)\}\}", r"\1", t)
        t = re.sub(r"\{\{poemx1\|\|(.*?)\|\}\}", lambda m: " ".join(l.strip() for l in m.group(1).split("\n") if l.strip()), t, flags=re.S)
        t = t.replace("Casta diva!}}", "Casta diva!")   # a stray markup bracket in 2.IV (not a text change)
        t = t.replace("'''", "").replace("''", "")
        t = re.sub(r"<br\s*/?>", " ", t)
        assert "<" not in t and "{{" not in t and "[[" not in t and "}}" not in t, (key, re.findall(r"<[^>]*>|\{\{[^}]*|\[\[[^\]]*", t)[:3])
        paras = [re.sub(r"\s+", " ", x).strip() for x in re.split(r"\n\s*\n", t)]
        paras = [x for x in paras if x and x != "----"]
        src.append({"part": key, "paragraphs": paras}); notes[key] = nts
for ch, old, new, *ix in FIXES:
    x = next(x for x in src if x["part"] == ch)
    hit = [i for i, p in enumerate(x["paragraphs"]) if old in p and (not ix or i == ix[0])]
    assert len(hit) == 1 and x["paragraphs"][hit[0]].count(old) == 1, (ch, old, hit)
    x["paragraphs"][hit[0]] = x["paragraphs"][hit[0]].replace(old, new); log.append([ch, hit[0], old, new])
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(src, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/notes_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
print(len(src), "chapters,", sum(len(x["paragraphs"]) for x in src), "paragraphs,", sum(len(re.findall(W, p)) for x in src for p in x["paragraphs"]), "RU words")
