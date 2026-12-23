#!/usr/bin/env python3
"""source_clean.json from raw/libru_text_0070.html (az.lib.ru, D. V. Grigorovich, «Гуттаперчевый мальчик», OCR A. Krupin, 2002; public domain).
No word is rewritten. Typography: "--" -> "—", straight quotes -> «». Only the obvious OCR slips listed in FIX are corrected
(checked against the copies of the text shown on litres.ru / mybook.ru). Run in this folder."""
import html, json, re

t = open("raw/libru_text_0070.html", "rb").read().decode("cp1251")
t = t[t.index("Собственно произведение"):]
t = t[t.index(">") + 1:]
t = re.sub(r"<!--.*?(-->|$)", "", t, flags=re.S)
t = re.sub(r"</?(font|i|b|span|u|sup|sub|a|em|strong)\b[^>]*>", "", t).replace("\n", " ")
t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
L = [x for x in (re.sub(r"[ \xa0\t\r]+", " ", l).strip() for l in t.split("\n")) if x]
L = L[L.index("Гуттаперчевый мальчик") + 2:]               # after the title and the OCR line
L = L[:next(i for i, x in enumerate(L) if x.startswith("Комментарии"))]     # the site's footer
s = "\n".join(L)

FIX = [  # (as in the file, corrected, how many times)
    ("на его рассчитывать", "на него рассчитывать", 1),
    ("нарумяненный, С перпендикулярно", "нарумяненный, с перпендикулярно", 1),
    ("мальчик был только, его воспитанником", "мальчик был только его воспитанником", 1),
    (" в .мастерской", " в мастерской", 1),
    ('владения "мужского пола.', 'владения "мужского пола".', 1),
    ("был. особенно", "был особенно", 1),
    ("С тех Пор", "С тех пор", 1),
    ("((смеялась", "смеялась", 1),
    ("расскажешь!.,", "расскажешь!..", 1),
    ("все это\nУ отдала", "все это отдала", 1),
    ("Ти crois", "Tu crois", 1),
    ("самого невинного характера, Граф", "самого невинного характера. Граф", 1),
    ("то другую, Меланхолия", "то другую. Меланхолия", 1),
    ("ложу в цирке. ,", "ложу в цирке.", 1),
    ("большими, бабочками", "большими бабочками", 1),
    ("Эдуардс", "Эдвардс", 1),
    ('"Как? Что? За кого? -- послышалось', '"Как? Что? За кого?" -- послышалось', 1),
    ("мисс Блике", "мисс Бликс", None),
    ("Мисс Блике", "Мисс Бликс", None),
]
for old, new, n in FIX:
    found = s.count(old)
    assert found and (n is None or found == n), (old, found)
    s = s.replace(old, new)
assert "Блике" not in s
s = s.replace("--", "—")
head, rest = s.split("\nI\n", 1)          # the epigraph runs over three lines
s = head.replace("\n", " ") + "\nI\n" + rest
s = re.sub(r'"([^"\n]*)"', r"«\1»", s)
assert '"' not in s

epi, body = s.split("\nI\n", 1)
chunks = re.split(r"\n(II|III|IV|V|VI|VII)\n", "\n" + body)
parts = [{"part": "I", "paragraphs": ["§ " + " ".join(epi.split("\n"))] + [x for x in chunks[0].split("\n") if x]}]
for name, text in zip(chunks[1::2], chunks[2::2]):
    parts.append({"part": name, "paragraphs": [x for x in text.split("\n") if x]})
assert [p["part"] for p in parts] == ["I", "II", "III", "IV", "V", "VI", "VII"]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([(p["part"], len(p["paragraphs"])) for p in parts], sum(len(x.split()) for p in parts for x in p["paragraphs"]), "words")
