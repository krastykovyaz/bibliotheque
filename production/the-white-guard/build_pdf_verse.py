#!/usr/bin/env python3
"""The pipeline's build_pdf.py with the changes this novel needs; same arguments and environment (BOOK_LANG, BOOK_DIR, BOOK_OUT):
the dedication and epigraphs on a page before the contents; the three parts of the novel labelled above chapters I, VIII and XII and in
the contents; "§ " lines (verse, songs, inscriptions, notices) centred in italics; "*" as a centred break; no indent where a sentence
runs on after verse; a tighter contents so that twenty chapters fit one page."""
import json, os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "pipeline")
sys.path.insert(0, PIPE)
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
RU = os.environ.get("BOOK_LANG") == "ru"


def change(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)


a = src.index(".part p.lh{")
src = src[:a] + (".part p.lh{text-indent:0;text-align:center;font-style:italic;font-size:.95em;margin:0;padding:0 5mm;orphans:2;widows:2}\n"
                 ".part p:not(.lh)+p.lh{margin-top:2.4mm}.part p.lh+p:not(.lh){margin-top:2.4mm}\n"
                 ".part p.sep{text-indent:0;text-align:center;margin:3mm 0;color:#9c4a2e}\n"
                 ".part p.cont{text-indent:0}\n"
                 ".division{display:block;text-align:center;font-size:8.6pt;letter-spacing:.3em;text-transform:uppercase;color:#9c4a2e;margin:0 0 4mm}\n"
                 ".toc{padding-top:0!important}.toc h2{margin-bottom:4mm!important}.toc li{margin-bottom:1.25mm!important;font-size:9.6pt!important}\n"
                 ".toc li.div{display:block;text-align:center;font-size:7.8pt!important;letter-spacing:.26em;text-transform:uppercase;color:#6b5a4a;margin:2.4mm 0 1.6mm!important}\n"
                 ".epigraph{page:front;break-after:page;padding-top:22mm;font-size:9.8pt;line-height:1.55;font-style:italic}\n"
                 ".epigraph .ded{text-align:center;margin:0 0 20mm}.epigraph p{margin:0 0 2.2mm}.epigraph .q{margin-left:24mm}\n"
                 ".epigraph .who{text-align:right;font-style:normal;color:#6b5a4a;font-size:8.8pt;margin-bottom:12mm}") + src[src.index("\n", a):]
# page numbers: in the Russian build the Latin face is called LoraL, without it the figures fall back to a system font
change("font-family:Lora;font-size:9pt;color:#8a7762", "font-family:Lora,LoraL;font-size:9pt;color:#8a7762")
if RU:
    change('CSS = CSS.replace("font-family:Lora,Georgia,serif", "font-family:Lora,LoraL,serif")',
           'CSS = CSS.replace("font-family:Lora,Georgia,serif", "font-family:Lora,LoraL,serif").replace("font-family:LoraL,LoraL;font-size:9pt", "font-family:LoraL;font-size:9pt")')
change('<section class="toc">', '{EPIGRAPH}\n<section class="toc">')
change("""    toc = "".join(
        f'<li>""", """    toc = "".join(
        (f'<li class="div">{DIV[p]}</li>' if p in DIV else "") +
        f'<li>""")
change("""head = f'<h2>""", """head = (f'<span class="division">{DIV[p]}</span>' if p in DIV else "") + f'<h2>""")
change("""            if t.startswith("§ "):""", """            if t.strip() == "*":
                ps.append('<p class="sep">*</p>')
            elif t[:1].islower():
                ps.append(f'<p class="cont">{html.escape(t)}</p>'); n += 1; seen = True
            elif t.startswith("§ "):""")
change('("first nocap" if t.lstrip()[:1] in "—–-…"', '("first nocap" if t.lstrip()[:1] in "—–-…“‘«"')

B = json.load(open(os.path.join(HERE, "book.json"), encoding="utf-8"))
DIV = {k: v[1 if RU else 0] for k, v in B["divisions"].items()}
F = json.load(open(os.path.join(HERE, "front.json"), encoding="utf-8"))["ru" if RU else "en"]
ded, p1, p2, who, p3 = map(html.escape, F)
EPIGRAPH = (f'<section class="epigraph"><p class="ded">{ded}</p><p class="q">{p1}</p><p class="q">{p2}</p><p class="who">{who}</p>'
            f'<p class="q">{p3}</p></section>')
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"),
     {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py"), "EPIGRAPH": EPIGRAPH, "DIV": DIV})
