#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (az.lib.ru, 1989 edition, modern spelling) with the chapter pages of ru.wikisource.org (1902 edition, old spelling, raw/do_<part>_<chapter>.html).
Normalised: letters only, ё=е, й=и, ъ ь dropped, old letters ѣ ѳ і turned into modern ones, the old endings -аго -яго -ыя -ія -ея, чорт/черт, шопот/шепот, оне/они; compound words written
together or apart count as equal. What is printed is every remaining difference (the two are different editions: most are variant readings and spellings of the two editions, which are left as
published; the scanning errors found this way are repaired in clean_source.py FIXES). Prints the differences, then 'diffs N'."""
import difflib, html, json, re, unicodedata
PN = {1: 17, 2: 13, 3: 23, 4: 12, 5: 20}


def roman(n):
    r = ""
    for v, c in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += c; n -= v
    return r


TOK = re.compile(r"[А-Яа-яЁёѢѣѲѳІіѴѵ]+(?:-[А-Яа-яЁёѢѣѲѳІіѴѵ]+)*")


def rules(w):
    t = w.replace("ѣ", "е").replace("Ѣ", "Е").replace("ѳ", "ф").replace("Ѳ", "Ф").replace("і", "и").replace("І", "И").replace("ѵ", "и").replace("Ѵ", "И")
    t = "-".join(p[:-1] if p.endswith(("ъ", "Ъ")) and len(p) > 1 else p for p in t.split("-"))
    low = t.lower()
    m = re.match(r"(без|воз|раз|из|роз|через|чрез|вз)([кпстфхцчшщ])", low)
    if m:
        i = len(m.group(1))
        t = t[:i - 1] + ("с" if t[i - 1] == "з" else "С") + t[i:]
    if len(t) > 4:
        if low.endswith("аго"): t = t[:-3] + "ого"
        elif low.endswith("яго"): t = t[:-3] + "его"
        elif low.endswith("ыя"): t = t[:-2] + "ые"
    return t


def toks(paras):
    s = " ".join(paras).lower()
    s = TOK.sub(lambda m: rules(m.group(0)), s)
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = s.replace("ё", "е").replace("й", "и").replace("ъ", "").replace("ь", "")
    return re.findall(r"[а-яa-z0-9]+", s)


def canon(t):
    t = re.sub(r"(ия|ие)$", "ие", t)
    t = re.sub(r"(ого|его)$", "ого", t)
    t = t.replace("чорт", "черт").replace("шопот", "шепот")
    return {"ея": "ее", "нея": "нее", "оне": "они", "одне": "одни", "чрез": "через", "пред": "перед"}.get(t, t)


def ws(part, ch):
    h = open(f"raw/do_{part}_{roman(ch)}.html", encoding="utf-8").read()
    h = h[h.find("mw-content-ltr mw-parser-output"):]
    k = h.find("<!--\nNewPP")
    h = re.sub(r"<table.*?</table>", "", h[:k] if k > 0 else h, flags=re.S)
    h = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    out = []
    for p in re.findall(r"<p[^>]*>(.*?)</p>", h, flags=re.S):
        t = re.sub(r"<span[^>]*pagenumber.*?</span></span>", "", p, flags=re.S)
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        t = re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip()
        if t: out.append(t)
    return out


if __name__ == "__main__":
    src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
    tot = 0
    for p in PN:
        for c in range(1, PN[p] + 1):
            a, b = toks(src[f"{roman(p)}.{c}"]), toks(ws(p, c))
            ca, cb = [canon(x) for x in a], [canon(x) for x in b]
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ca, cb, autojunk=False).get_opcodes():
                if tag == "equal" or "".join(ca[i1:i2]) == "".join(cb[j1:j2]): continue
                tot += 1
                print(f'{roman(p)}.{c}  AZ.LIB.RU[{" ".join(a[max(0, i1 - 4):i1])} <<{" ".join(a[i1:i2])}>> {" ".join(a[i2:i2 + 3])}]  WIKISOURCE[<<{" ".join(b[j1:j2])}>>]')
    print("diffs", tot)
