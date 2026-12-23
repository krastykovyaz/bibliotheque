#!/usr/bin/env python3
"""Parses raw/ru_main.wiki (ru.wikisource, «Свои люди — сочтёмся (Островский)») into per-act paragraph lists. The words are not changed, the
transcription slips of the page included; only wiki markup and one «????» placeholder are removed, and a speech that a standalone stage direction interrupts is joined, the
direction in brackets. raw/ru_check.wiki is the second Wikisource transcription (from az.lib.ru), kept for comparison only. Writes source_clean.json."""
import re, json, os, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))

SPEECH = re.compile(r"^\{\{[Рр]еплика\s*\|([^|{}]+?)\s*(?:\|((?:[^{}]|\{\{razr\|[^{}]*\}\})*))?\}\}\s*(.*)$")

def clean(s):
    s = re.sub(r"\{\{razr\|([^{}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{[Рр]емарка\|([^{}]*)\}\}", r"(\1)", s)
    s = s.replace("''", "").replace("&nbsp;", " ").replace(" ????", "")      # «????»: a placeholder left on the page (the second transcription has nothing there)
    assert "{" not in s and "}" not in s and "<" not in s, s
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()

def acts():
    out, a, cast = [], None, []
    for line in open("raw/ru_main.wiki", encoding="utf-8").read().split("\n"):
        line = re.sub("[\u00a0\u2009\u202f]", " ", line).strip()
        if line.startswith("== Примечания"): break
        if line.startswith("* "): cast.append({"k": "N", "text": clean(line[2:])}); continue
        if line.startswith("== Действие"):
            out.append([]); a = out[-1]
            if len(out) == 1: a += [{"k": "H", "text": "Действующие лица"}] + cast
            continue
        if a is None or not line or line == "</div>": continue
        if line.startswith("=== "): a.append({"k": "H", "text": line.strip("= ").capitalize()}); continue
        m = re.match(r"^\{\{rem\|(.*)\}\}$", line)
        if m:
            if clean(m[1]) != "Конец.": a.append({"k": "D", "text": clean(m[1])})
            continue
        m = SPEECH.match(line)
        if m:
            d = "(" + clean(m[2]) + ") " if m[2] else ""
            head, sep, tail = clean(m[3]).partition(" Рисположенский. И бысть")     # two speeches printed on one line
            a.append({"k": "S", "who": m[1], "text": d + head})
            if sep: a.append({"k": "S", "who": "Рисположенский", "text": "И бысть" + tail})
            continue
        m = re.match(r"^\{\{razr\|([^{}]*?)\.\}\}\s*(.*)$", line)
        if m: a.append({"k": "S", "who": m[1], "text": clean(m[2])}); continue
        dirs = []                                    # a line without a label goes on with the last speech
        while a[-1]["k"] == "D": dirs.insert(0, a.pop()["text"])
        assert a[-1]["k"] == "S", line
        a[-1]["text"] += "".join(f" ({d})" for d in dirs) + " " + clean(line)
    return out

def render(u):
    if u["k"] == "H": return "§ " + u["text"]
    if u["k"] == "S": return u["who"].upper() + ". " + u["text"]
    if u["k"] == "D": return f"({u['text']})"
    return u["text"]

if __name__ == "__main__":
    A = acts()
    assert len(A) == 4
    res = []
    for p, a in zip(["I", "II", "III", "IV"], A):
        ps = [render(u) for u in a]
        first = next(i for i, u in enumerate(a) if u["k"] == "D")
        ps[first] = a[first]["text"]                 # the set of the act, without brackets
        res.append({"part": p, "paragraphs": ps, "other_blocks": []})
        print(p, len(ps), sum(u["k"] == "S" for u in a))
    json.dump(res, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
