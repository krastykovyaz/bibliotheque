#!/usr/bin/env python3
"""A Profitable Position: writes source_clean.json (from parse.py) and translation_en.json from en/<act>.txt ('paragraph number|English', our translation made with
AI (Claude)). Speaker labels and scene headings are taken from the Russian, so the two texts stay aligned."""
import json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, "parse.py"], check=True)

WHO = {"ВЫШНЕВСКИЙ": "VYSHNEVSKY", "ВЫШНЕВСКАЯ": "VYSHNEVSKAYA", "ЖАДОВ": "ZHADOV", "ЮСОВ": "YUSOV", "БЕЛОГУБОВ": "BELOGUBOV", "АНТОН": "ANTON",
       "КУКУШКИНА": "KUKUSHKINA", "ЮЛИНЬКА": "YULINKA", "ПОЛИНА": "POLINA", "СТЕША": "STESHA", "МЫКИН": "MYKIN", "ДОСУЖЕВ": "DOSUZHEV", "ГРИГОРИЙ": "GRIGORY",
       "ВАСИЛИЙ": "VASILY", "1-Й ЧИНОВНИК": "FIRST CIVIL SERVANT", "2-Й ЧИНОВНИК": "SECOND CIVIL SERVANT", "1-Й И 2-Й ЧИНОВНИКИ": "FIRST AND SECOND CIVIL SERVANTS",
       "ПОЛИНА И ЮЛИНЬКА": "POLINA AND YULINKA"}
ORD = {"первое": "I", "второе": "II", "третье": "III", "четвертое": "IV", "пятое": "V", "шестое": "VI", "седьмое": "VII", "восьмое": "VIII", "девятое": "IX", "десятое": "X",
       "одиннадцатое": "XI", "двенадцатое": "XII", "тринадцатое": "XIII"}
LABEL = re.compile(r"^([0-9А-Я][0-9А-Я \-]*(?: И [0-9А-Я \-]+)?)\. ")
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
        if m and m[1] in WHO:
            t = f"{WHO[m[1]]}. {t}"
        else:
            assert r.startswith("(") == t.startswith("("), (p, n, r[:60], t[:60])
        T[p].append(t)
    assert used == set(en), (p, set(en) - used)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({p: len(v) for p, v in T.items()})
