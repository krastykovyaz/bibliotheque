#!/usr/bin/env python3
"""raw/*.wiki (ru.wikisource.org) -> source_clean.json, one part per tale. Only wiki markup is removed. The section numbers inside a tale
({{r|n}}) and the three-star breaks are kept as "§ ..." lines, which build_pdf.py sets as small centred headings."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V"}


FULL = {"II": "Сказка про храброго Зайца — длинные уши, косые глаза, короткий хвост", "III": "Сказочка про Козявочку",
        "IV": "Сказка про Комара Комаровича — длинный нос и про мохнатого Мишу — короткий хвост",
        "VI": "Сказка про Воробья Воробеича, Ерша Ершовича и весёлого трубочиста Яшу", "VII": "Сказка о том, как жила-была последняя Муха",
        "VIII": "Сказочка про Воронушку — чёрную головушку и жёлтую птичку Канарейку", "X": "Притча о Молочке, овсяной Кашке и сером котишке Мурке"}


def clean(w):
    w = w.split("<div class='text'>", 1)[1]
    w = w[:w.rindex("</div>")]
    w = re.sub(r"\{\|.*?\|\}", "", w, flags=re.S)                     # the table holding the drawn initial and the title
    w = re.sub(r"\{\{inline float\|[^{}]*\}\}", "", w)
    w = re.sub(r"\[\[File:[^\]]*\]\]", "", w)
    w = w.replace("{{fsp}}", " ").replace("{{^}}", "")
    # everything up to the rule under the title is the heading (tale number, title, subtitle)
    m = re.search(r"\{\{---[^}]*\}\}", w) or re.search(r"<(?:div|center)[^>]*>.*'''.*</(?:div|center)>", w)
    if m:
        w = w[m.end():]
    w = re.sub(r"<(?:div|center)[^>]*>\s*(?:<big>)?\s*\{\{r\|(\d)\}\}\s*(?:</big>)?\s*</(?:div|center)>", lambda m: f"\n\n§ {ROMAN[m[1]]}\n\n", w)
    w = re.sub(r"\{\{3\*d?\}\}", "\n\n§ * * *\n\n", w)
    w = re.sub(r"\{\{noindent\|1=(.*)\}\}[ \t]*$", r"\1", w, flags=re.M)
    w = re.sub(r"</?span[^>]*>", "", w)
    # a "noindent" line after a picture carries on the paragraph before the picture
    w = re.sub(r"\n\s*\{\{noindent\}\}", " ", w)
    w = w.replace("&nbsp;", " ").replace("\xa0", " ").replace("­", "")
    ps = [re.sub(r"[ \t\n]+", " ", p).strip() for p in re.split(r"\n\s*\n", w)]
    ps = [p for p in ps if p]
    for p in ps:
        assert not re.search(r"\{\{|\}\}|\[\[|<|>|''|\|", p), p
    return ps


out = []
for i, part in enumerate(PARTS):
    ps = clean(open(os.path.join(HERE, "raw", f"{i:02d}.wiki"), encoding="utf-8").read())
    if ps and ps[0] == "§ I" and "§ II" not in ps:      # a single section number is only the number of the tale
        ps = ps[1:]
    if part in FULL:                                    # the full title of the tale, as the first (heading) line
        ps = ["§ " + FULL[part]] + ps
    out.append({"part": part, "paragraphs": ps, "other_blocks": []})
json.dump(out, open(os.path.join(HERE, "source_clean.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for s in out:
    print(s["part"], len(s["paragraphs"]), sum(len(p.split()) for p in s["paragraphs"] if not p.startswith("§ ")))
