#!/usr/bin/env python3
"""raw/ws_page.html (ru.wikisource.org, «Хозяин и работник (Толстой)», text of the Collected Works in 22 volumes, Moscow 1978-85) -> source_clean.json.
The story has ten numbered chapters I-X in both Wikisource and az.lib.ru (and in the English edition of the Maudes); they are kept as published.
Only HTML tags, the editing links and non-breaking spaces are removed. compare_source.py compares the result with raw/az_0290.html (az.lib.ru).
Fixes to the text: see FIXES (scan errors only)."""
import html, json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
FIXES = {      # the only changes to the Wikisource text: obvious typing/scan errors, each confirmed by the az.lib.ru copy
    "избежал запрягать": "побежал запрягать",
    "фанцузский": "французский",
    "фордыбачитъ": "фордыбачить",
    "о особенной отчетливостью": "с особенной отчетливостью",
    "подрюшник": "подбрюшник",
    "бескострочного": "бескостречного",
    "Настраивался я, видно": "Настращался я, видно",
}

h = open("raw/ws_page.html", encoding="utf-8").read()
h = h[h.find("mw-parser-output"):]
secs = re.split(r'<div class="mw-heading mw-heading3"><h3 id="([IVX]+)">', h)
# a paragraph broken in the middle of a sentence by the web page (the next one starts with a small letter): joined again
MERGE = {("III", 27), ("IV", 21), ("IV", 24)}
parts = []
for k in range(1, len(secs), 2):
    body = secs[k + 1]
    body = body.split('<div class="printfooter"')[0]
    ps = []
    for p in re.findall(r"<p>(.*?)</p>", body, re.S):
        p = html.unescape(re.sub(r"<[^>]+>", "", p)).replace(" ", " ").replace("́", "")
        p = re.sub(r"\s+", " ", p).strip()
        for a, b in FIXES.items():
            p = p.replace(a, b)
        if p:
            ps.append(p)
    for n in sorted((n for q, n in MERGE if q == secs[k]), reverse=True):
        ps[n - 1] += " " + ps.pop(n)
    parts.append({"part": secs[k], "paragraphs": ps})
assert [x["part"] for x in parts] == ROM, [x["part"] for x in parts]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
