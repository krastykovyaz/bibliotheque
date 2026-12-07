#!/usr/bin/env python3
"""source_clean.json, translation_en.json and the voice script of "The Lady with the Little Dog", from the published site texts
data/texts/lady-ru.txt and lady-en.txt (not rewritten). Only change, in the voice script alone: "Aweek" -> "A week" (a lost space
from the drop capital, which the voice would otherwise read as one word)."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TEXTS = os.path.join(HERE, "..", "..", "data", "texts")


def parts(name):
    out = {}
    for line in open(os.path.join(TEXTS, name), encoding="utf-8").read().split("\n"):
        if line.startswith("## "):
            cur = out[line[3:].split(" · ")[0]] = []
        elif line.strip():
            cur.append(line.strip())
    return out


# who says each quotation, in order, by (part, paragraph); None = a quoted phrase that stays inside the narration.
# G = Gurov, A = Anna Sergeyevna, T = Gurov's thoughts (read with Gurov's voice)
WHO = {
    ("I", 2): [None], ("I", 3): "TT", ("I", 5): "G", ("I", 6): [None], ("I", 11): "A", ("I", 12): "GG", ("I", 13): "A", ("I", 14): "G",
    ("I", 16): "A", ("I", 17): "G", ("I", 20): "T",
    ("II", 5): "GG", ("II", 8): "G", ("II", 10): "T", ("II", 11): [None], ("II", 12): "AA", ("II", 15): "GG", ("II", 16): "AA", ("II", 17): "G",
    ("II", 18): "A", ("II", 20): "GG", ("II", 22): "AA", ("II", 23): "G", ("II", 27): "GG", ("II", 28): "A", ("II", 31): "A", ("II", 32): "G",
    ("II", 36): "AA", ("II", 38): "A", ("II", 40): "AA", ("II", 43): "TT",
    ("III", 5): ["WIFE"], ("III", 7): "G", ("III", 9): ["OFFICIAL"], ("III", 10): "G", ("III", 11): ["OFFICIAL"], ("III", 17): "T",
    ("III", 20): "TT", ("III", 22): "T", ("III", 23): [None], ("III", 24): "T", ("III", 29): "G", ("III", 31): "T", ("III", 33): [None],
    ("III", 34): "AA", ("III", 35): "GG", ("III", 37): "AA", ("III", 39): "AA", ("III", 41): "AA",
    ("IV", 3): "GG", ("IV", 4): ["DAUGHTER"], ("IV", 5): [None], ("IV", 7): "GG", ("IV", 8): "A", ("IV", 10): "T", ("IV", 12): "G",
    ("IV", 20): "GG", ("IV", 22): "GG",
}
NAME = {"G": "GUROV", "A": "ANNA", "T": "GUROV_THOUGHT"}


def rows_of(en):
    rows = []
    for part, paragraphs in en.items():
        for n, par in enumerate(paragraphs, 1):
            par = par.replace("Aweek ", "A week ")
            quotes = list(re.finditer(r"“[^”]*”", par))
            who = list(WHO.get((part, n), []))
            assert len(quotes) == len(who), (part, n, len(quotes), len(who))
            pieces, last = [], 0
            for q, w in zip(quotes, who):
                if w is None:
                    continue
                pieces.append(("NARRATOR", par[last:q.start()]))
                pieces.append((NAME.get(w, w), q.group()))
                last = q.end()
            pieces.append(("NARRATOR", par[last:]))
            for speaker, text in pieces:
                if text.strip():
                    rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": speaker, "text": text})
    return rows


if __name__ == "__main__":
    ru, en = parts("lady-ru.txt"), parts("lady-en.txt")
    assert list(ru) == list(en) == ["I", "II", "III", "IV"]
    dump = lambda o, f: json.dump(o, open(os.path.join(HERE, f), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    dump([{"part": p, "paragraphs": q} for p, q in ru.items()], "source_clean.json")
    dump(en, "translation_en.json")
    rows = rows_of(en)
    dump(rows, "Lady_with_the_Little_Dog_voice_script.json")
    squash = lambda s: re.sub(r"\s+", "", s)
    assert squash("".join(r["text"] for r in rows)) == squash("".join(x for q in en.values() for x in q))
    print({p: (len(ru[p]), len(en[p])) for p in en}, len(rows), "rows,", sum(len(x.split()) for q in en.values() for x in q), "words")
