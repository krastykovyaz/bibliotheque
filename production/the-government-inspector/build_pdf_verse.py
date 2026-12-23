#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with play typesetting (English and Russian), from drama.json: every speech a paragraph that begins with the
speaker's name in small capitals, stage directions in italics, scenes and acts as headings.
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
      """        k = 0        # the opening block""")
patch("""        parts.append(f'<section class="part{" start" if start else ""}" id="part-{p}">{fig}{body}</section>')""",
      """        parts.append(f'<section class="part start" id="part-{p}">{fig}{head + first + rest}</section>')""")

patch('GLOSSARY = [tuple(g)', '''import json as _json
DRAMA = _json.load(open(os.path.join(BASE, "drama.json"), encoding="utf-8"))[LANG]


def drama_block(b):
    """one paragraph of the play as HTML: a speech (name, the direction after it, the words with directions in italics), a direction, a heading, a cast line, a remark"""
    k = b["type"]
    if k == "epi":
        ls = b["t"].split(chr(10))
        return '<div class="epi">' + "".join(f"<div>{html.escape(x)}</div>" for x in ls[:-1]) + f'<div class="es">{html.escape(ls[-1])}</div></div>'
    if k == "head":
        return f'<p class="sc">{html.escape(b["t"])}</p>'
    if k == "act":
        return f'<p class="sc act">{html.escape(b["t"])}</p>'
    if k == "scene":
        return f'<p class="sc scn">{html.escape(b["t"])}</p>'
    if k == "dir":
        return f'<p class="dir">{html.escape(b["t"] if b["t"].startswith("(") else "(" + b["t"] + ")")}</p>' if False else f'<p class="dir">{html.escape(b["t"])}</p>'
    if k == "cast":
        return f'<p class="cast">{html.escape(b["t"])}</p>'
    if k == "note":
        return f'<p class="note">{html.escape(b["t"])}</p>'
    parts = []
    for x in b["items"]:
        if "dir" in x:
            parts.append(f'<i class="d">{html.escape(x["dir"])}</i>')
        else:
            parts.append(html.escape(x["t"]))
    body = " ".join(parts)
    if b["name"]:
        rem = f' <i class="d">{html.escape(b["rem"])}</i>' if b["rem"] else ""
        return f'<p class="sp"><span class="nm">{html.escape(b["name"])}</span>{rem}. {body}</p>'
    return f'<p class="sp cont">{body}</p>'


PREV, MAXSTEP = "", 52
GLOSSARY = [tuple(g)''')
patch('CSS += lastpage.CSS', 'CSS += lastpage.CSS\n' + '''CSS += """
.part p.sp{margin:0 0 1.8mm;text-indent:0;text-align:left;hyphens:auto;break-inside:avoid-page;orphans:2;widows:2}
.part p.sp.cont{margin-top:-.6mm}
.part .nm{font-variant:small-caps;text-transform:lowercase;letter-spacing:.1em;font-size:1.08em;font-weight:600;color:#9c4a2e}
.part i.d{font-style:italic;color:#6b5a4a}
.part p.dir{font-style:italic;font-size:.92em;text-align:center;text-indent:0;color:#6b5a4a;margin:2mm 6mm;line-height:1.35;break-inside:avoid}
.part p.sc{text-align:center;text-indent:0;font-size:9pt;letter-spacing:.22em;text-transform:uppercase;color:#1d2340;font-weight:600;margin:6mm 0 2mm;break-after:avoid}
.part p.sc.act{font-size:11pt;color:#9c4a2e}.part p.sc.scn{font-size:8.6pt;letter-spacing:.3em;margin:5mm 0 1mm}
.part p.cast{text-indent:-4mm;margin:0 0 1.2mm 4mm;text-align:left;hyphens:none;font-size:.96em}
.part p.note{text-indent:0;margin:0 0 2mm;text-align:justify}
.part .epi{margin:0 0 6mm 30%;font-style:italic;font-size:9.4pt;line-height:1.4;color:#4a3b30;break-inside:avoid}
.part .epi .es{text-align:right;font-style:normal;margin-top:1mm;font-size:8.4pt}
"""
''')
sys.path.insert(0, PIPE)
os.environ.setdefault("BOOK_FS", "10")
os.environ.setdefault("BOOK_LH", "1.42")
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
