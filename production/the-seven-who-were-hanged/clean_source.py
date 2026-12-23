#!/usr/bin/env python3
"""raw/az_lib_ru_text_0400.html (az.lib.ru, Леонид Андреев, «Рассказ о семи повешенных», cp1251) -> source_clean.json.
Compared word for word (compare_source.py) with ru.wikisource.org (raw/ws_00..11.wiki, a copy of the same lib.ru text): the Wikisource copy has scan/typing errors
(«кто-тс», «Myси» with Latin letters, «зовыы», «розо-веныше», broken hyphenations, a stray "_" for a dash, a lost quote mark) where lib.ru is right, so lib.ru is the base.
The story has 12 chapters numbered 1-12 by the author (with titles); they are kept as I-XII, the titles are made into names in book.json.
Typography only (no word touched): straight quotes -> « » (nested „ “), "--" -> "—", no-break spaces -> spaces, ё stays е as in the source.
The dedication «Посвящается Л. Н. Толстому» is the first paragraph of part I, marked "§ " (a heading line).
Fixes (see FIXES; the same errors are in both copies): four stray capitals in mid-sentence (Воспоминаний, Движение, Ничего, Разложения) and the hyphen in «Янсо-на».
The other change: the section mark "* * *" ending paragraph 71 of chapter 5 is dropped (it is not a word; the break is kept as the paragraph end).
No word was removed."""
import html, json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
DEDICATION = "Посвящается Л. Н. Толстому"
# the scan errors (the same in lib.ru and Wikisource): stray capitals in mid-sentence and a line-wrap hyphen; each restores the word, nothing is deleted
FIXES = [("этих Воспоминаний", "этих воспоминаний"),            # ch. 1 p. 8
         ("головы, Движение пальцев", "головы, движение пальцев"),   # ch. 3 p. 61
         ("мозгу Янсо-на", "мозгу Янсона"),                      # ch. 3 p. 70 (line-wrap hyphen left in the word)
         ("Ниночка Ничего не знает", "Ниночка ничего не знает"),  # ch. 5 p. 29
         ("зловещим видом Разложения", "зловещим видом разложения")]  # ch. 7 p. 26


def quotes(t):
    out, depth = [], 0
    for i, c in enumerate(t):
        if c != '"':
            out.append(c); continue
        prev = t[i - 1] if i else " "
        nxt = t[i + 1] if i + 1 < len(t) else " "
        opening = (prev in " —(" or i == 0 or prev == "„") and nxt not in " .,;:!?)"
        if opening:
            out.append("«" if depth == 0 else "„"); depth += 1
        else:
            depth -= 1
            out.append("»" if depth == 0 else "“")
    assert depth == 0, t[:80]
    return "".join(out)


d = open("raw/az_lib_ru_text_0400.html", "rb").read().decode("cp1251")
body = d[d.index("<!--Section Begins-->"):d.index("<b>Комментарий</b>")]
chunks = re.split(r"<h4>(.*?)</h4>", body, flags=re.S)
parts = []
for i in range(4, len(chunks), 2):               # chunks[1] is the title block, chunks[2] the dedication
    paras = []
    for p in re.split(r"<dd>", chunks[i])[1:]:
        t = html.unescape(re.sub(r"<[^>]*>", "", p)).replace("\xa0", " ")
        t = re.sub(r"\s+", " ", t).strip()
        t = re.sub(r"\s*\* \* \*$", "", t)
        t = t.replace("--", "—")
        t = quotes(t)
        for a, b in FIXES:
            t = t.replace(a, b)
        if t:
            paras.append(t)
    parts.append(paras)
assert len(parts) == 12
out = []
for r, paras in zip(ROM, parts):
    out.append({"part": r, "paragraphs": ([f"§ {DEDICATION}"] if r == "I" else []) + paras})
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
