#!/usr/bin/env python3
"""Downloads the 45 chapters of «Юность» from ru.wikisource.org (parse output + wikitext) into raw/."""
import time, os
from fetch import api
R = [""]
def roman(n):
    s = ""
    for v, r in ((40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: s += r; n -= v
    return s
for i in range(1, 46):
    t = f"Юность (Толстой)/Глава {roman(i)}"
    p = f"raw/ch{i:02d}.html"
    if not os.path.exists(p):
        d = api(action="parse", page=t, prop="text|wikitext|revid")["parse"]
        open(p, "w", encoding="utf-8").write(d["text"]["*"]); open(f"raw/ch{i:02d}.wiki", "w", encoding="utf-8").write(d["wikitext"]["*"])
        print(i, d["revid"], len(d["wikitext"]["*"]), flush=True)
