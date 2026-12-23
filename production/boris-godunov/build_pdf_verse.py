#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with verse-drama typesetting (English and Russian), from drama.json: speaker names centred in
small capitals, stage directions in italics, one printed line per verse line, a line shared between speakers set in steps.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py
(The name is the one pipeline/publish_to_site.py looks for.)"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


# the body of every play: replaces the loop over plain paragraphs
patch("""        for t in T[p]:
            if t.startswith("§ "):""", """        for t, blk in zip(T[p], [b for b in DRAMA if b["part"] == p]):
            if blk["type"] != "x":
                piece = drama_block(blk)
                ps.append(piece)
                if not t.startswith("§ "):
                    n += 1
                    for f in figs.get(n, []):
                        cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
                        alt = html.escape(ALT.get(f["art"], cap))
                        ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{alt}">' + (f"<figcaption>{html.escape(cap)}</figcaption>" if cap else "") + "</figure>")
                continue
            if t.startswith("§ "):""")
patch("""        k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])        # the opening block""",
      """        k = next(i for i, x in enumerate(ps) if 'class="sp' in x)        # the opening block""")
patch("""        parts.append(f'<section class="part{" start" if start else ""}" id="part-{p}">{fig}{body}</section>')""",
      """        parts.append(f'<section class="part start" id="part-{p}">{fig}{head + first + rest}</section>')""")

patch('GLOSSARY = [tuple(g)', '''import json as _json
DRAMA = _json.load(open(os.path.join(BASE, "drama.json"), encoding="utf-8"))[LANG]


def paren_html(t):
    return html.escape(t)


def drama_block(b):
    """one paragraph of the reading text as HTML"""
    global PREV
    k = b["type"]
    if k == "sub":
        return f'<p class="sub">{html.escape(b["t"])}</p>'
    if k == "head":
        PREV = ""
        return f'<p class="sc">{html.escape(b["t"])}</p>'
    if k == "star":
        return '<p class="star">*</p>'
    if k == "ded":
        return f'<div class="ded">{html.escape(b["t"])}</div>'
    if k == "epi":
        return '<div class="epi" lang="it">' + "".join(f"<div>{html.escape(x)}</div>" for x in b["lines"]) + f'<div class="es">{html.escape(b["src"])}</div></div>'
    if k == "dir":
        return f'<p class="dir">{paren_html(b["t"])}</p>'
    items = []
    for x in b["items"]:
        if "dir" in x:
            items.append(f'<div class="dir">{paren_html(x["dir"])}</div>')
            continue
        # a verse line shared between speakers starts where the words before it end
        before = PREV if x["cont"] else ""
        step = f'<span class="gh">{html.escape(before)} </span>' if before else ""
        t = html.escape(x["t"])
        for rem in INLINE_REM:
            t = t.replace(html.escape(rem), f"<i>{html.escape(rem)}</i>")
        if x.get("pr"):
            items.append(f'<div class="pr">{t}</div>')
            PREV = x["t"]
            continue
        long = len(before) + len(x["t"]) > MAXSTEP
        items.append(f'<div class="v far">{t}</div>' if before and long else f'<div class="v">{step}{t}</div>')
        PREV = (before + " " + x["t"]).strip() if before else x["t"]
    name = ""
    if b["name"]:
        rem = f' <span class="rem">{html.escape(b["rem"])}</span>' if b["rem"] else ""
        name = f'<div class="who"><span class="nm">{html.escape(b["name"])}</span>{rem}</div>'
    short = " short" if len(items) <= 4 else ""
    head, tail = items[:2], items[2:]
    return f'<div class="sp{short}"><div class="hd">{name}{"".join(head)}</div>{"".join(tail)}</div>'


PREV, MAXSTEP = "", 52
INLINE_REM = ["(Щелкает его по железной шапке.)", "(Читает по складам.)", "(Монахам.)", "(смотря на Варлаама)", "(Flicks his iron cap.)", "(Reads by syllables.)", "(To the monks.)", "(Looking at Varlaam.)"]
GLOSSARY = [tuple(g)''')
patch('CSS += lastpage.CSS', 'CSS += lastpage.CSS\n' + '''CSS += """
.part .sp{margin:0 0 2.4mm}
.part .sp.short,.part .sp .hd{break-inside:avoid}
.part .who{text-align:center;margin:3.2mm 0 1mm;break-after:avoid;line-height:1.25}
.part .who .nm{font-variant:small-caps;text-transform:lowercase;letter-spacing:.12em;font-size:1.12em;font-weight:600;color:#9c4a2e}
.part .who .rem{font-style:italic;font-size:.9em;color:#6b5a4a}
.part .v{padding-left:1.2em;text-indent:-1.2em;margin-left:5mm;hyphens:none;orphans:2;widows:2}
.part .v.far{text-align:right;padding-left:0;text-indent:0}
.part .v .gh{visibility:hidden}
.part div.dir,.part p.dir{font-style:italic;font-size:.9em;text-align:center;text-indent:0;color:#6b5a4a;margin:1.4mm 6mm;line-height:1.35;break-inside:avoid}
.part p.dir{break-after:avoid;margin:2.4mm 6mm}
.part p.sc{text-align:center;text-indent:0;font-size:9pt;letter-spacing:.22em;text-transform:uppercase;color:#1d2340;font-weight:600;margin:6mm 0 2mm;break-after:avoid}
.part p.sub{text-align:center;text-indent:0;font-style:italic;font-size:9pt;color:#6b5a4a;margin:0 4mm 2mm;break-after:avoid}
.part p.star{text-align:center;text-indent:0;color:#9c4a2e;margin:1.6mm 0;break-after:avoid}
.part .pr{margin:0 0 1.8mm 5mm;text-align:left;hyphens:auto}
.part div.ded{text-align:right;font-style:italic;font-size:8.6pt;line-height:1.4;color:#4a3b30;margin:0 0 4mm 30%;break-inside:avoid}
.part .epi{margin:0 0 3mm 36%;font-style:italic;font-size:8.8pt;line-height:1.4;color:#4a3b30;break-inside:avoid}
.part .epi .es{text-align:right;font-style:normal;margin-top:1mm}
"""
''')
sys.path.insert(0, PIPE)
os.environ.setdefault("BOOK_FS", "10")
os.environ.setdefault("BOOK_LH", "1.42")
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
