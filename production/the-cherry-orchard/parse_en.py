#!/usr/bin/env python3
"""Parses raw/en_play.txt (Gutenberg #7986, Julius West, The Cherry Orchard) into en_items.json, same shape as ru_items.json:
per act blocks {kind: 'S'|'C'|'D', speaker, lead, text}. Inline [directions] become '(..)'. The text is not changed otherwise
(straight quotes are kept as in the source; the curly apostrophes are kept)."""
import re, json, collections
t = open("raw/en_play.txt", encoding="utf-8").read()
t = t.split("*** END OF THE PROJECT")[0]
t = t.split("End of Project Gutenberg")[0]
acts = re.split(r"^ACT (?:ONE|TWO|THREE|FOUR)\s*$", t, flags=re.M)[1:]
assert len(acts) == 4
NAMES = ["LUBOV ANDREYEVNA", "LUBOV", "ANYA’S VOICE", "TROFIMOV’S VOICE", "THE VOICE OF VARYA", "VOICES FROM THE DRAWING-ROOM", "VOICE AT THE DOOR", "ANYA", "VARYA", "GAEV", "LOPAKHIN",
         "TROFIMOV", "PISCHIN", "CHARLOTTA", "EPIKHODOV", "DUNYASHA", "FIERS", "YASHA", "TRAMP", "STATION-MASTER", "POST-OFFICE CLERK", "A TRAMP", "ALL", "BOTH", "SERVANT", "GUESTS", "VOICES"]
LAB = re.compile(r"^(%s)(?:[.,] ?| (?=[A-Z“(\[‘]))(.*)$" % "|".join(re.escape(n) for n in NAMES), re.S)
out = []
for a in acts:
    a = re.sub(r"\n\s*Curtain\.\s*$", "", a.rstrip())
    blocks = []
    for blk in re.split(r"\n\s*\n", a):
        blk = re.sub(r"\s*\n\s*", " ", blk.strip())
        if not blk:
            continue
        if blk.startswith("[") and blk.endswith("]") and blk.count("[") == 1:
            blocks.append({"kind": "D", "speaker": "", "lead": "", "text": blk[1:-1].strip()}); continue
        m = LAB.match(blk)
        if m and m.group(1) not in ("I", "A", "O"):
            body = m.group(2).strip()
            blocks.append({"kind": "S", "speaker": m.group(1), "lead": "", "text": body}); continue
        blocks.append({"kind": "C", "speaker": "", "lead": "", "text": blk})
    for b in blocks:
        b["text"] = re.sub(r"\[([^\[\]]*)\]", r"(\1)", b["text"])
        b["text"] = re.sub(r"\s+", " ", b["text"]).strip()
    out.append(blocks)
json.dump(out, open("en_items.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for i, b in enumerate(out, 1):
    print(i, collections.Counter(x["kind"] for x in b), sum(len(x["text"].split()) for x in b))
print(collections.Counter(x["speaker"] for b in out for x in b if x["kind"] == "S"))
for ai, b in enumerate(out, 1):
    for i, x in enumerate(b):
        if x["kind"] == "C": print("C", ai, i, "PREV", b[i-1]["kind"], b[i-1]["text"][:40], "||", x["text"][:80])
