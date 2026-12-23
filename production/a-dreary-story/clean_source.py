#!/usr/bin/env python3
"""A Dreary Story. raw/wikisource.wiki (ru.wikisource.org "Скучная история (Чехов)", after the Complete Works, vol. 7, pp. 251-310, the text of «Северный вестник» 1889 no. 11)
-> source_clean.json (chapters I-VI as numbered by the author). Compared paragraph by paragraph and word by word with raw/az.html (az.lib.ru, same edition):
the differences are only ё/е, quote and hyphen forms, lib.ru's own glosses, a few lib.ru misprints (ко/но, страсти/страстн…, missing «и») and the two Wikisource misprints fixed here. The editors' footnotes (<ref>) and language markup are removed; nothing else is changed.
Run in this folder."""
import json, re, html, sys

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S)
body = re.sub(r"\{\{lang\|[a-z]+\|([^}]*)\}\}", r"\1", body)
body = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", body)
body = html.unescape(body.replace("&nbsp;", " "))
assert not re.search(r"\{\{|\[\[|<|''", body), re.findall(r".{20}(?:\{\{|\[\[|<|'').{20}", body)[:3]
parts = []
for line in body.split("\n"):
    line = re.sub(r"\s+", " ", line).strip()
    if not line:
        continue
    m = re.fullmatch(r"== ([IVX]+) ==", line)
    if m:
        parts.append({"part": m.group(1), "paragraphs": []}); continue
    parts[-1]["paragraphs"].append(line)
# the only fixes: obvious typing errors of the Wikisource copy (lib.ru has the right words)
FIX = [("чго их деятельностью", "что их деятельностью"), ("но светлыми радостным", "но светлым и радостным")]
for x in parts:
    for k, p in enumerate(x["paragraphs"]):
        for a, b in FIX:
            if a in p:
                x["paragraphs"][k] = p = p.replace(a, b); print("fixed:", a, "->", b)
assert [p["part"] for p in parts] == ["I", "II", "III", "IV", "V", "VI"]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")


def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace(" ", " ")
    return re.sub(r"[\s—–-]+", " ", s).strip()


def compare():
    t = open("raw/az_utf8.html", encoding="utf-8").read()
    t = t.split("Скучная история</h2>")[0] and t[t.index("<dd>&nbsp;&nbsp; Есть в России"):]
    t = t.split("</xxx7>")[0].split("<xxx7>")[0]
    out, cur = [], None
    for blk in re.split(r"<dd>", t)[1:]:
        s = html.unescape(re.sub(r"<[^>]+>", " ", blk.replace("&nbsp;", " ")))
        s = re.sub(r"\s+", " ", s).strip()
        if s:
            out.append(s)
    lib = []
    for s in out:
        lib.append(s)
    # headings are in <p> blocks inside the stream: pull them out by position
    ws = [p for x in parts for p in x["paragraphs"]]
    A = [norm(p) for p in ws]
    B = [norm(p) for p in lib if not re.fullmatch(r"[IVX]+", p)]
    print("wikisource paragraphs", len(A), "| lib.ru paragraphs", len(B))
    bad = 0
    for i, (a, b) in enumerate(zip(A, B)):
        if a != b:
            bad += 1
            if bad <= 15:
                import difflib
                sm = difflib.SequenceMatcher(None, a, b)
                print("DIFF", i, [(a[i1 - 12:i2 + 12], b[j1 - 12:j2 + 12]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"][:4])
    print("differing paragraphs:", bad)


if "--compare" in sys.argv:
    compare()
