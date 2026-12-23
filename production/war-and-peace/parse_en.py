#!/usr/bin/env python3
"""Project Gutenberg #2600 (Louise and Aylmer Maude) -> raw/en_parts.json {"<vol>.<part>.<chapter>": [paragraphs]} with the same keys as the Russian text
(books 1-3 = vol 1, 4-8 = vol 2, 9-11 = vol 3, 12-15 = vol 4, epilogues = vol 5). The footnote lines ('     * text') are put in [..] where the '*' marker stands."""
import re, json, collections
L = open("raw/pg2600.txt", encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(L) if l.strip() == "BOOK ONE: 1805" and i > 800)
end = next(i for i, l in enumerate(L) if l.startswith("*** END OF"))
BOOKS = {"BOOK ONE": (1, 1), "BOOK TWO": (1, 2), "BOOK THREE": (1, 3), "BOOK FOUR": (2, 1), "BOOK FIVE": (2, 2), "BOOK SIX": (2, 3), "BOOK SEVEN": (2, 4),
         "BOOK EIGHT": (2, 5), "BOOK NINE": (3, 1), "BOOK TEN": (3, 2), "BOOK ELEVEN": (3, 3), "BOOK TWELVE": (4, 1), "BOOK THIRTEEN": (4, 2),
         "BOOK FOURTEEN": (4, 3), "BOOK FIFTEEN": (4, 4), "FIRST EPILOGUE": (5, 1), "SECOND EPILOGUE": (5, 2)}
res, heads, cur, buf = {}, {}, None, []
def flush():
    global buf
    if cur and buf is not None:
        res[cur] = buf
    buf = []
vp = None
for l in L[start:end]:
    s = l.strip()
    m = re.match(r"^(BOOK [A-Z]+|FIRST EPILOGUE|SECOND EPILOGUE)(?:: (.*))?$", s)
    if m and m.group(1) in BOOKS:
        flush(); cur = None; vp = BOOKS[m.group(1)]; heads[f"{vp[0]}.{vp[1]}"] = m.group(2) or ""; continue
    m = re.match(r"^CHAPTER ([IVXL]+)$", s)
    if m:
        flush(); cur = f"{vp[0]}.{vp[1]}.{m.group(1)}"; continue
    if cur is None: continue
    buf.append(l)
flush()
def paras(lines):
    # split into blocks by blank lines; footnote blocks begin with spaces + '*'
    blocks, b = [], []
    for l in lines + [""]:
        if l.strip() == "":
            if b: blocks.append(b); b = []
        else: b.append(l)
    body, notes = [], []
    for b in blocks:
        if re.match(r"^\s{2,}\*", b[0]) or (b[0].startswith("     ") and b[0].strip().startswith("*")):
            notes.append(" ".join(x.strip() for x in b).lstrip("*").strip())
        else:
            body.append([" ".join(x.strip() for x in b), notes]); 
            notes = []
    return body
out, report = {}, []
for k, lines in res.items():
    blocks = []
    cur_blk = None
    # re-walk to attach notes to the preceding body block
    bl, b = [], []
    for l in lines + [""]:
        if l.strip() == "":
            if b: bl.append(b); b = []
        else: b.append(l)
    body = []
    for b in bl:
        first = b[0]
        if re.match(r"^\s+\*", first):
            note = " ".join(x.strip() for x in b); note = re.sub(r"^\*\s*", "", note)
            body[-1][1].append(note)
        else:
            body.append([" ".join(x.strip() for x in b), []])
    ps = []
    for t, notes in body:
        # footnote markers: ' *' at line ends / starts
        marks = [m.start() for m in re.finditer(r"(?<=\S) \*(?= |$)|(?<![\w”’.,;!?:])\*(?=—|\S)", t)]
        if notes:
            if "*" not in t: report.append((k, "note without marker", t[:60])); t = t + " [" + " ".join(notes) + "]"
            else:
                it = iter(notes)
                def rep(m):
                    try: return " [" + next(it) + "]"
                    except StopIteration: return ""
                t = re.sub(r"\s?\*", rep, t, count=len(notes))
                rest = list(it)
                if rest: report.append((k, "more notes than markers", len(rest)))
        elif "*" in t: report.append((k, "marker without note", t[:80]))
        ps.append(t)
    out[k] = ps
json.dump(out, open("raw/en_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(heads, open("raw/en_book_heads.json", "w"), indent=0)
c = collections.Counter(tuple(k.split(".")[:2]) for k in out)
print(sorted(c.items()))
print(len(out), sum(len(" ".join(v).split()) for v in out.values()), "words")
for r in report[:30]: print(r)
print(len(report), "reports")
