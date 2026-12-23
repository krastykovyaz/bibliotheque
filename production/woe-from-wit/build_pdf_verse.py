#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with verse-drama typesetting (English and Russian), from drama.json: speaker names centred in small
capitals, stage directions in italics, one printed line per verse line with the printed indents of the Russian edition.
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


patch("""        for t in T[p]:
            if t.startswith("§ "):""", """        for t, blk in zip(T[p], [b for b in DRAMA if b["part"] == p]):
            ps.append(drama_block(blk))
            if not t.startswith("§ "):
                n += 1
                for f in figs.get(n, []):
                    cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
                    alt = html.escape(ALT.get(f["art"], cap))
                    ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{alt}">' + (f"<figcaption>{html.escape(cap)}</figcaption>" if cap else "") + "</figure>")
            continue
            if t.startswith("§ "):""")
patch("""        k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])        # the opening block""",
      """        k = 0        # the opening block""")
patch("""        body = (head + first + rest) if start else (f'<div class="opening">{head}{first}</div>' + rest)""",
      """        body = head + first + rest""")
patch('GLOSSARY = [tuple(g)', '''import json as _json
DRAMA = _json.load(open(os.path.join(BASE, "drama.json"), encoding="utf-8"))[LANG]


def drama_block(b):
    """one paragraph of the reading text as HTML"""
    k = b["type"]
    if k == "cast":
        return f'<div class="cast"><p class="sc">{html.escape(b["t"])}</p>' + "".join(f"<div>{html.escape(x)}</div>" for x in b["lines"]) + "</div>"
    if k == "head":
        return f'<p class="sc">{html.escape(b["t"])}</p>'
    if k == "dir":
        return f'<p class="dir">{html.escape(b["t"])}</p>'
    items = []
    for x in b["items"]:
        if "dir" in x:
            items.append(f'<div class="dir">{html.escape(x["dir"])}</div>')
        else:
            pad = min(x["ind"], 32) * 0.22
            items.append(f'<div class="v" style="margin-left:{2 + pad:.2f}em">{html.escape(x["t"])}</div>')
    name = ""
    if b["name"]:
        rem = f' <span class="rem">{html.escape(b["rem"])}</span>' if b["rem"] else ""
        name = f'<div class="who"><span class="nm">{html.escape(b["name"])}</span>{rem}</div>'
    short = " short" if len(items) <= 4 else ""
    return f'<div class="sp{short}"><div class="hd">{name}{"".join(items[:2])}</div>{"".join(items[2:])}</div>'


GLOSSARY = [tuple(g)''')
patch('CSS += lastpage.CSS', 'CSS += lastpage.CSS\n' + '''CSS += """
.part .sp{margin:0 0 2.2mm}
.part .sp.short,.part .sp .hd{break-inside:avoid}
.part .who{text-align:center;margin:3mm 0 1mm;break-after:avoid;line-height:1.25}
.part .who .nm{font-variant:small-caps;text-transform:lowercase;letter-spacing:.12em;font-size:1.12em;font-weight:600;color:#9c4a2e}
.part .who .rem{font-style:italic;font-size:.9em;color:#6b5a4a}
.part .v{padding-left:1.6em;text-indent:-1.6em;hyphens:none;orphans:2;widows:2}
.part div.dir,.part p.dir{font-style:italic;font-size:.9em;text-align:center;text-indent:0;color:#6b5a4a;margin:1.4mm 6mm;line-height:1.35;break-inside:avoid}
.part p.dir{margin:2.4mm 6mm}
.part p.sc{text-align:center;text-indent:0;font-size:9pt;letter-spacing:.22em;text-transform:uppercase;color:#1d2340;font-weight:600;margin:6mm 0 2mm;break-after:avoid}
.part .cast{font-size:.9em;line-height:1.4;margin:0 6mm 5mm}.part .cast div{margin:0 0 .6mm;padding-left:4mm;text-indent:-4mm}
"""
''')
sys.path.insert(0, PIPE)
os.environ.setdefault("BOOK_FS", "10")
os.environ.setdefault("BOOK_LH", "1.42")
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
