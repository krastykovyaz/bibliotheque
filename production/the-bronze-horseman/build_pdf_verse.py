#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this poem (English and Russian): lines keep their breaks, stanza openings are indented,
a line broken between two speakers or paragraphs steps in under its first half, the author's note numbers stand in their places, and the
part headings are the poet's own.  Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import html, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
LANG = os.environ.get("BOOK_LANG", "en")
L = json.load(open(os.path.join(HERE, "layout.json"), encoding="utf-8"))[LANG]
HEAD, LAY = L["head"], L["parts"]
TOC = dict(HEAD, I=HEAD["I"] + (". Вступление" if LANG == "ru" else ". Introduction"))

_run = subprocess.run


def run(cmd, *a, **kw):
    """On a busy machine headless Chrome may exit with code 2 after writing a good file: accept a fresh, complete PDF; else try again."""
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith("--print-to-pdf=")), None)
    if not out:
        return _run(cmd, *a, **kw)
    kw["check"] = False
    for _ in range(4):
        if os.path.exists(out):
            os.remove(out)
        r = _run(cmd, *a, timeout=240, **kw)
        if os.path.exists(out) and b"%%EOF" in open(out, "rb").read()[-2048:]:
            return r
    sys.exit("Chrome did not write the PDF")


subprocess.run = run


def mark(text, italic, note=None):
    cut = note[1] if note else len(text)
    a, b = html.escape(text[:cut]), html.escape(text[cut:])
    s = a + (f"<sup>{note[0]}</sup>" if note else "") + b
    if not italic:
        return s
    return re.sub(r"\s+".join(re.escape(html.escape(w)) for w in italic.split()), lambda m: f"<i>{m.group(0)}</i>", s, count=1)      # \s: the source has no-break spaces


def block(part, n, text):
    info = LAY[part][n]
    if info.get("prose"):
        return f'<p class="prose{" note" if part == "IV" else ""}">{mark(text, info.get("italic"))}</p>'
    assert text == "\n".join(l["t"] for l in info["lines"]), (part, n)
    out = []
    for i, l in enumerate(info["lines"]):
        pre = (f'<span class="ghost">{html.escape(l["pre"])} </span>' if l["pre"] else
               '<span class="ind"></span>' if i == 0 and info["indent"] else "")
        out.append(f'<span class="v">{pre}{mark(l["t"], l["italic"], l["note"])}</span>')
    return f'<p class="stanza">{"".join(out)}</p>'


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3.2mm;text-align:left;text-indent:0;hyphens:none;orphans:3;widows:3}\n"
      ".part p.stanza .v{display:block}.part p.stanza .ghost{visibility:hidden}.part p.stanza .ind{display:inline-block;width:1.6em}\n"
      ".part p.prose{text-align:justify;hyphens:auto;margin-bottom:3mm}.part p.note{font-size:9.2pt;line-height:1.45}\n"
      "sup{font-size:.62em;line-height:0;color:#9c4a2e;margin-left:.08em}")
patch(".part h2 .num{display:block;font-size:22pt;line-height:1;color:#9c4a2e;font-weight:600;letter-spacing:.06em}",
      ".part h2 .num{display:block;font-size:19pt;line-height:1.15;color:#9c4a2e;font-weight:600;letter-spacing:.02em}")
patch(""".part p.lh{text-indent:0;text-align:center;font-size:8.6pt;letter-spacing:.2em;text-transform:uppercase;color:#6b5a4a;margin:5mm 0 2.5mm;break-after:avoid;orphans:2;widows:2}""",
      """.part p.lh{text-align:center;font-size:19pt;line-height:1.15;color:#9c4a2e;font-weight:600;margin:8mm 0 5mm;break-after:avoid}""")
patch("""ps.append(f'<p class="{"" if seen else ("first nocap" if t.lstrip()[:1] in "—–-…" else "first")}">{html.escape(t)}</p>'); seen = True""", "ps.append(BLOCK(p, n, t)); seen = True")
patch("""f'<li><span class="n">{p}</span><span class="t">{html.escape(NAMES[p])}</span>""", """f'<li><span class="t">{html.escape(TOC[p])}</span>""")
patch("""head = f'<h2><span class="num">{p}</span><span class="name">{html.escape(NAMES[p])}</span></h2>'""",
      """head = f'<h2><span class="num">{html.escape(HEAD[p])}</span></h2>'""")
# a heading of two words comes out of the PDF as several spans: compare whole lines
patch("""            for l in b.get("lines", []):
                for s in l["spans"]:
                    t = s["text"].strip()
                    if t in PARTS and 18 < s["size"] < 30 and t not in found:
                        found[t] = i + 1""", """            for l in b.get("lines", []):
                t = " ".join("".join(s["text"] for s in l["spans"]).split())
                if t in BYHEAD and 17 < max(s["size"] for s in l["spans"]) < 30 and BYHEAD[t] not in found:
                    found[BYHEAD[t]] = i + 1""")
# the title page: the subtitle under the title
patch('BACK = lastpage.section(LANG, B["slug"], B["title"], GLOSSARY, CREDITS)', 'BACK = lastpage.section(LANG, B["slug"], B["title"], GLOSSARY, CREDITS, compact=1 if GLOSSARY else False)')
patch('<h1>{TITLE}</h1>', '<h1>{TITLE}</h1><p style="margin:-6mm 0 9mm;font-style:italic;color:#9c4a2e">' + ("Петербургская повесть" if LANG == "ru" else "A Petersburg Tale") + "</p>")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py"), "BLOCK": block, "HEAD": HEAD, "TOC": TOC, "BYHEAD": {v: k for k, v in HEAD.items()}}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
