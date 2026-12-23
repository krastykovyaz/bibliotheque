#!/usr/bin/env python3
"""Parses raw/ru_main.wiki (ru.wikisource, «Доходное место (Островский)», taken from az.lib.ru) into per-act paragraph lists. The words are not changed, the
slips of the page included; only wiki markup is removed, the braces of the cast list are replaced by commas, stage directions printed inside a speech are set in
(brackets), and verse lines are joined with ' / '. Writes source_clean.json."""
import re, json, os, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))

DIRS = ("Антон уходит. Юсов", "Садятся.", "Аким Акимыч и Белогубов садятся.", "Полина входит.", "Молчание.", "Жадов целует у ней руку.",
        "Жадов и Полина целуют у ней руки.", "Григорий подает чай.", "Василий приносит конфекты", "Василий, по приказанию", "Юсов поднимает и подает",
        "Полина садится подле матери.", "Полина ее провожает.", "Жадов и Полина целуются.")
VERSE = ("Бери, большой тут", "Бери, что можно только взять", "На что ж привешены", "Как не на то, чтоб брать", "Чуден в свете человек", "Суетится целый век",
         "Счастия сыскать желает", "А того не вображает", "Что судьба им управляет")
BRACES = {("Юлинька |", "Полина } ее дочери."): "Юлинька, Полина, ее дочери.", ("1-й |", "2-й } чиновники."): "1-й, 2-й чиновники.",
          ("Григорий |", "Василий } половые"): "Григорий, Василий, половые."}

def clean(s):
    s = s.replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    s = re.sub("[\u00a0\u2009\u202f]", " ", s)
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()

def split_dir(s):
    """'(direction). words' -> ('(direction)', 'words')"""
    if not s.startswith("("): return "", s
    depth = 0
    for i, c in enumerate(s):
        depth += (c == "(") - (c == ")")
        if depth == 0: return s[:i + 1], s[i + 1:].lstrip(" .:")
    raise ValueError(s)

def acts():
    lines = open("raw/ru_main.wiki", encoding="utf-8").read().split("\n")
    out, a, cast, brace = [], None, False, None
    for line in lines:
        line = line.strip()
        if line.startswith("[[Категория"): break
        if line.startswith("=== ДЕЙСТВИЕ"): out.append([]); a = out[-1]; continue
        if a is None or not line or line == "1857": continue
        m = re.match(r'^<div style="text-align: center;">(.*)</div>$', line)
        if m:
            t = clean(m[1])
            if t == "ДЕЙСТВУЮЩИЕ ЛИЦА": cast = True; a.append({"k": "H", "text": "Действующие лица" if len(out) == 1 else "Лица"}); continue
            cast = False
            if t.startswith("ЯВЛЕНИЕ"): a.append({"k": "H", "text": t.capitalize()}); continue
            a.append({"k": "D", "text": t}); continue
        if cast:
            t = clean(line)
            if t.endswith("|"): brace = t; continue
            if brace: t = BRACES[(brace, t)]; brace = None
            a.append({"k": "N", "text": t}); continue
        m = re.match(r"^'''(.+?)'''(.*)$", line)
        if m:
            d, words = split_dir(clean(m[2]).lstrip(" .:"))
            a.append({"k": "S", "who": clean(m[1]), "text": (d + " " + words).strip()}); continue
        t = clean(line)
        if t.startswith(DIRS): a.append({"k": "D", "text": t}); continue
        verse = t.startswith(VERSE)
        i, dirs = len(a) - 1, []
        while a[i]["k"] == "D": dirs.insert(0, a.pop(i)["text"]); i -= 1
        assert a[i]["k"] == "S", (t, a[i])
        sep = " / " if verse and a[i].get("verse") else " "
        a[i]["text"] += "".join(f" ({d})" for d in dirs) + sep + t
        a[i]["verse"] = verse
    return out

def render(u, first):
    if u["k"] == "H": return "§ " + u["text"]
    if u["k"] == "S": return u["who"].upper() + ". " + u["text"]
    if u["k"] == "D": return u["text"] if first else f"({u['text']})"
    return u["text"]

if __name__ == "__main__":
    A = acts()
    assert len(A) == 5
    res = []
    for p, a in zip(["I", "II", "III", "IV", "V"], A):
        seen, ps = False, []
        for u in a:
            ps.append(render(u, u["k"] == "D" and not seen))
            if u["k"] == "D": seen = True
        res.append({"part": p, "paragraphs": ps, "other_blocks": []})
        print(p, len(ps), len(" ".join(ps).split()))
    json.dump(res, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
