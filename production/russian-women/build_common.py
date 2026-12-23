import json, re, sys
sys.dont_write_bytecode = True
from make_art import REG

EM = "\u2003"


def build(prefix, fixed, figures, book):
    """source_clean.json + translation_lines.txt ("number English line", one per Russian verse line) -> translation_en.json and book.json."""
    src = json.load(open("source_clean.json", encoding="utf-8"))
    en_lines = []
    for i, row in enumerate(open("translation_lines.txt", encoding="utf-8").read().rstrip("\n").split("\n"), 1):
        n, text = row.split(" ", 1)
        assert int(n) == i, ("misaligned", i, row)
        en_lines.append(text.strip())
    out, where, k = {}, {}, 0
    for part in src:
        p, ps, stanza = part["part"], [], 0
        for t in part["paragraphs"]:
            if t.startswith("§ "):
                s = t[2:]
                ps.append("§ " + (s if re.fullmatch(r"[IVXL]+|———", s) else fixed[s]))
                continue
            stanza += 1
            lines = []
            for l in t.split("\n"):
                lead = l[:len(l) - len(l.lstrip(EM))]
                e = en_lines[k]
                if l.endswith("*") and not e.endswith("*"):
                    e += "*"
                lines.append(lead + e)
                k += 1
                where[k] = (p, stanza, l.strip(), lines[-1].strip())
            ps.append("\n".join(lines))
        out[p] = ps
    assert k == len(en_lines), (k, len(en_lines))
    json.dump(out, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    cut = lambda s: s.strip("«»“”\"*").rstrip(",;:—– ").rstrip("«»“”\"")
    figs = []
    for line, art in figures:            # every caption is a line of the text
        p, n, ru, en = where[line]
        figs.append({"part": p, "after": n, "art": art, "caption": "“" + cut(en) + "”", "caption_ru": "«" + cut(ru) + "»"})
    book.update({"prefix": prefix, "lang": "en", "figures": figs, "art_alt": {k_: v[1] for k_, v in REG.items()},
                 "focus": {k_: v[2] for k_, v in REG.items()}, "translated_from": "the Russian original", "translator": "AI (Claude)"})
    json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(prefix, k, "verse lines,", len(figs), "figures; parts", len(book["parts"]))
