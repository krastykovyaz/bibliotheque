#!/usr/bin/env python3
"""Parses raw/ru_main.wiki (ru.wikisource, «Бесприданница (Островский)/Версия 2») into per-act paragraph lists. The words are not changed, the
transcription slips of the page included; only wiki markup is removed, footnotes are set in [square brackets] where they stand, verse lines are joined
with ' / ', and two speeches printed on one line are separated. Writes source_clean.json."""
import re, json, os, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))

NAMES = "Паратов, Вожеватов и Робинзон|Вожеватов и Робинзон|Евфросинья Потаповна|Евфросинья Потапвна|Огудалова|Отудалова|Лариса|Карандышев|Карандашев|Паратов|Пиратов|Кнуров|Вожеватов|Робинзон|Гаврило|Иван|Илья|Все"
LAB = re.compile(r"^(%s)(?:,?\s*(\((?:[^()]|\([^()]*\))*\))\s*[.:]?|\s*[.:])\s*'?\s*(.*)$" % NAMES)
COMMA = ("Иван, Василий Данилыч, «Ласточка»", "Карандышев, Не обижайте", "Паратов, Ничтожество", "Лариса, Неужели")   # the label ends with a comma on the page
INLINE = re.compile(r"(?<=[?.!]) (?=(?:Паратов|Робинзон|Вожеватов|Лариса)\. (?:Так, просто|Так вот, Вася|Иван, подай|Вы запрещаете))|(?<=[?.!]) (?=(?:Паратов, Вожеватов и Робинзон\. Ура|Вожеватов и Робинзон\. Браво|Евфросинья Потапвна \())")

def clean(s):
    s = re.sub(r"<ref[^>]*>(.*?)</ref>", r" [\1]", s)
    s = s.replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("_", "")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()

def verse(n):
    """line numbers of the page that are sung or recited verse"""
    return n in (1018, 1020, 1056, 1076, 2192, 2194, 2196, 2198, 2202, 2204, 2206, 2208, 827, 829)

def acts():
    lines = open("raw/ru_main.wiki", encoding="utf-8").read().split("\n")
    out, a, cast = [], None, False
    for n, line in enumerate(lines, 1):
        line = re.sub("[\u00a0\u2009\u202f]", " ", line).strip()
        if line.startswith("=== КОММЕНТАРИИ"): break
        if line.startswith("=== ДЕЙСТВИЕ"): out.append([]); a = out[-1]; continue
        if a is None or not line or re.match(r"^\d+ октября", line): continue
        m = re.match(r'^<div style="text-align: center;">(.*)</div>$', line)
        if m:
            t = clean(m[1])
            if t == "ЛИЦА:": cast = True; a.append({"k": "H", "text": "Действующие лица" if len(out) == 1 else "Лица"}); continue
            if t.startswith("ЯВЛЕНИЕ"): cast = False; a.append({"k": "H", "text": t.capitalize()}); continue
            if len(out) == 1 and t.startswith("Действие происходит"): a.append({"k": "N", "text": t}); continue
            cast = False
            if a and a[-1]["k"] == "D": a[-1]["text"] += " " + t
            else: a.append({"k": "D", "text": t})
            continue
        if cast: a.append({"k": "N", "text": clean(line)}); continue
        if line.startswith("{*"):                                      # the author's translation of the Romani words above
            a[-1]["text"] += " [" + clean(line[2:-1]) + "]"; continue
        if line.startswith("Голос в окно") or line.startswith("Робинзон и Вожеватов раскланиваются"):
            a.append({"k": "D", "text": clean(line)}); continue
        for piece in INLINE.split(line):
            piece = clean(piece)
            m = LAB.match(piece)
            if not m and piece.startswith(COMMA): m = re.match(r"^(\w+),()\s*(.*)$", piece)
            if m:
                a.append({"k": "S", "who": m[1], "text": (m[2] + " " if m[2] else "") + m[3]}); continue
            if verse(n):
                if a[-1]["k"] == "V": a[-1]["text"] += " / " + piece; continue
                if a[-1]["k"] == "D": a.append({"k": "V", "text": piece}); continue
                i = len(a) - 1
                a[i]["text"] += (" / " if verse(n - 2) else " ") + piece; continue
            i = len(a) - 1
            dirs = []
            while a[i]["k"] == "D": dirs.insert(0, a.pop(i)["text"]); i -= 1
            assert a[i]["k"] == "S", (n, piece, a[i])
            if piece.startswith("Огудалова садится. "):
                piece = "(Огудалова садится.) " + piece[len("Огудалова садится. "):]
            a[i]["text"] += "".join(f" ({d})" for d in dirs) + " " + piece
    return out

def render(u, first):
    if u["k"] == "H": return "§ " + u["text"]
    if u["k"] == "S": return u["who"].upper() + ". " + u["text"]
    if u["k"] == "D": return u["text"] if first else f"({u['text']})"
    return u["text"]

if __name__ == "__main__":
    A = acts()
    assert len(A) == 4
    res = []
    for p, a in zip(["I", "II", "III", "IV"], A):
        seen, ps = False, []
        for u in a:
            ps.append(render(u, u["k"] == "D" and not seen))
            if u["k"] == "D": seen = True
        res.append({"part": p, "paragraphs": ps, "other_blocks": []})
        print(p, len(ps))
    json.dump(res, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
