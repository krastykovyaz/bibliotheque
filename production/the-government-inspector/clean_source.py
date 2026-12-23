#!/usr/bin/env python3
"""The Government Inspector: raw/w_*.html (ru.wikisource.org «Ревизор (Гоголь)»: cast page + Действие I-V; the text is that of the Academy
edition, Полное собрание сочинений, vol. 4, 1951) -> raw/units.json (one unit = one paragraph of the play) and source_clean.json.
Compared word for word with raw/lib.html (az.lib.ru/g/gogolx_n_w/text_0070.shtml, the 1967 seven-volume edition): see compare_source.py.
The text is exactly as published: only the footnote marks and the Wikisource furniture are removed, no-break spaces become spaces, and the
FIXES below (the only changes) are applied. Units: epi (epigraph), head (heading), cast (list of characters), note (remarks for the actors),
act / scene (headings), dir (stage direction: a whole paragraph), speech (label, rem = the direction after the label, text; text may hold
directions in brackets), cont (the same speaker goes on after a direction paragraph: text only), together (the word «Вместе:»).
In source_clean.json a speech is «Label (rem). text», a direction paragraph «(…)», a heading «§ …»."""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html.parser import HTMLParser

ACTS = ["I", "II", "III", "IV", "V"]
FIXES = []          # (wrong, right, why): none was needed: the Wikisource copy has no scanning errors that the second copy shows


class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.out, s.cur, s.skip, s.stack, s.stop = [], None, 0, [], False

    def begin(s, kind):
        s.end(); s.cur = {"kind": kind, "parts": []}

    def end(s):
        if s.cur is not None:
            s.out.append(s.cur); s.cur = None

    def handle_starttag(s, tag, attrs):
        c = dict(attrs).get("class") or ""
        s.stack.append((tag, c))
        if s.stop:
            return
        if tag == "style" or (tag == "sup" and "reference" in c) or "mw-editsection" in c or "mw-heading" in c and tag == "span" or tag == "math":
            s.skip += 1; return
        if s.skip:
            if tag in ("span", "sup", "style", "math"):
                s.skip += 1
            return
        if tag == "div" and "references-small" in c:
            s.stop = True
        elif tag in ("h2", "h3", "p", "td"):
            s.begin(tag)
        elif tag == "div" and c == "rem":
            s.begin("rem")
        elif tag == "br" and s.cur is not None:
            s.cur["parts"].append(("t", " "))
        elif tag == "span" and c == "razr2" and s.cur is not None:
            s.cur["parts"].append(("L+", ""))
        elif tag == "small" and s.cur is not None:
            s.cur["parts"].append(("D+", ""))

    def handle_endtag(s, tag):
        if not s.stack:
            return
        t, c = s.stack.pop()
        if s.stop:
            return
        if s.skip:
            if t in ("span", "sup", "style", "math"):
                s.skip -= 1
            return
        if tag in ("h2", "h3", "p", "td") or (tag == "div" and c == "rem"):
            s.end()
        elif tag == "span" and c == "razr2" and s.cur is not None:
            s.cur["parts"].append(("L-", ""))
        elif tag == "small" and s.cur is not None:
            s.cur["parts"].append(("D-", ""))

    def handle_data(s, d):
        if not (s.stop or s.skip or s.cur is None):
            s.cur["parts"].append(("t", d))


def blocks(name):
    s = open(os.path.join(HERE, "raw", f"w_{name}.html"), encoding="utf-8").read()
    p = P(); p.feed(s[s.find('<div class="text">'):]); p.end()
    return p.out


def norm(t):
    return re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip()


def flat(parts):
    return norm("".join(t for k, t in parts if k == "t"))


def dirs(text):
    """inner spaces of a bracket are typography: «( Поскальзывается … )» -> «(Поскальзывается …)»"""
    return re.sub(r"\(\s+", "(", re.sub(r"\s+\)", ")", text))


U = []
def add(part, k, **kw):
    U.append({"part": part, "k": k, **kw})

# ---- front matter (goes to the start of Act I): epigraph, characters, remarks to the actors
cast = blocks("Действующие_лица")
EPI = "На зеркало неча пенять, коли рожа крива.\nНародная пословица."
page = open(os.path.join(HERE, "raw", "w_Действующие_лица.html"), encoding="utf-8").read()
assert "На зеркало неча пенять" in page and "Народная пословица" in page
add("I", "epi", text=EPI)
add("I", "head", text="Действующие лица")
tds = [flat(b["parts"]) for b in cast if b["kind"] == "td"]
tds = [t for t in tds if t and not t.startswith("}")]
ITEMS, i = [], 0
GROUP = {"Петр Иванович Добчинский": 2, "Федор Иванович Люлюков": 3, "Свистунов": 3}      # brace groups: names (count) and the line next to the brace
while i < len(tds):
    t = tds[i]
    if t in GROUP:
        # layout: name, description (beside the brace), further names
        n = GROUP[t]
        desc = tds[i + 1]
        names = [t] + tds[i + 2:i + 2 + (n - 1)]
        ITEMS.append(", ".join(names) + " — " + desc.rstrip(".") + ".")
        i += 1 + 1 + (n - 1)
    else:
        ITEMS.append(t); i += 1
for t in ITEMS:
    add("I", "cast", text=t)
head_i = [i for i, b in enumerate(cast) if b["kind"] in ("h2", "h3")]
assert flat(cast[head_i[1]]["parts"]) == "Характеры и костюмы" and flat(cast[head_i[2]]["parts"]) == "Замечания для господ актеров"
add("I", "head", text="Характеры и костюмы")
add("I", "head", text="Замечания для господ актеров")
for b in cast[head_i[2] + 1:]:
    if b["kind"] == "p" and flat(b["parts"]):
        add("I", "note", text=flat(b["parts"]))
    elif b["kind"] == "h2":
        break

# ---- the five acts
for a in ACTS:
    last_label = None
    for b in blocks(f"Действие_{a}"):
        t = flat(b["parts"])
        k = b["kind"]
        if k == "h2":
            if "Примечания" in t:
                break
            add(a, "act", text=t)
        elif k == "h3":
            add(a, "scene", text=t)
        elif k == "rem":
            if t == "Немая сцена.":
                add(a, "head", text="Немая сцена")
            else:
                add(a, "dir", text=dirs(t))
        elif k in ("p", "td"):
            if not t:
                continue
            if t == "Вместе:":
                add(a, "together", text=t); continue
            pr = b["parts"]
            if pr[0][0] == "L+":
                j = next(n for n, (kk, _) in enumerate(pr) if kk == "L-")
                label = norm("".join(x for kk, x in pr[1:j] if kk == "t"))
                tail = pr[j + 1:]
                # the direction between the label and the full stop
                rem = ""
                if tail and tail[0][0] == "t" and not tail[0][1].strip() and len(tail) > 1 and tail[1][0] == "D+":
                    d = next(n for n, (kk, _) in enumerate(tail) if kk == "D-")
                    rem = dirs(norm("".join(x for kk, x in tail[2:d] if kk == "t")))
                    tail = tail[d + 1:]
                body = "".join(("<D>" if kk == "D+" else "</D>" if kk == "D-" else x) for kk, x in tail)
                body = norm(body)
                assert body.startswith("."), (a, label, body[:40])
                body = body[1:].strip()
                last_label = label
                add(a, "speech", label=label, rem=rem, text=body)
            else:
                body = norm("".join(("<D>" if kk == "D+" else "</D>" if kk == "D-" else x) for kk, x in pr))
                add(a, "cont", label=last_label, text=body)
        else:
            raise SystemExit(("unexpected block", a, k, t[:40]))

# directions: <D>…</D> -> the text of the bracket, brackets kept (they are in the published text)
for u in U:
    if "text" in u and "<D>" in u["text"]:
        u["text"] = dirs(re.sub(r"\s*<D>\s*", " ", re.sub(r"\s*</D>", "", u["text"]))).strip()
    if "text" in u and u["k"] in ("speech", "cont"):
        u["text"] = dirs(u["text"])
for f in FIXES:
    pass
# every bracket of a speech is a direction and the other way round (no stray bracket)
for u in U:
    if u["k"] in ("speech", "cont"):
        t = u["text"]
        assert t.count("(") == t.count(")"), t[:60]
json.dump(U, open(os.path.join(HERE, "raw", "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def plain(u):
    k = u["k"]
    if k == "speech":
        return f"{u['label']}{' ' + u['rem'] if u['rem'] else ''}. {u['text']}"
    if k in ("cont", "epi", "cast", "note", "together"):
        return u["text"]
    if k in ("head", "act", "scene"):
        return "§ " + u["text"]
    return u["text"] if u["text"].startswith("(") else f"({u['text']})"


src = []
for a in ACTS:
    src.append({"part": a, "paragraphs": [plain(u) for u in U if u["part"] == a], "other_blocks": []})
json.dump(src, open(os.path.join(HERE, "source_clean.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = lambda s: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", s))
print("units", len(U), "| paragraphs per act", [len(x["paragraphs"]) for x in src], "| words", [sum(W(p) for p in x["paragraphs"]) for x in src])
