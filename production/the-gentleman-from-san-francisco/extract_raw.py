#!/usr/bin/env python3
"""raw/il_p1.html and raw/ws2.wiki -> raw/ilibrary.txt, raw/wikisource.txt (one paragraph a line), for comparison. Run with -I."""
import html, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open("raw/il_p1.html", "rb").read()
enc = "utf-8" if b'charset=utf-8' in s[:2000].lower() else "cp1251"
s = s.decode(enc, "replace")
open("raw/il_utf8.html", "w", encoding="utf-8").write(s)
body = s[s.index('<div class="title">'):s.index('<cr>')]
body = body[body.index('</div>') + 6:]
print("tags outside paragraphs:", repr(re.sub(r"<z>.*?</z>", "", body, flags=re.S).strip()))
print("tags inside:", sorted(set(re.findall(r"<[^>]+>", "".join(re.findall(r"<z>(.*?)</z>", body, flags=re.S))))))
def clean(t):
    t = re.sub(r"<sup>.*?</sup>|<a [^>]*class=\"fns[^>]*>.*?</a>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
il = [clean(x) for x in re.findall(r"<z>(.*?)</z>", body, flags=re.S)]
open("raw/ilibrary.txt", "w", encoding="utf-8").write("\n".join(il) + "\n")
w = open("raw/ws2.wiki", encoding="utf-8").read()
w = w[w.index("}}\n") + 3:w.index("''Октябрь")]
w = re.sub(r"<ref>.*?</ref>", "", w, flags=re.S)
w = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>|''|\[\[|\]\]", "", w)
ws = [re.sub(r"\s+", " ", x).strip() for x in w.split("\n")]
ws = [x for x in ws if x]
open("raw/wikisource.txt", "w", encoding="utf-8").write("\n".join(ws) + "\n")
print("paragraphs", len(il), len(ws), "words", sum(len(x.split()) for x in il), sum(len(x.split()) for x in ws))
