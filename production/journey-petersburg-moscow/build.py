#!/usr/bin/env python3
"""pipeline/build_pdf.py with three additions for this book, applied in memory (the pipeline file is not changed): verse keeps its lines,
subheadings keep the drop capital off verse, and Radishchev's footnotes are set small. BOOK_LANG=ru for the Russian edition."""
import os, sys
sys.dont_write_bytecode = True
import run_pipe_lib
path = os.path.abspath("../pipeline/build_pdf.py")
src = open(path, encoding="utf-8").read()

def patch(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)

patch('            else:\n                ps.append(', '''            elif "\\n" in t:
                ps.append('<p class="verse">' + "<br>".join(html.escape(x) for x in t.split("\\n")) + "</p>"); seen = True
                n += 1
                for f in figs.get(n, []):
                    cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
                    ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}</figcaption></figure>')
            elif t.startswith(("* ", "† ")):
                ps.append(f'<p class="fn">{html.escape(t)}</p>')
                n += 1
                for f in figs.get(n, []):
                    cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
                    ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{html.escape(cap)}"><figcaption>{html.escape(cap)}</figcaption></figure>')
            else:
                ps.append(''')
patch('.back{page:front;break-before:page;padding-top:14mm}', '.part p.verse{text-indent:0;text-align:left;margin:2.6mm 0 2.6mm 9mm;hyphens:none;-webkit-hyphens:none}\n'
      '.part p.fn{font-size:8.4pt;line-height:1.35;text-indent:0;margin:1.2mm 0 1.6mm 6mm;color:#5c4a3d}\n.back{page:front;break-before:page;padding-top:14mm}')
patch('.titlepage h1{font-size:25pt;', '.titlepage h1{hyphens:none;-webkit-hyphens:none;font-size:23pt;')
patch('.toc{page:front;break-after:page;padding-top:12mm}', '.toc{page:front;break-after:page;padding-top:0}')
patch('margin:0 0 12mm}\n.toc ol', 'margin:0 0 4mm}\n.toc ol')
patch('.toc li{display:flex;align-items:baseline;margin:0 0 3.3mm;font-size:10.6pt}', '.toc li{display:flex;align-items:baseline;margin:0 0 .5mm;font-size:9.4pt;line-height:1.36}')
sys.path.insert(0, os.path.dirname(path))
sys.argv = [path]
exec(compile(src, path, "exec"), {"__name__": "__main__", "__file__": path})
