#!/usr/bin/env python3
"""Russian text of Eugene Onegin from raw/ru_N.wiki (ru.wikisource.org, text of the Complete Works of 1977, modern spelling).
chapter(c) -> list of items: {"kind": "stanza"|"omitted"|"letter"|"song"|"heading", "label": "XII" (roman numerals as the poet numbers them),
"lines": [...], "paras": [[...], ...]} .  Footnote references, epigraphs, editorial templates and the poet's dotted lines are dropped
(the dots become "omitted" items so that the numbering stays visible)."""
import re, sys, json
def roman_to_int(s):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}; t = 0
    for a, b in zip(s, s[1:] + " "):
        t += -v[a] if b in v and v[b] > v[a] else v[a]
    return t
def int_to_roman(n):
    out = ""
    for val, r in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= val: out += r; n -= val
    return out
def clean(l):
    l = re.sub(r"\{\{Rfloat\|[^}]*\}\}", "", l)
    l = re.sub(r"\{\{indent\|[^|}]*\|([^}]*)\}\}", r"\1", l)        # {{indent|ghost|text}} -> text
    l = re.sub(r"\{\{indent\|[^}]*\}\}", "", l)
    l = re.sub(r"\{\{lang\|\w+\|([^}]*)\}\}", r"\1", l)
    l = re.sub(r"\{\{anchor\|[^}]*\}\}", "", l)
    l = re.sub(r"\[\[:?[^\]|]*\|([^\]]*)\]\]", r"\1", l)
    l = re.sub(r"\[\[([^\]]*)\]\]", r"\1", l)
    l = l.replace("''", "").replace("<em>", "").replace("</em>", "").replace("&nbsp;", "\u00a0")
    return re.sub(r"[ \t]+$", "", l)
def chapter(c):
    t = open(f"raw/ru_{c + 1}.wiki", encoding="utf-8").read()
    body = t[t.index("{{#tag:poem|") + len("{{#tag:poem|"):]
    body = re.sub(r"<ref[^>]*/>", "\x00", body)
    body = re.sub(r"<ref[^>]*>(?:(?!</ref>).)*</ref>", "\x00", body, flags=re.S)
    body = re.sub(r"(?<=[^\W\d_])('')?\x00(?=[^\W\d_])", " ", body.replace("''\x00", "\x00"))   # reference glued between two words: a space
    body = body.replace("\x00", "")
    body = body[:re.search(r"\n\|?\}\}\s*\n+===", body).start()]
    body = re.sub(r"<div[^>]*>\{\{razr\|[^}]*\}\}</div>", "", body)
    body = re.sub(r"\{\{[Ээ]пиграф\|(?:(?!\n\{\{poem-section|\n\n).)*?\}\}\s*\n", "", body, flags=re.S)   # epigraphs (first lines of the chapter)
    items, cur = [], None
    def new(kind, label):
        nonlocal cur
        cur = {"kind": kind, "label": label, "paras": [[]]}; items.append(cur)
    for raw in body.split("\n"):
        raw = re.sub(r"^\{\{anchor\|[^}]*\}\}", "", raw)
        m = re.match(r"\{\{poem-section\|(.*)\}\}\s*$", raw)
        if m:
            h = m.group(1)
            nums = re.findall(r"\{\{roman\|(\d+)\}\}", h)
            if nums and not re.search(r"\{\{uc", h):
                for n in nums:
                    new("stanza", int_to_roman(int(n)))
                if len(nums) > 1: cur["multi"] = nums
            elif re.fullmatch(r"[IVXLC]+\.?", h.strip()):
                new("stanza", h.strip().rstrip("."))
            else:
                new("song" if "Песня" in h else "letter", re.sub(r"\{\{uc\||\}\}", "", h))
            continue
        if re.match(r"\{\{re\|", raw):
            new("letter", "Письмо Онегина к Татьяне"); continue
        if raw.startswith("{{ext"):
            if cur and cur["kind"] != "omitted_marker":
                cur.setdefault("dots", 0); cur["dots"] += 1
            continue
        if cur is None:
            continue
        s = clean(raw)
        if not s.strip():
            if cur["paras"][-1]: cur["paras"].append([])
            continue
        if re.match(r"\{\{indent\|", raw) and not raw.startswith("{{indent|2}}") and cur["paras"][-1]:
            cur["paras"][-1][-1] += " " + s.strip()          # a verse line broken between two printed lines
        else:
            cur["paras"][-1].append(s.strip())
    for it in items:
        it["paras"] = [p for p in it["paras"] if p]
        it["lines"] = [l for p in it["paras"] for l in p]
    return items
if __name__ == "__main__":
    c = int(sys.argv[1])
    for it in chapter(c):
        print(it["kind"], it["label"], len(it["lines"]), it.get("dots", ""), it.get("multi", ""), "|", (it["lines"][0][:35] if it["lines"] else ""))
