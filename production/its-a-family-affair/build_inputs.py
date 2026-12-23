#!/usr/bin/env python3
"""It's a Family Affair: writes source_clean.json (from parse.py) and translation_en.json from en/<act>.<piece>.txt ('paragraph number|English', our translation
made with AI (Claude)). Speaker labels, scene headings and the brackets round standalone stage directions are taken from the Russian, so the two texts stay aligned."""
import glob, json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
subprocess.run([sys.executable, "parse.py"], check=True)

WHO = {"БОЛЬШОВ": "BOLSHOV", "АГРАФЕНА КОНДРАТЬЕВНА": "AGRAFENA KONDRATYEVNA", "ЛИПОЧКА": "LIPOCHKA", "ОЛИМПИАДА САМСОНОВНА": "OLIMPIADA SAMSONOVNA",
       "ПОДХАЛЮЗИН": "PODKHALYUZIN", "УСТИНЬЯ НАУМОВНА": "USTINYA NAUMOVNA", "ФОМИНИШНА": "FOMINISHNA", "ГОЛОС ФОМИНИШНЫ": "FOMINISHNA’S VOICE",
       "РИСПОЛОЖЕНСКИЙ": "RISPOLOZHENSKY", "РИСПОЛОЖЕНЖСКИЙ": "RISPOLOZHENSKY", "РИСЛОЛОЖЕНСКИИ": "RISPOLOZHENSKY", "ТИШКА": "TISHKA"}
ORD = {"первое": "I", "второе": "II", "третье": "III", "четвертое": "IV", "пятое": "V", "шестое": "VI", "седьмое": "VII", "восьмое": "VIII", "девятое": "IX",
       "десятое": "X", "одиннадцатое": "XI", "двенадцатое": "XII"}
LABEL = re.compile(r"^([А-ЯЁ][А-ЯЁ ]+)\. ")

def curly(t):
    t = re.sub(r'(^|[\s(\[—-])"', "\\1“", t).replace('"', "”")
    return t.replace("'", "’").replace("...", "…")

en = {}
for f in sorted(glob.glob("en/*.txt")):
    p = os.path.basename(f).split(".")[0]
    for line in open(f, encoding="utf-8").read().splitlines():
        if line:
            n, t = line.split("|", 1)
            assert (p, n) not in en, (p, n)
            en[p, n] = t.strip()

T, used = {}, set()
for x in json.load(open("source_clean.json", encoding="utf-8")):
    p = x["part"]
    T[p] = []
    for n, r in enumerate(x["paragraphs"], 1):
        if r.startswith("§ "):
            h = r[2:]
            T[p].append("§ " + ("Characters" if h == "Действующие лица" else "Scene " + ORD[h.split()[1]]))
            continue
        t = curly(en[p, str(n)]); used.add((p, str(n)))
        m = LABEL.match(r)
        if m:
            t = f"{WHO[m[1]]}. {t}"
        elif r.startswith("(") and r.endswith(")"):
            t = f"({t})"
        T[p].append(t)
assert used == set(en), sorted(set(en) - used)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({p: len(v) for p, v in T.items()})
