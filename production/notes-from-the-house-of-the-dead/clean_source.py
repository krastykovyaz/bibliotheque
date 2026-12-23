#!/usr/bin/env python3
"""«Записки из Мёртвого дома» (Достоевский, 1860-1862): raw/ws_<part>_<n>.txt (wikitext of ru.wikisource.org "Записки из Мёртвого дома (Достоевский)/Часть N/Глава M": the Collected Works in ten volumes,
Moscow 1957, from the 1875 edition) -> source_clean.json. Compared word by word with az.lib.ru text_0030 (raw/lib_zapiski.html, the same 1957 edition, e-text of E. Peskin, hyphens for dashes, no letter ё): see compare_source.py.
Keys: "I.0" = the Introduction (Введение, the editor's words), "I.1" ... "I.11" = Part I chapters, "II.1" ... "II.10" = Part II chapters.
What is done to the Wikisource text, and nothing else:
 - headings, the editor's reference notes (first publication in «Время»), the translations of foreign words in footnotes (итал., лат., франц.) are left out; the author's own footnotes («Прим. автора») are
   taken out of the narration and listed in author_notes.json (they go into the glossary), except the author's note on punishments in II.3 which stands as the first paragraph of that chapter;
 - wiki markup: ''italics'' removed, {{indent}} removed, non-breaking spaces made ordinary;
 - the lines of a song set one to a line are joined into one paragraph (a line break becomes a space);
 - a row of dots (a break in the text, VIII of Part I) is not a paragraph and is dropped;
 - FIXES below (scanning errors, each restoring the word the other copy and the sense show)."""
import json, re, html

PARTS = {1: 11, 2: 10}


def roman(n):
    r = ""
    for v, c in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += c; n -= v
    return r


FIXES = [("I.11", "Игрались вс° плясовые", "Игрались все плясовые"),   # the degree sign stands for the lost final letter (az.lib.ru: «всь»)
         ("I.9", "гр`оши", "гроши"),
         # a misprint of the 1957 edition (the same in both copies): two printed lines changed places between II.1 and II.10 (the edition of 1875 reads «дали знать», and in the last chapter «перегородка. В последнее время»)
         ("II.1", "дали продолжение своей каторги не украл ничего, не сделал ни одного дурного знать.", "дали знать."),
         ("II.10", "Фельдшер, молодой и добрый малый, немного излишне занятый своею В последнее время", "В последнее время")]                                   # stray accent mark inside the word


def parse(path):
    t = open(path, encoding="utf-8").read()
    t = t[t.index("__NOEDITSECTION__") + len("__NOEDITSECTION__"):]
    if "== Примечания ==" in t:
        t = t[:t.index("== Примечания ==")]
    notes = [m.group(1) for m in re.finditer(r"<ref>(.*?)</ref>", t, flags=re.S)]
    heading_note = None
    for n in notes:
        if n.startswith("Все, что я пишу здесь о наказаниях"):
            heading_note = n
    # footnote marks sit after the annotated word: the note text goes to the author notes, the mark vanishes
    t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\{\{razr\|[^}]*\}\}", "", t)
    t = re.sub(r"\{\{indent\|\d*\}\}", "", t)
    t = t.replace("&nbsp;", " ").replace("\xa0", " ")
    t = re.sub(r"\{\{нет источника\}\}", "", t)
    out, verse = [], []
    for block in re.split(r"\n\s*\n", t):
        lines = [l for l in block.split("\n")]
        if any(l.startswith("{|") for l in lines) or any(l.startswith(":") for l in lines):
            v = [l[1:].strip() for l in lines if l.startswith(":")]
            if v: out.append(" ".join(v))
            continue
        s = " ".join(l.strip() for l in lines if not l.startswith(("==", "=", "----", "|", "{|", "[[")))
        s = re.sub(r"''+", "", s)
        s = re.sub(r"\s+", " ", s).strip()
        if s and s != "Часть первая" and s != "Часть вторая" and not s.startswith("Часть "):
            out.append(s)
    return out, notes, heading_note


def load():
    chapters, authnotes = {}, []
    for part in (1, 2):
        rng = ([0] if part == 1 else []) + list(range(1, PARTS[part] + 1))
        for n in rng:
            ps, notes, hn = parse(f"raw/ws_{part}_{n}.txt")
            key = f"{roman(part)}.{n}"
            if hn:
                ps.insert(0, re.sub(r"\s*\(Прим\. автора\)\.?$", " (Прим. автора.)", hn))
            chapters[key] = ps
            for x in notes:
                if "(Прим. автора" in x and not x.startswith("Все, что я пишу"):
                    authnotes.append({"part": key, "note": re.sub(r"\s*\(Прим\. автора\.?\)\.?", "", x).strip()})
    return chapters, authnotes


if __name__ == "__main__":
    ch, an = load()
    for key, wrong, right in FIXES:
        hits = 0
        for i, p in enumerate(ch[key]):
            hits += p.count(wrong); ch[key][i] = p.replace(wrong, right)
        assert hits == 1, (key, wrong, hits)
    out = [{"part": k, "paragraphs": ps} for k, ps in ch.items()]
    json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(an, open("author_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in ch.items()}, sum(len(p.split()) for v in ch.values() for p in v), "words;", len(an), "author notes")
