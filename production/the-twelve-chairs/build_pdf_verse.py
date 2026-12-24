#!/usr/bin/env python3
"""Runs ../pipeline/build_pdf.py for this book (BOOK_LANG=ru for Russian) with local changes, without editing the pipeline:
verses, signs, notices and signatures keep their lines (layout.json), the dedication is on the title page, the three parts of the
novel are marked over their first chapter and in the contents, and every chapter starts on a new page."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "pipeline")
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def swap(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)


swap('.back{page:front;break-before:page;padding-top:14mm}', """.part:not(.start){break-before:page;margin-top:0;padding-top:8mm}
.part p br{line-height:inherit}
.part p.poem{text-indent:0;text-align:left;width:fit-content;max-width:100%;margin:2.6mm auto;font-size:.93em;line-height:1.42;hyphens:manual;-webkit-hyphens:manual}
.part p.box{text-indent:0;text-align:center;margin:0 8mm;padding:.4mm 3mm;font-size:.9em;line-height:1.42;border-left:.35mm solid #d9c9a8;border-right:.35mm solid #d9c9a8;hyphens:manual;-webkit-hyphens:manual}
.part p:not(.box) + p.box{margin-top:3mm;padding-top:2mm;border-top:.35mm solid #d9c9a8}
.part p.box:has(+ p:not(.box)){margin-bottom:3mm;padding-bottom:2mm;border-bottom:.35mm solid #d9c9a8}
.part p.center{text-indent:0;text-align:center;margin:2mm 4mm;hyphens:manual;-webkit-hyphens:manual}
.part p.sig{text-indent:0;text-align:right;font-style:italic;margin:1mm 0 2mm}
.sect{text-align:center;font-size:8.4pt;letter-spacing:.16em;text-transform:uppercase;color:#9c4a2e;border-bottom:.6pt solid #c79a4a;padding-bottom:2mm;margin:0 0 5mm;break-after:avoid}
.toc{padding-top:0}
.toc li{margin:0 0 1.35mm;font-size:9.3pt;break-inside:avoid}
.toc li.sh{display:block;text-align:center;font-size:7.8pt;letter-spacing:.14em;text-transform:uppercase;color:#9c4a2e;margin:4mm 0 2.4mm;break-after:avoid}
.titlepage .ded{margin:9mm 6mm 0;font-size:10pt;font-style:italic;color:#1d2340}
.titlepage .note{margin-top:12mm}
.part p.lh{line-height:1.5;margin-left:4mm;margin-right:4mm;hyphens:manual;-webkit-hyphens:manual}
.back{page:front;break-before:page;padding-top:14mm}""")
swap('''        for t in T[p]:
            if t.startswith("§ "):       # a letter heading (its date) or a section marker
''', '''        for i_, t in enumerate(T[p]):
            st = LAYOUT.get(p, {}).get(str(i_))
            if st:
                ps.append(f'<p class="{st}">' + html.escape(t).replace("\\n", "<br>") + '</p>'); seen = True
                n += 1
            elif t.startswith("§ "):
''')
swap('head = f\'<h2>', 'sc = SECTIONS.get(p)\n        head = (f\'<div class="sect">{html.escape(sc)}</div>\' if sc else "") + f\'<h2>')
swap('''    toc = "".join(
        f\'<li>''', '''    toc = "".join(
        (f\'<li class="sh">{html.escape(SECTIONS[p])}</li>\' if p in SECTIONS else "") + f\'<li>''')
swap('<div class="rule"></div><div class="rule s"></div>', '<div class="rule"></div><div class="rule s"></div><p class="ded">{html.escape(R["dedication"] if R else B["dedication"])}</p>')
swap('content:counter(page);font-family:Lora;', 'content:counter(page);font-family:Lora,LoraL,serif;')   # digits in the Russian book
swap('COVER = "cover_ru" if LANG == "ru" else "cover"\n', '''COVER = "cover_ru" if LANG == "ru" else "cover"
LAYOUT = json.load(open(os.path.join(BASE, "layout.json"), encoding="utf-8"))
SECTIONS = (R if LANG == "ru" else B)["sections"]
''')
# pictures with lettering have a Russian twin, art/png/<name>_ru.png
swap('src="art/png/{ART[p]}.png"', 'src="art/png/{ART[p] + (\'_ru\' if LANG == \'ru\' and os.path.exists(os.path.join(BASE, \'art/png\', ART[p] + \'_ru.png\')) else \'\')}.png"')
sys.argv[0] = os.path.join(PIPE, "build_pdf.py")
os.environ["BOOK_DIR"] = HERE
exec(compile(src, sys.argv[0], "exec"), {"__name__": "__main__", "__file__": sys.argv[0]})
