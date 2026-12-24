#!/usr/bin/env python3
"""raw/bldr9_old_russian_only.html -> source_old_russian.json: only the Old Russian column (class="original"), footnote marks removed; the modern
translation on the same web page is under copyright and is not kept. Compared word by word with raw/old-russian_chat_ru.html. Run in this folder."""
import re, json, html, difflib
t = open("raw/bldr9_old_russian_only.html", encoding="utf-8").read()
ps = []
for m in re.finditer(r'<p class="original">(.*?)</p>', t, re.S):
    x = re.sub(r'<a [^>]*name="_ednref[^>]*>.*?</a>', "", m.group(1), flags=re.S)
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    x = " ".join(x.split())
    if x.startswith("ПОВЕСТЬ О РЯЗАНСКОМ"):
        break
    if x:
        ps.append(x)
start = next(i for i, p in enumerate(ps) if p.startswith("Благослови, отче"))
parts, cur = [], {"part": "0", "paragraphs": []}
for p in ps[start:]:
    if p in ("I", "II", "III", "IV"):
        parts.append(cur); cur = {"part": p, "paragraphs": []}
    elif p.startswith("Мы же по силе нашей"):
        parts.append(cur); cur = {"part": "V", "paragraphs": [p]}
    else:
        cur["paragraphs"].append(p)
parts.append(cur)
# the four numbered parts of the tale; the prologue and the closing praise join parts I and IV under editorial subheadings ("§ ")
pro, one, two, three, four, praise = [q["paragraphs"] for q in parts]
# slips of the electronic copy, each checked against the second copy or the grammar of the sentence
FIX = [("тезоиме-нита", "тезоименита"), ("Аз есмь . хотя", "Аз есмь хотя"), ("прииде жа нь", "прииде на нь"), ("здѣ обрътеся", "здѣ обрѣтеся"), ("державстсвующе", "державствующе"), ("чюжиа мыслиши? Той же", "чюжиа мыслиши?» Той же")]
def fix(ps):
    for a, b in FIX:
        ps = [p.replace(a, b) for p in ps]
    # the letter yat is printed as е (as in the second copy): the book's typeface has no yat, and modern readers need none
    ps = [p.replace("ѣ", "е").replace("Ѣ", "Е") for p in ps]
    return ps
allp = " ".join(pro + one + two + three + four + praise)
assert all(a in allp for a, _ in FIX), [a for a, _ in FIX if a not in allp]
parts = [{"part": "I", "paragraphs": ["§ Пролог"] + fix(pro) + ["§ Повесть"] + fix(one)}, {"part": "II", "paragraphs": fix(two)},
         {"part": "III", "paragraphs": fix(three)}, {"part": "IV", "paragraphs": fix(four) + ["§ Похвала"] + fix(praise)}]
json.dump(parts, open("source_old_russian.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for q in parts:
    print(q["part"], len(q["paragraphs"]), sum(len(p.split()) for p in q["paragraphs"]))

def words(s):
    s = s.lower().replace("ѣ", "е").replace("ё", "е").replace("і", "и")
    return [w.rstrip("ъ") for w in re.findall(r"[а-я]+", s)]
o = html.unescape(re.sub(r"<[^>]+>", " ", open("raw/old-russian_chat_ru.html", "rb").read().decode("cp1251")))
o = re.sub(r" \d+ ", " ", o)
a, b = words(" ".join(p for q in parts for p in q["paragraphs"])), words(o)
sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
m = sum(x.size for x in sm.get_matching_blocks())
print("words", len(a), "| in the second copy too:", m, f"({m / len(a):.1%})")
