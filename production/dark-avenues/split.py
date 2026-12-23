"""How a Russian paragraph is cut into rows of the voice script (shared by prep_blocks.py, check_tr.py and build_inputs.py).
Default (suggested) cut: a dialogue paragraph (it starts with a dash) is cut at every " – " that follows a sentence mark into pieces that alternate speech (S) and the
narrator's words (N):  "– Я не могла обедать, – сказала она. – Я думала…"  ->  S "– Я не могла обедать," | N "– сказала она." | S "– Я думала…".
A dash after a word with no mark (a dash inside the speech), or followed by a capital letter after speech ("– Да. – Нет."), is not a cut.
The translator may override the suggestion on a line of tr/*.txt with "## RU: first words of piece 2 || first words of piece 3 ..." (each must be found in the paragraph, in order).
The text is never changed, only cut; the cut points are the "|+|" marks of the English line, which must be as many as the Russian cuts."""
import re


def suggested(text):
    """-> list of (piece, kind), kind "S" speech / "N" narration. Not a dialogue line -> one piece."""
    if not (text.startswith("– ") and " – " in text):
        return [(text, "S" if text.startswith("– ") else "N")]
    chunks = text.split(" – ")
    chunks = [chunks[0]] + ["– " + c for c in chunks[1:]]
    out = [[chunks[0], "S"]]
    for c in chunks[1:]:
        body = c[2:]
        if out[-1][0].rstrip()[-1:] not in ",.!?…:;»":
            out[-1][0] += " " + c
        elif out[-1][1] == "S" and body[:1].isupper():
            out[-1][0] += " " + c
        elif out[-1][1] == "S":
            out.append([c, "N"])
        else:
            out.append([c, "S"])
    return [(p, k) for p, k in out]


def cut(text, starts):
    """Cut `text` before each of `starts` (first words of piece 2, 3, ...; found in order). -> list of (piece, kind): piece 1 is S when it starts with a dash, else N;
    the kinds alternate."""
    at, pos = [0], 0
    for w in starts:
        w = w.strip()
        i = text.find(w, pos + 1)
        if i < 0:
            raise ValueError(f"'{w}' not found in order")
        # a piece starts at the dash that stands right before the words, if there is one
        j = i
        while j > 0 and text[j - 1] == " ":
            j -= 1
        if j >= 2 and text[j - 1] == "–":
            i = j - 1
        at.append(i); pos = i
    ps = [text[a:b].strip() for a, b in zip(at, at[1:] + [len(text)])]
    first = "S" if ps[0].startswith("–") else "N"
    other = "N" if first == "S" else "S"
    return [(p, first if k % 2 == 0 else other) for k, p in enumerate(ps)]


def pieces(text, starts=None):
    ps = cut(text, starts) if starts else suggested(text)
    assert "".join("".join(text.split())) == "".join("".join(p for p, _ in ps).split())
    return ps


def starts_of(ps):
    """The first words of pieces 2.. (for the '## RU:' hint)."""
    return [" ".join(p.lstrip("– ").split()[:3]) for p, _ in ps[1:]]
