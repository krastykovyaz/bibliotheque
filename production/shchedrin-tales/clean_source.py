#!/usr/bin/env python3
"""raw/01..09.wiki (ru.wikisource.org, «<title> (Салтыков-Щедрин)», made by fetch_tales.py) -> source_clean.json, one part per tale.
Only markup is removed: the words and spelling are those of the page. Editors' footnotes are dropped; the author's own footnote in «Вяленая вобла» is kept after its paragraph.
Section headings of «Медведь на воеводстве» become "§ ..." paragraphs. Hard-wrapped lines are joined with a space."""
import json, re
K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]


def tale(i):
    x = open(f"raw/{i:02d}.wiki", encoding="utf-8").read()
    t = x[x.index("\n}}\n") + 4:x.index("== Примечания")]
    notes = []

    def ref(m):
        if "Прим. М. Е. Салтыкова" not in m.group(0):
            return ""
        notes.append(re.sub(r"<ref>|</ref>|''", "", m.group(0)))
        return "*\x00"
    t = re.sub(r"<ref>.*?</ref>", ref, t, flags=re.S)
    t = re.sub(r"<div[^>]*>|</div>", "", t)
    t = re.sub(r"\{\{lang\|\w+\|([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = t.replace("&nbsp;", "\xa0").replace("''", "")
    t = re.sub(r"^== [^=\n]+ ==$", "", t, flags=re.M)
    t = re.sub(r"^=== (.*?) ===$", r"\n§ \1\n", t, flags=re.M)
    out = []
    for b in re.split(r"\n\s*\n", t):
        p = " ".join(l.strip(" \t") for l in b.split("\n") if l.strip()).strip(" \t")
        if not p:
            continue
        had = "\x00" in p
        out.append(p.replace("\x00", ""))
        if had:
            out.append("* " + notes.pop(0))
    bad = [p for p in out if re.search(r"[{}<>\[\]|=]|&\w+;", p)]
    assert not bad, (i, bad)
    return out


if __name__ == "__main__":
    data = [{"part": k, "paragraphs": tale(i)} for i, k in enumerate(K, 1)]
    json.dump(data, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, d in enumerate(data, 1):
        print(d["part"], len(d["paragraphs"]), sum(len(p.split()) for p in d["paragraphs"]))
        open(f"tr/{i:02d}.ru.txt", "w", encoding="utf-8").write("\n\n".join(f"[{n}] {p}" for n, p in enumerate(d["paragraphs"], 1)) + "\n")
