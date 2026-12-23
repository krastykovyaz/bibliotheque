#!/usr/bin/env python3
"""tr/en_<act>_*.txt (hand-made English, line for line) + source_clean.json -> translation_en.json. Row format  idx|SPEAKER|line / line / line
(or idx|(direction) for a stage direction). Checks: every paragraph present once, the speaker is the right one, one English line per Russian line."""
import json, glob, re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
SP = {"1-Й ПОНТЕР": "FIRST PUNTER", "2-Й ПОНТЕР": "SECOND PUNTER", "3-Й ПОНТЕР": "THIRD PUNTER", "4-Й ПОНТЕР": "FOURTH PUNTER", "5-Й ПОНТЕР": "FIFTH PUNTER",
      "БАНКОМЕТ": "DEALER", "КНЯЗЬ": "PRINCE", "ШПРИХ": "SHPRIKH", "АРБЕНИН": "ARBENIN", "КАЗАРИН": "KAZARIN", "ИГРОКИ": "GAMBLERS",
      "1-Й ИГРОК": "FIRST GAMBLER", "2-Й ИГРОК": "SECOND GAMBLER", "СЛУГА": "SERVANT", "ХОЗЯИН": "HOST", "ХОЗЯЙКА": "HOSTESS", "НИНА": "NINA",
      "БАРОНЕССА": "BARONESS", "НЕИЗВЕСТНЫЙ": "THE UNKNOWN", "МАСКА": "MASK", "ДОКТОР": "DOCTOR", "ДАМА": "LADY", "СЛУЖАНКА": "MAID",
      "1-Й ГОСТЬ": "FIRST GUEST", "2-Й ГОСТЬ": "SECOND GUEST", "3-Й ГОСТЬ": "THIRD GUEST", "4-Й ГОСТЬ": "FOURTH GUEST", "5-Й ГОСТЬ": "FIFTH GUEST",
      "6-Й ГОСТЬ": "SIXTH GUEST", "ГОСТЬ": "GUEST", "ЧИНОВНИК": "OFFICIAL", "СТАРИК": "OLD MAN", "1-Я МАСКА": "FIRST MASK", "ИВАН": "IVAN",
      "ДАМА В ВУАЛЕ": "LADY IN A VEIL", "МНОГИЕ": "MANY", "ПЕТКОВ": "PETKOV", "ПЛЕМЯННИЦА": "NIECE"}
HEAD = {"§ Маскерад": "§ The Masquerade"}
src = json.load(open("source_clean.json", encoding="utf-8"))
tr = {}
for f in sorted(glob.glob("tr/en_*.txt")):
    for ln in open(f, encoding="utf-8").read().splitlines():
        if not ln.strip():
            continue
        part, i, rest = f.split("_")[1], *ln.split("|", 1)
        assert (part, i) not in tr, ("duplicate", part, i)
        tr[(part, i)] = rest
out, bad, fixed = {}, [], 0
for o in src:
    P = o["part"]; res = []
    for i, p in enumerate(o["paragraphs"]):
        if p.startswith("§"):
            res.append(HEAD.get(p, p.replace("Сцена", "Scene"))); continue
        r = tr.get((P, str(i)))
        if r is None:
            bad.append((P, i, "missing")); res.append(None); continue
        if p.startswith("("):
            assert r.startswith("("), (P, i, r[:40]); res.append(r); continue
        name, text = r.split("|", 1)
        ru_name = re.match(r"([^.\n]+)\.\n", p).group(1)
        if SP[ru_name] != name:
            bad.append((P, i, f"speaker {name} != {SP[ru_name]}"))
        lines = [x.strip() for x in text.split(" / ")]
        n = p.count("\n")
        if len(lines) != n:
            bad.append((P, i, f"{len(lines)} English lines vs {n} Russian"))
        res.append(name + ".\n" + "\n".join(lines))
    out[P] = res
if bad:
    for b in bad[:60]: print("PROBLEM", b)
    print(len(bad), "problems"); 
    if "--force" not in sys.argv: sys.exit(1)
out = {k: [x for x in v if x is not None] for k, v in out.items()}
json.dump(out, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written;", {k: len(v) for k, v in out.items()}, "words:", sum(len(re.findall(r"\w+", x)) for v in out.values() for x in v))
