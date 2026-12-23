#!/usr/bin/env python3
"""raw/ru_paras.json (ru.wikisource.org, see parse_ru.py) -> source_clean.json [{"part": key, "paragraphs": [...]}] and source_fixes.json.
Only obvious scan errors are fixed (Latin look-alike letters inside Cyrillic words); each fix is listed in FIXES (and so in source_fixes.json)
and in review/ru_fixes_accepted.json after the second reading. Editors' marks of the Wikisource text of Volume Two (<...> and [...]) and the
combining stress marks of Volume One are part of the source and are kept."""
import json, os
ru = json.load(open("raw/ru_paras.json", encoding="utf-8"))
FIXES = [  # (chapter, before, after)
 ("2.I", "«Hy, не дурак ли я был доселе?", "«Ну, не дурак ли я был доселе?"),
 ("2.III", "— Ax, Константин!", "— Ах, Константин!"),
 ("2.V", "<Myразов>", "<Муразов>"), ("2.V", "старик Myразов", "старик Муразов"),
 ("2.V", "He сгорая ни честолюбьем", "Не сгорая ни честолюбьем"),
 ("2.I", "окольноcть,", "окольность,"),
]
if os.path.exists("review/ru_fixes_accepted.json"):
    FIXES += [tuple(x) for x in json.load(open("review/ru_fixes_accepted.json", encoding="utf-8"))]
log = []
for ch, a, b in FIXES:
    hit = [n for n, t in enumerate(ru[ch]) if a in t]
    assert len(hit) == 1, (ch, a, hit)
    ru[ch][hit[0]] = ru[ch][hit[0]].replace(a, b); log.append([ch, hit[0], a, b])
json.dump([{"part": k, "paragraphs": v} for k, v in ru.items()], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(v) for v in ru.values()], sum(len(p.split()) for v in ru.values() for p in v), "words;", len(log), "fixes")
