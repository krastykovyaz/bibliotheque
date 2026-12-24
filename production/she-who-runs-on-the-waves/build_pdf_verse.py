#!/usr/bin/env python3
"""The pipeline's build_pdf.py with three changes for this book; same arguments and environment (BOOK_LANG, BOOK_DIR, BOOK_OUT …):
the epigraph on a page of its own before the contents; verse lines and the inscription (paragraphs "§ …") set in italics, not as
small-caps headings; the epilogue headed by the word itself instead of its part key "E"."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "pipeline")
sys.path.insert(0, PIPE)
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def change(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)


a = src.index(".part p.lh{")
src = src[:a] + (".part p.lh{text-indent:0;text-align:center;font-style:italic;margin:0;orphans:2;widows:2}\n"
                 ".part p:not(.lh)+p.lh{margin-top:3mm}.part p.lh+p:not(.lh){margin-top:3mm}\n"
                 ".epigraph{page:front;break-after:page;padding:52mm 4mm 0 26mm;font-style:italic;font-size:10pt;line-height:1.55}\n"
                 ".epigraph p{margin:0 0 3mm}.epigraph .who{text-align:right;font-style:normal;color:#6b5a4a;font-size:9pt}") + src[src.index("\n", a):]
change('<section class="toc">', '{EPIGRAPH}\n<section class="toc">')
change('head = f\'<h2><span class="num">{p}</span><span class="name">{html.escape(NAMES[p])}</span></h2>\'',
       'head = (f\'<h2><span class="num">{html.escape(NAMES[p])}</span></h2>\' if p == "E" else f\'<h2><span class="num">{p}</span><span class="name">{html.escape(NAMES[p])}</span></h2>\')')
change('<span class="n">{p}</span>', '<span class="n">{"" if p == "E" else p}</span>')
change('if t in PARTS and', 't = "E" if t == NAMES.get("E") else t\n                    if t in PARTS and')
change('("first nocap" if t.lstrip()[:1] in "—–-…"', '("first nocap" if t.lstrip()[:1] in "—–-…“"')

E = {"en": ("It is Désirade … O Désirade, how little we rejoiced in you when your slopes, overgrown with manchineel woods, rose out of the sea.", "L. Chadourne"),
     "ru": ("Это Дезирада… О Дезирада, как мало мы обрадовались тебе, когда из моря выросли твои склоны, поросшие манцениловыми лесами.", "Л. Шадурн")}
text, who = E["ru" if os.environ.get("BOOK_LANG") == "ru" else "en"]
EPIGRAPH = f'<section class="epigraph"><p>{text}</p><p class="who">{who}</p></section>'
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"),
     {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py"), "EPIGRAPH": EPIGRAPH})
