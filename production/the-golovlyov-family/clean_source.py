#!/usr/bin/env python3
"""raw/C-S.wiki (ru.wikisource.org, the 39 section pages of «Господа Головлёвы») -> source_clean.json: 7 parts (the chapters), and tr/0C.ru.txt
(the same text with numbered paragraphs, for the translators). Only markup is removed; the words are those of the pages.
- "§ * * *" is a section break inside a chapter; verse and the tabulated report are joined with "\\n" in one paragraph;
- the author's two footnotes are kept after their paragraph, marked *; the editor's glosses of French phrases are dropped;
- FIXES lists every correction of the transcription."""
import json, re

K = ["I", "II", "III", "IV", "V", "VI", "VII"]
N = [7, 7, 6, 6, 4, 4, 5]
# (wrong, right, times it occurs): a Latin letter typed for a Cyrillic one, and evident scanning errors (non-words or broken agreement) shared with az.lib.ru
# Only Latin letters typed in place of identical Cyrillic ones; the wording stays as on Wikisource
FIXES = [("cих", "сих", 1), ("C наличного", "С наличного", 1)]


def clean(s):
    return s.replace("&nbsp;", "\xa0").replace("''", "").strip(" \t")


def parse():
    used = {a: 0 for a, _, _ in FIXES}
    parts = []
    for c, n in enumerate(N, 1):
        ps = []
        for s in range(1, n + 1):
            x = open(f"raw/{c}-{s}.wiki", encoding="utf-8").read()
            x = x[x.index("\n}}") + 3:] if "\n}}" in x else x
            for a, b, _ in FIXES:
                x, got = re.subn(r"(?<![а-яё])" + re.escape(a) + r"(?![а-яё])", b, x)
                used[a] += got
            x = re.sub(r"__NOEDITSECTION__|<references\s*/>|\[\[Категория:[^\]]*\]\]|^----\s*$|^== .* ==\s*$", "", x, flags=re.M)
            x = re.sub(r"<div style=\"text-align: center;\">''[^<]*''</div>", "", x)
            x = re.sub(r'<div class="indent">|</div>', "", x)
            notes = []
            x = re.sub(r"<ref>(.*?)</ref>", lambda m: ref_any(m, notes), x, flags=re.S)
            block = []                    # lines of a table or an indented list

            def flush():
                if block:
                    ps.append("\n".join(block)); block.clear()
            for line in x.split("\n"):
                line = line.strip(" \t")
                if line in ("{|align=center", "|-", "|", "|}"):
                    flush(); continue
                if line.startswith(":"):
                    block.append(clean(line.lstrip(":"))); continue
                flush()
                if not line:
                    continue
                if line == "=== x x x ===":
                    if ps and ps[-1] != "§ * * *":
                        ps.append("§ * * *")
                    continue
                m = re.match(r"^\{\{right\|(.*)\}\}$", line)
                line = clean(m.group(1) if m else line)
                ids = [int(i) for i in re.findall("\x00(\\d+)\x00", line)]
                ps.append(re.sub("\x00\\d+\x00", "", line))
                ps.extend("* " + notes[i] for i in ids)
            flush()
        parts.append({"part": K[c - 1], "paragraphs": ps})
    assert all(used[a] == k for a, _, k in FIXES), used
    bad = [t for d in parts for t in d["paragraphs"] if re.search(r"[{}<>\[\]|=\x00]|&\w+;|''|x x x|[A-Za-z][а-яё]|[а-яё][A-Za-z]", t)]
    assert not bad, bad[:10]
    return parts


def ref_any(m, notes):
    t = clean(m.group(1))
    if "Прим." in t:
        notes.append(t); return f"*\x00{len(notes) - 1}\x00"
    assert "(фр.)" in t, t
    return ""


if __name__ == "__main__":
    data = parse()
    # empty spacer lines (&nbsp;) keep their number in tr/*.ru.txt but are left out of source_clean.json
    json.dump([{"part": d["part"], "paragraphs": [p for p in d["paragraphs"] if p.strip()]} for d in data],
              open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, d in enumerate(data, 1):
        print(d["part"], len(d["paragraphs"]), sum(len(p.split()) for p in d["paragraphs"]), "notes", sum(p.startswith("* ") for p in d["paragraphs"]))
        open(f"tr/{i:02d}.ru.txt", "w", encoding="utf-8").write("\n\n".join(f"[{n}] {p}" for n, p in enumerate(d["paragraphs"], 1)) + "\n")
