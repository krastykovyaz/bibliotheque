#!/usr/bin/env python3
"""One spelling for every name across the 45 translated chapters (run once; safe to run again)."""
import json, re, glob
MAP = {"Varenika": "Varenka", "Vasika": "Vaska", "Nicolinka": "Nikolenka", "Lubov": "Lyubov", "Sergievna": "Sergeyevna", "Sophia Ivanovna": "Sofya Ivanovna",
       "Vassilievna": "Vasilyevna", "Vassilievitch": "Vasilyevich", "Vassilitch": "Vasilyich", "Irtenieff": "Irtenev", "Bartenieff": "Bartenev", "Mordenieff": "Mordenev",
       "Tenieff": "Tenyev", "Shaposnikoff": "Shaposhnikov", "Rozonoff": "Rozanov", "Bezobiedoff": "Bezobedov", "Zhukoff": "Zhukov", "Petrovitch": "Petrovich",
       "Nicolaevitch": "Nikolaevich", "Alexandrovitch": "Alexandrovich", "Harlampitch": "Kharlampych", "Mytishtchi": "Mytishchi", "Yakovlevitch": "Yakovlevich"}
n = 0
for f in sorted(glob.glob("tr/ch*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for i, p in enumerate(d):
        for a, b in MAP.items():
            p, k = re.subn(r"\b" + a + r"(?![a-z])", b, p); n += k
        d[i] = p
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "replacements")
