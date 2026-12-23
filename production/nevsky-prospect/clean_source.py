#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, «Невский проспект (Гоголь)») -> source_clean.json.
Wikisource prints «е» for «ё»; the ё is restored word for word from az.lib.ru (text_0090.shtml, cp1251; edition: Собрание сочинений в 7 томах, М., 1967), the two copies being the same
text token for token (10840 words). Differences found, both scan errors of az.lib.ru (the Wikisource reading is kept): «дам заметить» (Wikisource: «дал заметить»),
«купцом» (Wikisource: «Кунцом», the joiner Kunz). «камрат мой Лунц!» is kept as both copies print it. Nothing else was changed; az.lib.ru's footnote (German phrases translated) is not part of the text.
The story has no numbered sections; the parts below are made for this edition (each starts at the paragraph beginning with the given words)."""
import html, json, re
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
ps = [re.sub(r"\s+", " ", p).strip() for p in body.split("\n")]
ps = [p for p in ps if p]
az = open("raw/az_lib_ru.html", "rb").read().decode("cp1251", errors="replace")
a = az.index("<dd>&nbsp;&nbsp; Нет ничего")
az = html.unescape(re.sub(r"<[^>]+>", " ", az[a:az.index("Впервые напечатано", a)])).replace("\xa0", " ")
W = r"[^\W\d_]+(?:-[^\W\d_]+)*"
zt = re.findall(W, az)
norm = lambda s: s.lower().replace("ё", "е")
wt = [m for p in ps for m in re.findall(W, p)]
assert len(wt) == len(zt), (len(wt), len(zt))
it = iter(zt)
bad = 0
def fix(m):
    global bad
    z = next(it); w = m.group(0)
    if norm(z) != norm(w):
        bad += 1; print("differs:", w, "|", z); return w
    return z if "ё" in z.lower() and "ё" not in w.lower() else w
ps = [re.sub(W, fix, p) for p in ps]
assert bad == 2, bad
# the editor's footnote (German phrases translated) is not part of the text: the mark «1 ----» and the note paragraph are dropped
ps = [p for p in ps if not p.startswith("1 — Моя жена")]
ps = [p.replace("кухня!1 ----", "кухня!") for p in ps]
# scan errors corrected (same in both copies); every one of them is plain
FIXES = [("обращепие", "обращение"), ("Танец длиля долго", "Танец длился долго"), ("всматриваешъся", "всматриваешься"), ("в кругу своих товарищем,", "в кругу своих товарищей,"),
         ("много мужей. которые", "много мужей, которые"), ("я…- хотел", "я… — хотел")]
for f, t in FIXES:
    assert sum(p.count(f) for p in ps) == 1, f
    ps = [p.replace(f, t) for p in ps]
print(len(ps), "paragraphs")
PARTS = json.load(open("parts_def.json", encoding="utf-8"))   # [{"part": "I", "start": "first words"}, ...]
idx = []
for d in PARTS:
    k = [i for i, p in enumerate(ps) if p.startswith(d["start"])]
    assert len(k) == 1, (d, k)
    idx.append(k[0])
assert idx[0] == 0 and idx == sorted(idx)
parts = [{"part": d["part"], "paragraphs": ps[a:b]} for d, a, b in zip(PARTS, idx, idx[1:] + [len(ps)])]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
