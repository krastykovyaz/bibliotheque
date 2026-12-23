#!/usr/bin/env python3
"""Word-level comparison of source_clean.json with the second Wikisource copy (az.lib.ru text); writes differences_azlib.json. Changes nothing."""
import difflib, json, re
def words(t): return re.findall(r"[а-яa-z]+", t.lower().replace("ё", "е"))
a = [w for x in json.load(open("source_clean.json", encoding="utf-8")) for p in x["paragraphs"] if not re.match(r"[*†§]", p) for w in words(p)]
s = open("raw/version2_azlib.wiki", encoding="utf-8").read()
s = s[re.search(r"===\s*А\.\s*М\.\s*К\.", s).start():]
s = re.sub(r"<ref[^>]*?/>|<ref[^>]*>.*?</ref>|<[^>]+>|\{\{[^{}|]*\||\}\}|\{\{|^=+[^\n]*=+[ \t\r]*$", " ", s, flags=re.S | re.M)
b = words(re.sub(r"&\w+;|''+", " ", s))
m = difflib.SequenceMatcher(None, a, b, autojunk=False)
d = [{"main": " ".join(a[i:j]), "azlib": " ".join(b[k:l]), "context": " ".join(a[max(0, i - 6):i])} for t, i, j, k, l in m.get_opcodes() if t != "equal"]
json.dump(d, open("differences_azlib.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(a), len(b), "differences:", len(d), "similarity", round(m.ratio(), 4))
for x in [x for x in d if len(x["main"].split()) > 8 or len(x["azlib"].split()) > 8]: print("BIG", x["context"], "| main:", x["main"][:200], "| az:", x["azlib"][:200])
for x in d[:60]: print(x["main"][:60], "=>", x["azlib"][:60])
