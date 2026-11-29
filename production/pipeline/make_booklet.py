#!/usr/bin/env python3
"""Lays out an A5 reading PDF as an A4 landscape saddle-stitch booklet (two pages per side).
Usage: python3 make_booklet.py reading.pdf booklet.pdf [--fold]   (needs: pypdf)
Default (what we publish): print SINGLE-sided; sheet k carries page N+1-k on the left and page k on the right (24|1, 23|2, 22|3 ...
13|12 for N=24). Cut the whole stack down the middle: the right-hand pile is pages 1..N/2 in order, the left-hand pile is
N..N/2+1, so turn it over to get N/2+1..N and put it behind the first pile. Glue or bind at the left edge.
--fold: saddle-stitch order for double-sided printing (flip on the short edge), fold the stack in half. The first sheet has a blank back
(blank page after the cover and before the last page).
--dedication page.pdf (with --fold): puts that one-page PDF (a dedication) on the blank page after the cover; the back of the first sheet is then printed too."""
import sys
from pypdf import PdfReader, PdfWriter, PageObject, Transformation

FOLD = '--fold' in sys.argv
DED = PdfReader(sys.argv[sys.argv.index('--dedication') + 1]).pages[0] if '--dedication' in sys.argv else None
src = PdfReader(sys.argv[1])
n = len(src.pages)
w, h = (float(x) for x in (src.pages[0].mediabox.width, src.pages[0].mediabox.height))
if FOLD and n >= 3:
    # two-sided: the first sheet is printed on one side only (cover and last page outside; the back of the sheet is blank): a blank page
    # follows the cover and another one comes before the last page; spare blanks to make a multiple of 4 sit before the last page too
    # with a dedication page the blank after the cover is the dedication, so only the padding to a multiple of 4 is blank (fewer empty sides)
    total = (n + 1 + 3) // 4 * 4 if DED is not None else (n + 2 + 3) // 4 * 4
    order = [0, None] + list(range(1, n - 1)) + [None] * (total - n - 1) + [n - 1]
    get = lambda i: DED if (i == 1 and DED is not None) else (src.pages[order[i]] if order[i] is not None else None)
else:
    total = (n + 3) // 4 * 4 if FOLD else (n + 1) // 2 * 2   # blanks: multiple of 4 (fold) / even (plain)
    get = lambda i: src.pages[i] if i < n else None
out = PdfWriter()

# Every page is shrunk a little and moved away from the centre line, so that nothing is near the fold / the cut when the sheet is halved
# and a printer's unprintable edge cannot take a letter: inner gap = 75 % of the spare width, outer gap = 25 %.
SCALE, INNER = 0.94, 0.75
def side(left, right, flip=False):
    sheet = PageObject.create_blank_page(width=2 * w, height=h)
    spare = w * (1 - SCALE)
    for k, p in enumerate((left, right)):
        if p is not None:
            x = k * w + (spare * (1 - INNER) if k == 0 else spare * INNER)
            sheet.merge_transformed_page(p, Transformation().scale(SCALE, SCALE).translate(x, h * (1 - SCALE) / 2))
    if flip:
        sheet.rotate(180)          # duplex: every second side is turned 180 degrees (this printer turns the paper over the long edge)
    out.add_page(sheet)

if FOLD:
    for i in range(total // 4):
        side(get(total - 1 - 2 * i), get(2 * i))              # front of the sheet
        side(get(2 * i + 1), get(total - 2 - 2 * i), flip=True)   # back of the sheet, rotated 180
else:
    for i in range(total // 2):
        side(get(total - 1 - i), get(i))                      # single-sided: N|1, N-1|2, N-2|3, ...
out.write(sys.argv[2])
print(f"{n} pages -> {total} padded -> {len(out.pages)} landscape sides")
