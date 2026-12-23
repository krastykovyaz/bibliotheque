#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with play typesetting (English and Russian), from drama.json: the speaker's name in small capitals run in
before the speech, stage directions in italics (inside a speech in brackets, standing alone centred), the cast list under the first act.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py   (the name is the one pipeline/publish_to_site.py looks for)"""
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
            if True:
                piece = drama_block(blk)
                if piece:
                    ps.append(piece)
                if not t.startswith("§ "):
                    n += 1
                    for f in figs.get(n, []):
                        cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
                        alt = html.escape(ALT.get(f["art"], cap))
                        ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{alt}">' + (f"<figcaption>{html.escape(cap)}</figcaption>" if cap else "") + "</figure>")
                continue
            if t.startswith("§ "):""")
patch("""        k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])""", """        k = 0""")
patch('GLOSSARY = [tuple(g)', '''import json as _json
DRAMA = _json.load(open(os.path.join(BASE, "drama.json"), encoding="utf-8"))[LANG]


def drama_block(b):
    k = b["type"]
    e = html.escape
    if k == "head":
        if b["t"] in ("The Three Sisters", "Три сестры") or b["t"].lower().startswith(("a drama", "драма")):
            return ""                       # the title page says it already
        return f'<p class="sc">{e(b["t"])}</p>'
    if k == "cast":
        return f'<p class="cast">{e(b["t"])}</p>'
    if k == "dir":
        return f'<p class="dir">{e(b["t"])}</p>'
    out = f'<span class="nm">{e(b["name"])}.</span> ' if b.get("name") else ''
    parts = []
    for x in b["items"]:
        parts.append(e(x["s"]) if "s" in x else f'<i class="d">({e(x["d"].rstrip("."))}.)</i>' if x["d"].endswith(".") else f'<i class="d">({e(x["d"])})</i>')
    return f'<p class="sp{"" if out else " cont"}">{out}{" ".join(parts)}</p>'


GLOSSARY = [tuple(g)''')
patch('CSS += lastpage.CSS', 'CSS += lastpage.CSS\n' + '''CSS += """
.part p.sp{text-indent:0;margin:0 0 1.6mm;text-align:left;hyphens:manual;orphans:2;widows:2}
.part p.sp .nm{white-space:nowrap;font-variant:small-caps;text-transform:lowercase;letter-spacing:.1em;font-weight:600;color:#9c4a2e}
.part p.sp .d,.part p.dir{font-style:italic;color:#6b5a4a}
.part p.dir{text-indent:0;text-align:center;font-size:.92em;margin:2.2mm 6mm;line-height:1.35}
.part p.cast{text-indent:0;text-align:center;margin:0 0 .6mm;font-size:.92em}
.part p.sc{text-align:center;text-indent:0;font-size:9pt;letter-spacing:.22em;text-transform:uppercase;color:#1d2340;font-weight:600;margin:5mm 0 2mm;break-after:avoid}
"""
''')
sys.path.insert(0, PIPE)
os.environ.setdefault("BOOK_FS", "10")
os.environ.setdefault("BOOK_LH", "1.42")
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
