#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (Wikisource, 1967 edition) with raw/ilibrary_p1.html + p2.html (ilibrary.ru, cp1251). Prints the differences after ё=е and
dash/quote unification. ilibrary modernises some spellings; those differences are not errors of the Wikisource text."""
import difflib, html, json, re, sys
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
def il(f):
    t = open(f, "rb").read().decode("cp1251", "replace")
    m = re.search(r"Портрет\s*(?:<[^>]*>\s*)*Часть I|Нигде не останавливалось", t)
    return t
txt = ""
for f in ("raw/ilibrary_p1.html", "raw/ilibrary_p2.html"):
    t = il(f)
    s = t.find("Нигде не останавливалось") if "p1" in f else t.find("Множество карет")
    e = t.find("</td>", s) if False else len(t)
    body = t[s:]
    body = re.split(r"(?i)<!--\s*/?\s*(?:конец|end)|class=\"?(?:pager|navig)", body)[0]
    paras = re.findall(r"<p\b[^>]*>(.*?)</p>", t[s - 10:], re.S) or [body]
    txt += " ".join(paras) + " "
txt = html.unescape(re.sub(r"<[^>]+>", " ", txt))
b = norm(txt)
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences")
