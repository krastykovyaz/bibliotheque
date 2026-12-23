# kinds of the pieces (Q speech, N author's words) of the Russian paragraphs that ru_split cannot tell by itself; used by build_inputs.py
KINDS = {("II", 22): "QN", ("II", 41): "QNQ", ("III", 17): "QN", ("III", 26): "QN", ("IV", 16): "QNQNQ", ("VI", 64): "QN", ("VII", 2): "QNQN",
         ("VII", 16): "QN", ("VIII", 8): "QNQN", ("IX", 7): "QNN", ("X", 3): "QNQ", ("X", 7): "QNQQ", ("XI", 18): "QNQN", ("XI", 33): "QN",
         ("XIV", 14): "QN", ("XIV", 30): "QNQ", ("XV", 13): "QN", ("XV", 42): "QNQ", ("XV", 45): "QN", ("XV", 49): "QNQQNQ"}
# paragraphs with more than one character: the speakers of the speech pieces, in order, as in the English script
for _key in {(r["part"], r["paragraph"]) for r in rows}:
    _seq = []
    for _r in [r for r in rows if (r["part"], r["paragraph"]) == _key]:
        _seq.append(_r["speaker"])
    if len(set(_seq) - {"NARRATOR"}) > 1:
        QSPK[_key] = [s for i, s in enumerate(_seq) if s != "NARRATOR" and (i == 0 or _seq[i - 1] != s)]
