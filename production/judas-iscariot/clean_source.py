#!/usr/bin/env python3
"""Russian text of «Иуда Искариот» (Л. Андреев, 1907) -> source_clean.json (the nine numbered parts I-IX, as the author numbers them).
Base: raw/il_1..9.html = ilibrary.ru/text/1203/p.1..9 (cp1251). Checked word for word against raw/az.html = az.lib.ru/a/andreew_l_n/text_0830.shtml
(Собрание сочинений в 6 т., т. 2, М., 1990; the same text as ru.wikisource.org "Иуда Искариот (Андреев)") with compare_source.py.
Why ilibrary is the base: az.lib.ru (and Wikisource, which copies it) lost the paragraph breaks after many lines of speech and broke some paragraphs in mid-sentence;
it also has many full stops for commas («ты. Иуда»), «песню. молитву», hyphenation leftovers («серебрени-ков») and «в догорают». ilibrary's paragraphs follow the usual layout.
Fixes (the only ones, all obvious scan errors of ilibrary): see FIXES. The paragraph «— Куда он? ... на локте. Петр повернул голову ...» of part VII is cut in two
(both az.lib.ru and Wikisource have the break there). The author's dating line «24 февраля 1907 г. Капри» is not part of the text and is left out."""
import html, json, re
FIXES = [("II", "несмыкаюшимся", "несмыкающимся"), ("VI", "попа\u0301 дали", "попадали"), ("VI", "попа\u0301дали", "попадали"), ("II", "проковылял \"возле", "проковылял возле"),
         ("V", "Они? Эти трусливые собаки", "— Они? Эти трусливые собаки")]   # the dash that opens the speech is missing in ilibrary (az.lib.ru has it)
SPLITS = [("VII", "Петр повернул голову вслед ушедшему"), ("IX", "— Будь сам проклят, сатана!")]
src = []
for k in range(1, 10):
    h = open(f"raw/il_{k}.html", "rb").read().decode("cp1251", "replace")
    h = h[h.index("<h2>"):]
    part = re.search(r"<h2>([IVX]+)</h2>", h).group(1)
    paras = []
    for p in re.findall(r"<z><o></o>(.*?)</z>", h, flags=re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ")
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            paras.append(t)
    src.append({"part": part, "paragraphs": paras})
for x in src:
    ps = []
    for t in x["paragraphs"]:
        for part, old, new in FIXES:
            if part == x["part"]:
                t = t.replace(old, new)
        for part, at in SPLITS:
            if part == x["part"] and at in t:
                cut = t.index(at)
                ps += [t[:cut].strip(), t[cut:].strip()]
                break
        else:
            ps.append(t)
    x["paragraphs"] = ps
assert [x["part"] for x in src] == ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
json.dump(src, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in src], sum(len(p.split()) for x in src for p in x["paragraphs"]), "words")
