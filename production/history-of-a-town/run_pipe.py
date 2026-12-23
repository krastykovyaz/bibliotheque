#!/usr/bin/env python3
"""Runs pipeline/build_pdf.py for this book (BOOK_LANG as usual) with two additions made here, so the shared script stays as it is:
verse paragraphs (with line breaks) are set centred line by line, and the author's footnotes ("* ...") are set small.
Headless Chrome may exit with an error after writing a good file, so the output is checked and the call repeated."""
import os, subprocess, sys, time

sys.dont_write_bytecode = True
_run = subprocess.run


def run(cmd, *a, **k):
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith("--print-to-pdf=")), None)
    if not out:
        return _run(cmd, *a, **k)
    k["check"] = False
    for attempt in range(5):
        t = time.time() - 1
        try:
            r = _run(cmd, *a, timeout=300, **k)
        except subprocess.TimeoutExpired:
            r = None
        if os.path.exists(out) and os.path.getmtime(out) >= t and os.path.getsize(out) > 2000:
            with open(out, "rb") as f:
                f.seek(max(0, os.path.getsize(out) - 1024))
                if b"%%EOF" in f.read():
                    return r
        print("retrying Chrome")
    sys.exit("Chrome did not write " + out)


subprocess.run = run
script = os.path.abspath("../pipeline/build_pdf.py")
code = open(script, encoding="utf-8").read()


def patch(old, new):
    global code
    assert code.count(old) == 1, old
    code = code.replace(old, new)


patch('            else:\n                ps.append(f\'<p class="{"" if seen', '''            elif t.startswith("* ") or "\\n" in t:
                cls = "fn" if t.startswith("* ") else "verse"
                ps.append(f'<p class="{cls}">' + html.escape(t).replace("\\n", "<br>") + "</p>")
                n += 1
                for f in figs.get(n, []):
                    cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
                    ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{html.escape(ALT.get(f["art"], cap))}"><figcaption>{html.escape(cap)}</figcaption></figure>')
            else:
                ps.append(f'<p class="{"" if seen''')
patch("CSS += lastpage.CSS", 'CSS += lastpage.CSS + ".part p.verse{text-indent:0;text-align:center;margin:2.5mm 0}.part p.fn{text-indent:0;font-size:8.4pt;line-height:1.38;color:#5c4a3d;margin:1.6mm 0 1.6mm 6mm}"')
patch("first nocap\" if t.lstrip()[:1] in \"—–-…\"", "first nocap\" if t.lstrip()[:1] in \"—–-…0123456789(\"")
# the page numbers need the Latin face in the Russian book too; «ѣ» is not in Lora, so it takes Times New Roman rather than whatever Chrome picks
patch('if LANG == "ru":   # the static', '''if LANG == "ru":
    CSS = CSS.replace("font-family:Lora;font-size:9pt", "font-family:Lora,LoraL;font-size:9pt")
if LANG == "ru":   # the static''')
patch('"font-family:Lora,LoraL,serif")', '"font-family:Lora,LoraL,\'Times New Roman\',serif")')
sys.argv = [script]
sys.path.insert(0, os.path.dirname(script))
exec(compile(code, script, "exec"), {"__name__": "__main__", "__file__": script})
