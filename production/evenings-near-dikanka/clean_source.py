#!/usr/bin/env python3
"""raw/*.wiki (ru.wikisource.org) -> source_clean.json + styles.json. Words are not changed: only wiki markup, page headers, editors' notes and
categories are removed. Gogol's own footnotes are kept as a paragraph "(...)" after the paragraph; verse keeps its line breaks ("\\n");
chapter heads are "§ I". styles.json lists which paragraphs are epigraph / verse / sign / glossary / break (used by build_pdf_verse.py)."""
import json, re

R = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI".split()
PARTS = [("I", ["pr1"]), ("II", [f"soro_{i:02d}" for i in range(1, 14)]), ("III", ["ivan"]), ("IV", [f"may_{i:02d}" for i in range(1, 7)]),
         ("V", ["gram"]), ("VI", ["pr2"]), ("VII", ["mest"]), ("VIII", ["shp"]), ("IX", ["mesto"])]
SUB = "Быль, рассказанная дьячком ***ской церкви"
MAY = ["Ганна", "Голова", "Неожиданный соперник. Заговор", "Парубки гуляют", "Утопленница", "Пробуждение"]
WRAPPED = {"mest", "shp"}          # these pages are hard-wrapped: a blank line ends a paragraph
notes = []


def body(name):
    t = open(f"raw/{name}.wiki", encoding="utf-8").read()
    i = t.index("{{Отексте"); d, k = 0, i
    while True:                      # the header template, braces balanced
        m = re.compile(r"\{\{|\}\}").search(t, k); d += 1 if m.group() == "{{" else -1; k = m.end()
        if d == 0: break
    t = t[k:]
    t = re.sub(r"\n----\s*|\{\{примечания\}\}", "\n", t)
    t = re.split(r"\n==\s*Примечания\s*==|\n\[\[Категория", t)[0]
    return t


def inline(s):
    s = re.sub(r"\{\{(?:langi?|nobr|nowrap)\|(?:[a-z]{2}\|)?([^{}|]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{(?:lang|langi)\|[a-z]{2}\|([^{}]*)\}\}", r"\1", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = s.replace("'''", "").replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ")
    s = re.sub(r"</?(?:div|p|span|center|big|small)\b[^>]*>", "", s)
    return " ".join(s.split())


def verse(s):
    """A poem -> list of stanzas, lines joined with \\n."""
    s = re.sub(r"\{\{(?:lang|langi)\|[a-z]{2}\|", "", s).replace("}}", "")
    s = re.sub(r"<br\s*/?>", "\n", s)
    out = []
    for st in re.split(r"\n\s*\n", s.strip("\n")):
        ls = [inline(re.sub(r"^:+", "", l)) for l in st.split("\n")]
        ls = [l for l in ls if l]
        if ls: out.append("\n".join(ls))
    return out


def page(name):
    t = body(name)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    out = []                          # (text, style)

    def ref(m):
        x = m.group(1)
        if "Впервые" in x or "лат." in x:
            return ""
        notes.append(inline(x))
        return f"\x00{len(notes) - 1}\x00"
    t = re.sub(r"<ref>(.*?)</ref>", ref, t, flags=re.S)
    blocks = []

    def keep(kind, lines):
        blocks.append((kind, lines)); return f"\n\n\x01{len(blocks) - 1}\x01\n\n"

    def epi(m):
        parts = m.group(1)
        pm = re.search(r"<poem>(.*?)</poem>", parts, re.S)
        if pm:
            text, rest = verse(pm.group(1)), parts[pm.end():].lstrip().lstrip("|")
        else:
            a = parts.split("|")
            if a[0].startswith("{{lang"):
                e = parts.index("}}") + 2; text, rest = [inline(parts[:e]) + inline(parts[e:].split("|")[0])], "|".join(parts[e:].split("|")[1:])
            else:
                text, rest = [inline(a[0])], "|".join(a[1:])
        src = inline(rest.split("|")[0])
        return keep("epi", [(x, "epi") for x in text] + ([(src, "sign")] if src else []))
    # {{Эпиграф2|text|source|width}} with balanced braces
    while (m := re.search(r"\{\{[Ээ]пиграф2\|", t)):
        d, k = 1, m.end()
        while d:
            n = re.compile(r"\{\{|\}\}").search(t, k); d += 1 if n.group() == "{{" else -1; k = n.end()
        class M:
            def group(self, _, s=t[m.end():k - 2]): return s
        t = t[:m.start()] + epi(M()) + t[k:]
    t = re.sub(r"\{\{poemx1\|\|(.*?)\|\}\}", lambda m: keep("v", [(x, "verse") for x in verse(m.group(1))]), t, flags=re.S)
    t = re.sub(r"<poem[^>]*>(.*?)</poem>", lambda m: keep("v", [(x, "verse") for x in verse(m.group(1))]), t, flags=re.S)
    t = re.sub(r"\{\|.*?Гопа́к.*?\|\}", "<p> Гопа́к, Горлица, малороссийские танцы.\n", t, flags=re.S)
    t = re.sub(r"\{\{right\|(.*?)\}\}", lambda m: keep("s", [(inline(m.group(1)), "sign")]), t)
    t = t.replace("{{***}}", keep("b", [("* * *", "break")]))
    t = re.sub(r"\n====[^\n]*====", "\n\n" + keep("s", [(SUB, "sub")]), t)
    t = re.sub(r"\{\{heading\|7\|[^}]*\}\}", "", t)
    t = re.sub(r"\{\{heading\|5\|([^}]*)\}\}", lambda m: keep("s", [(inline(m.group(1)), "sub")]), t)
    t = re.sub(r"\n===\s*([IVX]+)\.?\s*([^=\n]*?)\s*===", lambda m: f"\n\n§ {m.group(1)}" + (f". {m.group(2)}" if m.group(2) else "") + "\n\n", "\n" + t)
    chunks = re.split(r"\n\s*\n", t) if name in WRAPPED else t.split("\n")
    for c in chunks:
        c = c.strip()
        if not c: continue
        if (m := re.fullmatch("\x01(\\d+)\x01", c)):
            out += blocks[int(m.group(1))][1]; continue
        style = None
        if c.startswith((":", "<p>")) and name.startswith("pr"):
            style = "gloss"; c = c.lstrip(": ")
        ids = [int(x) for x in re.findall("\x00(\\d+)\x00", c)]
        c = inline(re.sub("\x00\\d+\x00", "", c))
        if c: out.append((c, style))
        out += [("(" + notes[i] + ")", "note") for i in ids]
    return out


res, styles = [], {}
for rom, files in PARTS:
    ps = []
    if rom == "V": ps.append((SUB, "sub"))
    for n, f in enumerate(files):
        if rom == "II": ps.append((f"§ {R[n]}", None))
        if rom == "IV": ps.append((f"§ {R[n]}. {MAY[n]}", None))
        if rom == "IV" and n == 0:
            m = re.search(r"Эпиграф2\|\{\{lang\|uk\|(.*?)\}\}", open("raw/may.wiki", encoding="utf-8").read(), re.S)
            ps.insert(0, (inline(m.group(1)) + ".", "epi"))
        ps += page(f)
    res.append({"part": rom, "paragraphs": [p for p, _ in ps]})
    styles[rom] = {str(i): s for i, (_, s) in enumerate(ps) if s}
    all_ = "\n".join(p for p, _ in ps)
    bad = re.findall(r".{0,30}(?:\{|\}|<|>|\[\[|\]\]|\||\x00|\x01|==|&\w+;).{0,30}", all_)
    assert not bad, (rom, bad[:8])
json.dump(res, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(styles, open("styles.json", "w", encoding="utf-8"), ensure_ascii=False)
W = r"[^\W\d_]+(?:[-’'\u0301][^\W\d_]+)*"
for x in res:
    print(x["part"], len(x["paragraphs"]), len(re.findall(W, " ".join(x["paragraphs"]))))
print("total", sum(len(re.findall(W, " ".join(x["paragraphs"]))) for x in res), "| notes", notes)
