"""Splits Russian prose paragraphs into speaker rows WITHOUT changing a letter of the text (used by the adult gift books' build_ru_script.py).

A paragraph is cut into pieces: direct speech ("Q") and the author's words ("N").
  dash style    "— Speech,— he said,— more speech."     cut before every dash that is not at the start; a piece after a dash that starts with a small
                letter and follows speech is the author's words, the piece after the author's words is speech again
  guillemets    "...said: «Speech», he said: «more»"     cut at « and »; the quoted pieces (guillemets kept) are speech, the rest the author's words
Only paragraphs in which the English script has a character (not only the narrator) are cut; all others stay one narrator row.
The caller assigns the speakers and asserts that the pieces put back together are the source paragraph (assert_same)."""
import re

DASHES = "—"
ATTR = re.compile(r"(говор|сказал|спросил|ответил|отвечал|закричал|заговорил|продолжал|воскликнул|вскрикнул|прибавил|заметил|перебил|шепнул|промолвил|крикнул|вздохнул|возразил|молвил|подхватил|подтвердил|думает|подумал|думал)", re.I)


def _is_attr(piece):
    """The author's words after a dash: start with a small letter and name the speaking within the first six words."""
    body = piece.lstrip(DASHES + " ")
    return body[:1].islower() and bool(ATTR.search(" ".join(body.split()[:6])))


def cut_dash(text):
    """[(kind, piece)], kind 'N' or 'Q'. The text starts with a dash (or is the inside of a quotation: the first piece is then speech)."""
    idx = [m.start() for m in re.finditer(DASHES, text) if m.start() > 0]
    bounds = [0] + idx + [len(text)]
    out, prev = [], None
    for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
        p = text[a:b]
        kind = "Q" if i == 0 or prev == "N" else ("N" if _is_attr(p) else "Q")
        out.append((kind, p))
        prev = kind
    return out


def cut_guillemets(text):
    """Quoted pieces (guillemets and the punctuation right after them kept) are speech 'Q', the rest the author's words 'N'. A quotation with the
    author's words inside ("«Well,— thinks Pakhom,— what for»") is cut there as well."""
    out, buf, inq, i = [], "", False, 0
    while i < len(text):
        ch = text[i]
        if ch == "«" and not inq:
            if buf:
                out.append(("N", buf))
            buf, inq = "«", True
        elif ch == "»" and inq:
            buf += "»"
            while i + 1 < len(text) and text[i + 1] in ".,!?…;:":
                i += 1
                buf += text[i]
            inner = []
            for k, t in (cut_dash(buf) if DASHES in buf[1:] else [("Q", buf)]):
                if inner and inner[-1][0] == k:
                    inner[-1] = (k, inner[-1][1] + t)
                else:
                    inner.append((k, t))
            out.extend(inner)
            buf, inq = "", False
        else:
            buf += ch
        i += 1
    if buf:
        out.append(("N" if not inq else "Q", buf))
    return out


def cut(text):
    return cut_dash(text) if text.startswith(DASHES) else cut_guillemets(text)


def norm(s):
    return "".join(s.split())


def build(source, en_rows, alias=None, kinds=None, qspk=None, whole=()):
    """Russian voice script rows. source: [{"part", "paragraphs"}]; en_rows: the English voice script (it decides which paragraphs have characters
    and who they are; paragraph numbers are the same); alias: {speaker: speaker} (e.g. a thought is read by the same voice); kinds: {(part, n): "QNQ.."}
    forces the kinds of the pieces of a paragraph; qspk: {(part, n): [speaker per speech piece]} for paragraphs with more than one character;
    whole: paragraphs kept as ONE row of their character. Asserts that the pieces put back together are the source paragraph."""
    alias, kinds, qspk = alias or {}, kinds or {}, qspk or {}
    by = {}
    for r in en_rows:
        by.setdefault((r["part"], r["paragraph"]), []).append(alias.get(r["speaker"], r["speaker"]))
    rows = []
    for p in source:
        for n, text in enumerate(p["paragraphs"], 1):
            key = (p["part"], n)
            S = list(dict.fromkeys(x for x in by[key] if x != "NARRATOR"))
            if not S:
                pieces = [("N", text)]
            elif key in whole:
                pieces = [("Q", text)]
            else:
                pieces = cut(text)
                if key in kinds:
                    assert len(kinds[key]) == len(pieces), (key, len(pieces), [x[1][:30] for x in pieces])
                    pieces = [(k, t) for k, (_, t) in zip(kinds[key], pieces)]
            merged = []
            for k, t in pieces:      # pieces without a letter (a lone dash, a full stop) go to the previous piece; same kinds are joined
                if merged and (not any(c.isalnum() for c in t) or (merged[-1][0] == k and key not in qspk)):
                    merged[-1] = (merged[-1][0], merged[-1][1] + t)
                else:
                    merged.append((k, t))
            qs = [x for x in qspk.get(key, [])]
            for k, t in merged:
                if k == "N":
                    spk = "NARRATOR"
                elif qs:
                    spk = qs.pop(0)
                else:
                    assert len(S) == 1, (key, S, "give qspk")
                    spk = S[0]
                rows.append({"id": len(rows) + 1, "part": p["part"], "paragraph": n, "speaker": spk, "text": t.strip()})
            assert not qs, (key, "too many speakers in qspk")
            assert norm("".join(r["text"] for r in rows if (r["part"], r["paragraph"]) == key)) == norm(text), key
    assert norm("".join(r["text"] for r in rows)) == norm("".join(x for p in source for x in p["paragraphs"]))
    assert all(any(c.isalnum() for c in r["text"]) for r in rows)
    return rows
