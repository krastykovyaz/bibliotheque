#!/usr/bin/env python3
"""A5 reading PDF of War and Peace built in segments (front matter, volumes 1-4, epilogue, last page) and merged with pymupdf, because one Chrome print of ~2,000 pages is too heavy.
Uses the shared build_pdf.py (CSS, back page, cover) by executing its head; adds volume/book headings and a grouped contents. Page numbers are continuous: each segment starts its
page counter at the right number (counter-set). BOOK_LANG=ru builds the Russian edition. Output: War_and_Peace_A5_reading[_ru].pdf (+ the volumes as <prefix>_A5_vol<N>[_ru].pdf).
Chrome is retried when it exits with an error after writing a good file (busy machine)."""
import os, re, sys, subprocess, time, html, json
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
head = src[:src.index("_cp = os.path.join(BASE")]
head = head.replace("def page_html(page_numbers):", "def _unused_page_html(page_numbers):")
sys.path.insert(0, PIPE)
os.environ.setdefault("BOOK_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.argv = [os.path.join(PIPE, "build_pdf.py")]
exec(compile(head, "build_pdf_head", "exec"))
import pymupdf, lastpage
from PIL import Image
_cp = os.path.join(BASE, f"art/png/{COVER}_print.png")
if not os.path.exists(_cp):
    Image.open(os.path.join(BASE, f"art/png/{COVER}.png")).convert("RGB").resize((1800, 1800), Image.LANCZOS).save(_cp, optimize=True)
RU = LANG == "ru"
SUF = "_ru" if RU else ""
VOLS = B["volumes"]
EXTRA_CSS = """
.bookhead{text-align:center;margin:0 0 6mm}.bookhead .vol{display:block;font-size:9.5pt;letter-spacing:.35em;text-transform:uppercase;color:#9c4a2e;font-weight:600}
.bookhead .bk{display:block;font-size:12pt;letter-spacing:.14em;text-transform:uppercase;color:#1d2340;margin-top:1.6mm}
.toc li.th{display:block;margin:5mm 0 2mm;font-size:8.6pt;letter-spacing:.2em;text-transform:uppercase;color:#6b5a4a;border-bottom:.5pt solid #d9c9a8}
.toc li.th.v{font-size:10pt;color:#1d2340;font-weight:600;margin-top:7mm}
.toc li{margin:0 0 1.9mm;font-size:9.4pt}
"""
def part_heads():
    h = {}
    for v in VOLS:
        for i, pt in enumerate(v["parts"]):
            h[pt["first_chapter"]] = (v["title_ru"] if RU else v["title"], pt["title_ru"] if RU else pt["title"], i == 0 and v["volume"] != "5")
    return h
HEADS = part_heads()
def volume_of(p): return p.split(".")[0]
SEGMENTS = {v["volume"]: [p for p in PARTS if volume_of(p) == v["volume"]] for v in VOLS}

def part_html(p):
    start = p in ART
    bh = ""
    if p in HEADS:
        vt, pt, first = HEADS[p]
        bh = '<div class="bookhead">' + (f'<span class="vol">{html.escape(vt)}</span>' if first else "") + f'<span class="bk">{html.escape(pt)}</span></div>'
    fig = (f'<figure><img src="art/png/{ART[p]}.png" alt="{html.escape(ALT[ART[p]])}"></figure>' if start else "")
    ps, seen, n = [], False, 0
    figs = {}
    for f in B.get("figures", []):
        if f["part"] == p:
            figs.setdefault(f["after_ru"] if (LANG == "ru" and "after_ru" in f) else f["after"], []).append(f)
    for t in T[p]:
        ps.append(f'<p class="{"" if seen else ("first nocap" if t.lstrip()[:1] in "—–-…" else "first")}">{html.escape(t)}</p>'); seen = True
        n += 1
        for f in figs.get(n, []):
            cap = (f.get("caption_ru") if LANG == "ru" else None) or f.get("caption", "")
            alt = html.escape(ALT.get(f["art"], cap))
            ps.append(f'<figure class="inline"><img src="art/png/{f["art"]}.png" alt="{alt}">' + (f"<figcaption>{html.escape(cap)}</figcaption>" if cap else "") + "</figure>")
    head_ = f'<h2><span class="num">{p}</span><span class="name">{html.escape(NAMES[p])}</span></h2>'
    first_, rest = ps[0], "".join(ps[1:])
    body = (head_ + first_ + rest) if start else (f'<div class="opening">{head_}{first_}</div>' + rest)
    return f'<section class="part{" start" if start else ""}" id="part-{p}">{bh}{fig}{body}</section>'

def doc(inner, first_page=1):
    css = CSS.replace("__C1__", B.get("cover_bg", ["#171c3a", "#77552b"])[0]).replace("__C2__", B.get("cover_bg", ["#171c3a", "#77552b"])[1]).replace("__FS__", FS).replace("__LH__", LH).replace("__FONTS__", "file://" + os.path.join(PIPE, "fonts"))
    return f'<!doctype html><html lang="{LANG}"><head><meta charset="utf-8"><title>{TITLE}</title><style>{css}{EXTRA_CSS}html{{counter-set:page {first_page - 1}}}</style></head><body>{inner}</body></html>'

def front_html(pages):
    toc = []
    for v in VOLS:
        toc.append(f'<li class="th v">{html.escape(v["title_ru"] if RU else v["title"])}</li>')
        for pt in v["parts"]:
            toc.append(f'<li class="th">{html.escape(pt["title_ru"] if RU else pt["title"])}</li>')
            for p in PARTS:
                if p.startswith(pt["key"] + "."):
                    toc.append(f'<li><span class="n">{p}</span><span class="t">{html.escape(NAMES[p])}</span><span class="d"></span><span class="p">{pages.get(p, "")}</span></li>')
    return (f'<section class="cover"><img src="art/png/{COVER}_print.png" alt="{TITLE}"></section>'
            f'<section class="titlepage"><div class="by">{AUTHOR.upper()}</div><h1>{TITLE}</h1><div class="rule"></div><div class="rule s"></div>'
            + ("<p class=\"note\">" + html.escape(R["note"]) + "</p>" if R else "")
            + f'<p class="src">{html.escape(R["source_note"]) if R else "Original: «" + B["title_original"] + "», " + str(B["year"]) + ". " + B["source_note"]}</p></section>'
            f'<section class="toc"><h2>{R.get("contents", "Contents")}</h2><ol>{"".join(toc)}</ol></section>')

def run_chrome(html_text, out, name):
    hp = os.path.join(BASE, f"_seg_{name}{SUF}.html")
    open(hp, "w", encoding="utf-8").write(html_text)
    for attempt in range(6):
        t = time.time() - 1
        try:
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=60000", f"--print-to-pdf={out}", f"file://{hp}"], capture_output=True, timeout=1500)
        except subprocess.TimeoutExpired:
            pass
        if os.path.exists(out) and os.path.getmtime(out) >= t and os.path.getsize(out) > 2000:
            tail = open(out, "rb").read()[-1024:]
            if b"%%EOF" in tail:
                os.remove(hp); return
        print("retrying Chrome for", name, flush=True); time.sleep(20)
    sys.exit("Chrome did not write " + out)

def find_pages(pdf, keys):
    found, d = {}, pymupdf.open(pdf)
    for i, page in enumerate(d):
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    t = s["text"].strip()
                    if t in keys and 18 < s["size"] < 30 and t not in found: found[t] = i + 1
    return found, len(d)

seg_pdf = lambda name: os.path.join(BASE, f"_seg_{name}{SUF}.pdf")
state_path = os.path.join(BASE, f"_seg_state{SUF}.json")
counts = {}
# 1. volumes at page 1, to count pages
for v in VOLS:
    k = v["volume"]
    run_chrome(doc("".join(part_html(p) for p in SEGMENTS[k]), 1), seg_pdf("v" + k), "v" + k)
    counts[k] = len(pymupdf.open(seg_pdf("v" + k)))
    print("volume", k, counts[k], "pages", flush=True)
# 2. front matter: count pages, then offsets
run_chrome(doc(front_html({}), 1), seg_pdf("front"), "front"); counts["front"] = len(pymupdf.open(seg_pdf("front")))
print("front", counts["front"], "pages")
offsets, cur = {}, counts["front"] + 1
for v in VOLS: offsets[v["volume"]] = cur; cur += counts[v["volume"]]
total_before_back = cur - 1
# 3. volumes again with the right first page, collect the chapter pages
pages = {}
for v in VOLS:
    k = v["volume"]
    run_chrome(doc("".join(part_html(p) for p in SEGMENTS[k]), offsets[k]), seg_pdf("v" + k), "v" + k)
    f, n = find_pages(seg_pdf("v" + k), set(SEGMENTS[k]))
    assert n == counts[k], (k, n, counts[k])
    pages.update({p: x + offsets[k] - 1 for p, x in f.items()})
    print("volume", k, "from page", offsets[k], "chapters found", len(f), "of", len(SEGMENTS[k]), flush=True)
json.dump({"counts": counts, "pages": pages}, open(state_path, "w"))
# 4. front with the page numbers
run_chrome(doc(front_html(pages), 1), seg_pdf("front"), "front")
assert len(pymupdf.open(seg_pdf("front"))) == counts["front"], "front matter changed length"
# 5. last page
if not RU:
    GLOSSARY = GLOSSARY[:8]
    CREDITS = ("Russian original: Tolstoy, Complete Works (1937), via ru.wikisource.org and az.lib.ru. English: Louise and Aylmer Maude (1922-23), Project Gutenberg #2600, with scan errors corrected; chapters re-cut to the Russian division. "
               "Public domain. Typeset in Lora (SIL Open Font License).")
else:
    CREDITS = ("Текст: Л. Н. Толстой, Полное собрание сочинений (1937), ru.wikisource.org, сверено с az.lib.ru; английский перевод: Л. и Э. Мод, Project Gutenberg №2600. Общественное достояние. Шрифт Lora (SIL Open Font License).")
for level in (0, 1, 2):
    BACK = lastpage.section(LANG, B["slug"], B["title"], GLOSSARY, CREDITS, compact=level) if level else lastpage.section(LANG, B["slug"], B["title"], GLOSSARY, CREDITS)
    run_chrome(doc(BACK, total_before_back + 1), seg_pdf("back"), "back")
    if len(pymupdf.open(seg_pdf("back"))) == 1: break
    print("last page spills, tighter layout", level + 1)
# 6. merge
out = pymupdf.open()
for name in ["front"] + ["v" + v["volume"] for v in VOLS] + ["back"]:
    d = pymupdf.open(seg_pdf(name)); out.insert_pdf(d)
    if name.startswith("v"):
        d.save(os.path.join(BASE, f"{B['prefix']}_A5_vol{name[1:]}{SUF}.pdf"))
out.save(OUT_PDF, garbage=3, deflate=True)
print("DONE", OUT_PDF, len(out), "pages", round(os.path.getsize(OUT_PDF) / 1e6, 1), "MB")
