#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with lib.ru (raw/lib_0260/0270/0280.html, windows-1251). Chapter numbers and the editors' bracketed translations are dropped
from lib.ru; ё=е, dashes, quotes, ellipsis, Latin/Cyrillic look-alikes and accents are unified. Prints the remaining differences."""
import difflib, html as H, json, re, sys, unicodedata
LOOK = str.maketrans("aceopxyAEOPCHXBKMT", "асеорхуАЕОРСНХВКМТ")      # latin -> cyrillic look-alikes (only to unify)
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[—–−-]+", " ", s); s = re.sub(r"[«»“”„\"'’`]", " ", s)
    toks = re.findall(r"\w+|[^\w\s]", s)
    toks = [t.translate(LOOK) if re.search("[а-я]", t.translate(LOOK)) and re.search("[a-z]", t) else t for t in toks]
    return [t for t in toks if t not in ("[", "]", "(", ")", "*")]
src = json.load(open("source_clean.json"))
for key, n in (("I", "0260"), ("II", "0270"), ("III", "0280")):
    s = open(f"raw/lib_{n}.html", "rb").read().decode("cp1251")
    a = s.index("Собственно произведение"); b = s.index("Section Ends") if "Section Ends" in s else s.index("Оценка")
    t = s[a:b]
    t = re.sub(r"<h4>.*?</h4>", "\n", t, flags=re.S) if key == "I" else re.sub(r"<h4>\s*<div[^>]*>\s*<p[^>]*>\s*<b>\s*\d+\s*</b>\s*</p>\s*</div>\s*</h4>", "\n", t)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<dd>", "\n", t); t = re.sub(r"<[^>]+>", "", t); t = H.unescape(t)
    # editors' translations: [..cyrillic.. ] directly after a foreign phrase; author's notes stay (they are in our text too)
    t = t.split("\n", 1)[1] if key != "I" else t
    mine = [w for x in src if x["part"].split(".")[0] == key for p in x["paragraphs"] for w in norm(re.sub(r"\[[^\]]*\]", "", p))]
    lib = norm(re.sub(r"\[[^\]]*\]", "", t))
    # drop heading words from lib.ru ("Лев Николаевич Толстой", title)
    sm = difflib.SequenceMatcher(None, mine, lib, autojunk=False)
    print("=====", key, len(mine), len(lib))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            print(tag, "|", " ".join(mine[max(0, i1 - 4):i2 + 3]), "||", " ".join(lib[max(0, j1 - 4):j2 + 3]))
