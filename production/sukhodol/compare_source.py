#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with the second copy raw/il_N.html (ilibrary.ru/text/1859, windows-1251, chapters I-X).
Prints the differences left after ё=е, dash and quote unification (variants kept from az, il's own typos, il's dropped lines)."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−\\-]+", " ", s); s = re.sub(r"[«»“”„\"']", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
S = json.load(open("source_clean.json", encoding="utf-8"))
for n, x in enumerate(S, 1):
    t = open(f"raw/il_{n}.html", "rb").read().decode("cp1251", "replace")
    ps = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", p))).strip() for p in re.findall(r"<z>(.*?)</z>", t, flags=re.S)]
    a = [w for p in x["paragraphs"] for w in norm(p)]; b = [w for p in ps if p for w in norm(p)]
    print(x["part"], len(a), len(b))
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            print("  ", tag, " ".join(a[max(0, i1 - 4):i2 + 3]), "||", " ".join(b[max(0, j1 - 4):j2 + 3]))
