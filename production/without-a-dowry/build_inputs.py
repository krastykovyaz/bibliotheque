#!/usr/bin/env python3
"""Without a Dowry: writes source_clean.json (from parse.py) and translation_en.json from en/<act>.txt ('paragraph number|English', our translation made with
AI (Claude)). Speaker labels, scene headings and the brackets round stage directions are taken from the Russian, so the two texts stay aligned."""
import json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, "parse.py"], check=True)

WHO = {"ОГУДАЛОВА": "OGUDALOVA", "ОТУДАЛОВА": "OGUDALOVA", "ЛАРИСА": "LARISA", "КАРАНДЫШЕВ": "KARANDYSHEV", "КАРАНДАШЕВ": "KARANDYSHEV", "ПАРАТОВ": "PARATOV", "ПИРАТОВ": "PARATOV",
       "КНУРОВ": "KNUROV", "ВОЖЕВАТОВ": "VOZHEVATOV", "РОБИНЗОН": "ROBINSON", "ГАВРИЛО": "GAVRILO", "ИВАН": "IVAN", "ИЛЬЯ": "ILYA", "ВСЕ": "ALL",
       "ЕВФРОСИНЬЯ ПОТАПОВНА": "YEFROSINIA POTAPOVNA", "ЕВФРОСИНЬЯ ПОТАПВНА": "YEFROSINIA POTAPOVNA", "ВОЖЕВАТОВ И РОБИНЗОН": "VOZHEVATOV AND ROBINSON",
       "ПАРАТОВ, ВОЖЕВАТОВ И РОБИНЗОН": "PARATOV, VOZHEVATOV AND ROBINSON"}
ORD = {"первое": "I", "второе": "II", "третье": "III", "четвертое": "IV", "пятое": "V", "шестое": "VI", "седьмое": "VII", "восьмое": "VIII", "девятое": "IX", "десятое": "X",
       "одиннадцатое": "XI", "двенадцатое": "XII", "тринадцатое": "XIII", "четырнадцатое": "XIV"}
LABEL = re.compile(r"^([А-Я][А-Я ,]+)\. ")
T = {}
for x in json.load(open("source_clean.json", encoding="utf-8")):
    p = x["part"]
    en = dict(l.split("|", 1) for l in open(f"en/{p}.txt", encoding="utf-8").read().splitlines() if l)
    T[p], used = [], set()
    for n, r in enumerate(x["paragraphs"], 1):
        if r.startswith("§ "):
            h = r[2:]
            T[p].append("§ " + ({"Действующие лица": "Characters", "Лица": "Characters"}.get(h) or "Scene " + ORD[h.split()[1]]))
            continue
        t = en[str(n)].strip(); used.add(str(n))
        m = LABEL.match(r)
        if m:
            d = re.match(r"^\(([^()]*)\)", r[m.end():])          # a direction right after the name: written 'direction. words' in en/
            if d:
                head, _, rest = t.partition(". ")
                assert rest and head[0].islower(), (p, n, t)
                t = f"({head}) {rest}"
            t = f"{WHO[m[1]]}. {t}"
        elif r.startswith("(") and r.endswith(")"):
            t = f"({t})"
        T[p].append(t)
    assert used == set(en), (p, set(en) - used)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({p: len(v) for p, v in T.items()})
