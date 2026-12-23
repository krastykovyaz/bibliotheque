#!/usr/bin/env python3
"""«Мы» (Замятин, роман, 1920-21): raw/ws_01.html ... ws_40.html (ru.wikisource.org «Мы (Замятин)/Запись N-ая»; the text of Е. И. Замятин, Собрание сочинений в 5 т., М.: Русская книга, 2003, т. 2,
modern spelling, proofread by the Wikisource community; footnotes of the author are in the "Примечания" list of each page) -> source_clean.json.
Keys "1" ... "40" = the 40 records (Запись 1 ... 40). The second copy for comparison is az.lib.ru/z/zamjatin_e_i/text_0050.shtml (raw/lib.html, cp1251; see compare_source.py), which has lost the
formulas (the square root of minus one etc.), has line-break hyphens inside words (зна-комо) and omits a few phrases, so it is not used as the base.
What is done to the Wikisource text, and nothing else:
 - the text of each record only (the page header "Запись N-ая / Конспект: ..." goes to titles_ru.txt in tr/, the Wikisource editors' tooltips "Исправлена опечатка" and the page furniture are dropped);
 - paragraphs as on the page (a line break inside a Wikisource paragraph is a paragraph break, as in the printed book and in az.lib.ru);
 - the author's footnotes (marked by a superscript number in Wikisource, [*] in az.lib.ru) become a paragraph of their own right after the paragraph they belong to; the mark itself is dropped;
 - the horizontal rules inside records 17 and 27 (scene breaks of the book) are not text: their positions are written to "breaks_after" (a break after paragraph N);
 - the sub-headings in capitals "ВЕЧЕРОМ:" and "ПИСЬМО:" (records 18, 21, 24) get the mark "§ " (a heading line, as in the other books);
 - the date line at the end of record 40 ("<1921>"; az.lib.ru has 1920) is not part of the story and is left out;
 - FIXES below (plain scanning errors; each restores a word, none removes one)."""
import html, json, re

FIXES = [   # (record, wrong, right): each applied exactly once
    (28, "волны,бури", "волны, бури"),                           # a space dropped after the comma
    (4, "1500/10 000 000=3/20 000", "1500/10 000 000 = 3/20 000"),   # spaces round the sign of equality (typography of the fractions)
    (30, "вокруг Cолнца", "вокруг Солнца"),                      # Latin C for Cyrillic С
    (30, "вся Cолнечная", "вся Солнечная"),                      # Latin C for Cyrillic С
    (10, "Юнифь шуршала", "Юнифа шуршала"),              # «ь» for «а»; the second copy and the grammar (юнифа шуршала) agree
    (2, "— крикнул (это было", "— крикнула (это было"),          # the speaker is I-330 («она»); the second copy has «крикнула»
    (39, "брызжущие смехом, зубы", "брызжущие смехом, губы"),   # «з» for «г»: R-13's thick negro lips (the second copy and «негрогубый» in record 25 agree); the teeth are named at once after
]
SUBHEADS = {"ВЕЧЕРОМ:", "ПИСЬМО:"}


def paras(n):
    h = open(f"raw/ws_{n:02d}.html", encoding="utf-8").read()
    i = h.find('<div style="text-align: center;"><i>Запись')
    j = h.find("<!-- \nNewPP", i)
    if j < 0: j = h.find("NewPP", i)
    b = h[i:j]
    b = b[:b.rfind("</div>")]
    notes, k = [], b.find('<div class="mw-heading')
    if k >= 0:
        nb, b = b[k:], b[:k]
        notes = [html.unescape(re.sub(r"<[^>]+>", "", x)).replace("\xa0", " ").strip() for x in re.findall(r'<span class="reference-text">(.*?)</span>\s*</li>', nb, flags=re.S)]
    b = re.sub(r"<math.*?</math>", "√−1", b, flags=re.S)            # the root of minus one (MathML on the page)
    b = re.sub(r'<span class="sfrac.*?>\s*<span[^>]*>([^<]*)</span><span[^>]*>/</span><span[^>]*>([^<]*)</span></span></span>', lambda m: m.group(1) + "/" + m.group(2), b, flags=re.S)
    b = re.sub(r"<sub[^>]*>2</sub>", "₂", b)
    b = re.sub(r"<sup(?![^>]*reference)[^>]*>2</sup>", "²", b)
    b = re.sub(r'<span class="errortiptext">.*?</span>', "", b, flags=re.S)
    b = re.sub(r"<style.*?</style>", "", b, flags=re.S)
    b = re.sub(r"<hr[^>]*>", "</p><p>HRMARK</p><p>", b)
    hd = re.findall(r'<div style="text-align: center;">(.*?)</div>', b, flags=re.S)[:3]
    for _ in range(3):
        b = re.sub(r'<div style="text-align: center;">.*?</div>', "", b, count=1, flags=re.S)
    b = re.sub(r'<sup[^>]*class="reference".*?</sup>', "[FN]", b, flags=re.S)
    b = re.sub(r"<div[^>]*>", "</p><p>", b).replace("</div>", "</p><p>")
    out = []
    for t in re.split(r"</p>\s*<p>|<p>|</p>|\n", b):
        tx = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
        tx = re.sub(r"\s+", " ", tx).strip()
        if tx: out.append(tx)
    title = html.unescape(re.sub(r"<[^>]+>", "", hd[2])).strip()
    return out, notes, title


def build():
    res, titles = [], {}
    for n in range(1, 41):
        ps, notes, title = paras(n)
        titles[str(n)] = title
        out, breaks, ni = [], [], 0
        for p in ps:
            if p == "HRMARK":
                breaks.append(len(out)); continue
            if p.strip("\u200e").startswith("<") and p.endswith(">") and "1921" in p:   # the date line
                continue
            fn = p.count("[FN]")
            p = p.replace("[FN]", "").replace("‎", "")
            p = re.sub(r"\s+([,.;:!?…])", r"\1", p).strip()
            if p in SUBHEADS: p = "§ " + p
            out.append(p)
            for _ in range(fn):
                out.append(notes[ni]); ni += 1
        assert ni == len(notes), (n, ni, notes)
        for rec, bad, good in FIXES:
            if rec == n:
                hit = [i for i, p in enumerate(out) if bad in p]
                assert len(hit) == 1 and out[hit[0]].count(bad) == 1, (n, bad)
                out[hit[0]] = out[hit[0]].replace(bad, good)
        d = {"part": str(n), "paragraphs": out}
        if breaks: d["breaks_after"] = breaks
        res.append(d)
    return res, titles


if __name__ == "__main__":
    res, titles = build()
    json.dump(res, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(titles, open("konspekt_ru_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
    print("records", len(res), "paragraphs", sum(len(x["paragraphs"]) for x in res), "words", sum(len(re.findall(W, " ".join(x["paragraphs"]))) for x in res))
