#!/usr/bin/env python3
"""raw/ws.wiki (ru.wikisource.org «Фома Гордеев (Горький)») -> source_clean.json, source_fixes.json;
raw/pg2709.txt (H. Bernstein) -> raw/en_paras.json, raw/en_sents.json; review/in/<ch>.txt for the aligners. Run from the book folder."""
import json, re
ROM = "I II III IV V VI VII VIII IX X XI XII XIII".split()
s = open("raw/ws.wiki", encoding="utf-8").read().split("=== I ===", 1)[1].split("=== Комментарии")[0]
chs = re.split(r"\n=== [IVX]+ ===\s*\n", s); assert len(chs) == 13
look = str.maketrans("aeopcxyABEKMHOPCTX", "аеорсхуАВЕКМНОРСТХ")
log = []; ru = {}
for k, c in zip(ROM, chs):
    ru[k] = []
    for b in re.split(r"\n\s*\n", c):
        b = re.sub(r"\s+", " ", b.replace("\xa0", " ")).strip()
        if not b: continue
        def fix(m):
            w = m.group()
            if re.search("[A-Za-z]", w) and re.search("[А-Яа-яЁё]", w):
                n = w.translate(look); log.append([k, len(ru[k]), w, n]); return n
            return w
        ru[k].append(re.sub(r"[A-Za-zА-Яа-яЁё]+", fix, b))
FIXES = [("XII", "сказа Фома", "сказал Фома")]
for ch, a, b in FIXES:
    hit = [i for i, p in enumerate(ru[ch]) if a in p]
    if len(hit) == 1: ru[ch][hit[0]] = ru[ch][hit[0]].replace(a, b); log.append([ch, hit[0], a, b])
    else: print("fix not unique", ch, a, hit)
json.dump([{"part": k, "paragraphs": v} for k, v in ru.items()], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
en = open("raw/pg2709.txt", encoding="utf-8").read().replace("\r", "")
en = en[en.index("\nCHAPTER I\n"):en.index("*** END OF")]
ec = re.split(r"\nCHAPTER [IVXL]+\.?\s*\n", en)[1:]; assert len(ec) == 13
EP = {}; ES = {}
for k, c in zip(ROM, ec):
    EP[k] = [" ".join(p.split()) for p in re.split(r"\n\s*\n", c) if p.strip()]
    ES[k] = []
    for pi, p in enumerate(EP[k]):
        parts = re.split(r"(?<=[.!?…])([”’\"')\]]*)\s+(?=[“‘\"'A-Z(\[])", p)
        out = []; cur = parts[0]
        for i in range(1, len(parts), 2): out.append(cur + parts[i]); cur = parts[i + 1]
        out.append(cur)
        ES[k] += [[pi, x.strip()] for x in out if x.strip()]
    with open(f"review/in/{k}.txt", "w", encoding="utf-8") as f:
        f.write(f"CHAPTER {k}\n\n=== RUSSIAN PARAGRAPHS (index in [..]) ===\n")
        for i, p in enumerate(ru[k]): f.write(f"[{i}] {p}\n")
        f.write("\n=== ENGLISH SENTENCES (id in <..>; blank line = English paragraph break) ===\n")
        last = 0
        for i, (pi, x) in enumerate(ES[k]):
            if pi != last: f.write("\n"); last = pi
            f.write(f"<{i}> {x}\n")
json.dump(EP, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(ES, open("raw/en_sents.json", "w", encoding="utf-8"), ensure_ascii=False)
for k in ROM: print(k, len(ru[k]), "ru paras", len(ES[k]), "en sents", sum(len(p.split()) for p in ru[k]), sum(len(p.split()) for p in EP[k]))
print(sum(len(p.split()) for v in ru.values() for p in v), sum(len(p.split()) for v in EP.values() for p in v), len(log), "fixes")
