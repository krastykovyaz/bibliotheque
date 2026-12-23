#!/usr/bin/env python3
"""raw/ws_paras.json (ru.wikisource.org, see parse_ws.py) -> source_clean.json [{"part": "1.I", "paragraphs": [...]}] and source_fixes.json.
Mechanical: the editors' translations of foreign phrases that Wikisource/lib.ru put in curly braces ({... (фр.).}) are removed (they are not Goncharov's text; 91 braces, listed in raw/removed_notes.json);
the braces round the Russian version of Heine's poem in 5.XXIII are dropped (the verses stay). Only obvious scan errors are corrected (FIXES + review/ru_fixes_accepted.json); each is listed in source_fixes.json."""
import json, os, re
ru = json.load(open("raw/ws_paras.json", encoding="utf-8"))
FIXES = []   # (chapter, before, after[, paragraph index])
if os.path.exists("review/ru_fixes_accepted.json"):
    FIXES += [tuple(x) for x in json.load(open("review/ru_fixes_accepted.json", encoding="utf-8"))]
removed = []
NOTE = re.compile(r"\s*\{[^{}]*\((?:искаж\.\s*)?(?:фр|нем|лат|ит|англ|франц)[^{}]*\}")
for k, ps in ru.items():
    for i, p in enumerate(ps):
        for m in NOTE.findall(p): removed.append([k, i, m.strip()])
        p = NOTE.sub("", p)
        if k == "5.XXIII": p = p.lstrip("{").rstrip("}")
        ru[k][i] = re.sub(r"\s+", " ", p).strip()
rest = [(k, p) for k, ps in ru.items() for p in ps if "{" in p or "}" in p]
assert not rest, rest[:3]
json.dump(removed, open("raw/removed_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
log = []
for fx in FIXES:
    ch, a, b = fx[:3]
    hit = [fx[3]] if len(fx) > 3 else [n for n, t in enumerate(ru[ch]) if a in t]
    assert len(hit) == 1 and ru[ch][hit[0]].count(a) == 1, (ch, a, hit)
    ru[ch][hit[0]] = ru[ch][hit[0]].replace(a, b); log.append([ch, hit[0], a, b])
json.dump([{"part": k, "paragraphs": v} for k, v in ru.items()], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ru), "chapters", sum(len(v) for v in ru.values()), "paragraphs", sum(len(p.split()) for v in ru.values() for p in v), "words;", len(removed), "notes removed;", len(log), "fixes")
