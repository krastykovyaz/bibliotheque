#!/usr/bin/env python3
"""Writes source_clean.json (Russian, parse.py) and translation_en.json from en/I..V.txt ('paragraph number|English'), aligned one to one.
The English is our own translation; speaker names and scene headings are filled in here, so that they are always the same."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import parse
NAMES = {"Г-жа Простакова": "MRS. PROSTAKOVA", "Простаков": "PROSTAKOV", "Митрофан": "MITROFAN", "Еремеевна": "YEREMEYEVNA", "Правдин": "PRAVDIN", "Стародум": "STARODUM",
         "Софья": "SOFYA", "Милон": "MILON", "Скотинин": "SKOTININ", "Кутейкин": "KUTEIKIN", "Цыфиркин": "TSYFIRKIN", "Вральман": "VRALMAN", "Тришка": "TRISHKA", "Слуга": "SERVANT", "Камердинер": "VALET"}

def curly(s):
    s = s.replace("'", "’").replace("...", "…")
    s = re.sub(r'"(?=[^\s).,;:!?…—]|…\S)', "“", s)
    s = s.replace('"', "”")
    assert s.count("“") == s.count("”"), s
    return s

def build():
    S, K = parse.build()
    parse_json = [{"part": p, "paragraphs": S[p], "other_blocks": []} for p in parse.PARTS]
    T = {}
    for p in parse.PARTS:
        en = dict(l.rstrip("\n").split("|", 1) for l in open(f"en/{p}.txt", encoding="utf-8") if l.strip())
        en = {int(k): v for k, v in en.items()}
        T[p] = []
        for i, ((kind, who), ru) in enumerate(zip(K[p], S[p])):
            if kind == "H" and i not in en:
                n = ru.split()[-1]
                T[p].append("§ The Last Scene" if n == "последнее" else f"§ Scene {n}")
                continue
            e = curly(en.pop(i))
            if kind == "D":
                e = f"({e})" if ru.startswith("(") else e
            elif kind == "S":
                m = re.match(r"^(\((?:[^()]|\([^()]*\))*\))(\.?)\s*(.*)$", e)
                if m:
                    e = f"{NAMES[who]} {m[1]}{m[2]}{'' if m[3].startswith('…') else ' '}{m[3]}"
                else:
                    e = f"{NAMES[who]}. {e}"
            T[p].append(e)
        assert not en, (p, en)
    return parse_json, T

if __name__ == "__main__":
    ru, T = build()
    for x in ru:
        assert len(x["paragraphs"]) == len(T[x["part"]])
    json.dump(ru, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({p: len(T[p]) for p in T})
