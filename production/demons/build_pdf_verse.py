#!/usr/bin/env python3
"""Local entry point for the PDF build of this book (publish_to_site.py runs a build_pdf_verse.py in the book folder in place of build_pdf.py).
It runs the shared production/pipeline/build_pdf.py unchanged, with two additions: (1) in the Russian build ("BOOK_LANG=ru") every figure is placed by its
'after_ru' value (the English and Russian chapters do not have the same number of paragraphs, so a picture needs a position in each);
(2) headless Chrome is retried when it exits with an error on a busy machine (as run_pipe.py does)."""
import os, runpy, subprocess, sys, time
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
sys.path.insert(0, PIPE)
import book
_load = book.load
def load():
    b, d = _load()
    if os.environ.get("BOOK_LANG") == "ru":
        for f in b.get("figures", []):
            if "after_ru" in f: f["after"] = f["after_ru"]
    return b, d
book.load = load
_run = subprocess.run
def run(cmd, *a, **k):
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith(("--screenshot=", "--print-to-pdf="))), None)
    if not out: return _run(cmd, *a, **k)
    k["check"] = False; k.setdefault("timeout", 240)
    for attempt in range(6):
        t = time.time() - 1
        try: r = _run(cmd, *a, **k)
        except subprocess.TimeoutExpired: r = None
        if os.path.exists(out) and os.path.getmtime(out) >= t and os.path.getsize(out) > 2000:
            with open(out, "rb") as f:
                f.seek(max(0, os.path.getsize(out) - 1024)); tail = f.read()
            if (b"%%EOF" in tail) if out.endswith(".pdf") else (b"IEND" in tail): return r
        print("retrying Chrome for", os.path.basename(out)); time.sleep(20 if attempt else 2)
    sys.exit("Chrome did not write " + out)
subprocess.run = run
script = os.path.join(PIPE, "build_pdf.py")
sys.argv = [script]
runpy.run_path(script, run_name="__main__")
