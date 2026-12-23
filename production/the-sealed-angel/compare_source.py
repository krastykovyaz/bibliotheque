import re, json, html, difflib
s = open("raw/az.html", "rb").read().decode("cp1251")
s = s[s.index("<!--Section Begins-->"):]
s = s.split("<!--Section Ends-->")[0] if "<!--Section Ends-->" in s else s
s = re.sub(r"<b>(\d+)</b>", r"\n##\1\n", s)
s = re.sub(r"<dd>", "\n", s)
s = re.sub(r"<[^>]+>", "", s)
s = html.unescape(s).replace("\xa0", " ")
s = re.sub(r"\(\*\d+\)", "", s)
s = s.split("##1\n", 1)[1]
az = re.split(r"\n##\d+\n", "\n##1\n" + s)
az = [x for x in re.split(r"\n##\d+\n", s)]
mine = json.load(open("source_clean.json"))
tok = lambda t: re.findall(r"[\wёЁ]+(?:-[\wёЁ]+)*", t.replace("ё", "е").replace("Ё", "Е"))
n_diff = 0
for i, x in enumerate(mine):
    a = tok(" ".join(az[i]) if isinstance(az[i], list) else az[i].split("\n\n")[0] if False else az[i])
    b = tok(" ".join(x["paragraphs"]))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            n_diff += 1
            print(x["part"], op, "AZ:", " ".join(a[max(0,i1-4):i2+4]), "| WS:", " ".join(b[max(0,j1-4):j2+4]))
print("diffs", n_diff)
