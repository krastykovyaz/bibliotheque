#!/usr/bin/env python3
"""raw/wikisource.wiki -> source_clean.json, checked against raw/feb.html (the text of the academic Complete Works, FEB). Run in this folder."""
import re, json, html, difflib
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S).replace("&nbsp;", "\xa0")   # the refs are Wikisource editors' footnotes
assert not re.search(r"\{\{|\[\[|<|''|&\w+;", body)
ps = [re.sub(r"[ \t\r]+", " ", p).strip() for p in body.split("\n") if p.strip()]
feb = open("raw/feb.html", "rb").read().decode("cp1251")
feb = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style)\b.*?</\1>|<!--.*?-->", " ", feb)))
feb = feb[feb.index("В один прекрасный"):]
feb = feb[:feb.index("помер.") + 6]
def words(t): return re.findall(r"[а-яё]+", t.lower().replace("ё", "е"))
w, wf = words(" ".join(ps)), words(feb)
print("paragraphs:", len(ps), "words:", len(w), "FEB:", len(wf), "differences:",
      [(t, " ".join(wf[a:b]), " ".join(w[c:d])) for t, a, b, c, d in difflib.SequenceMatcher(None, wf, w, autojunk=False).get_opcodes() if t != "equal"])
json.dump([{"part": "I", "paragraphs": ps}], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for n, p in enumerate(ps, 1): print(n, p[:60])
