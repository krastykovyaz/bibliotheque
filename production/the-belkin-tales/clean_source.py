#!/usr/bin/env python3
"""raw/ws_*.wiki (ru.wikisource.org, «Повести покойного Ивана Петровича Белкина (Пушкин)» and its six sub-pages; the text there is taken from the Complete Works in 10 vols.)
-> source_clean.json. Compared token by token with raw/az_belkin.html (az.lib.ru/p/pushkin_a_s/text_0422.shtml, cp1251): differences are printed.
Editors' footnotes, links and the wiki markup are dropped; epigraphs are kept (a verse epigraph is one paragraph, its source the next); the roman numerals of «Выстрел» are kept as
"§ I", "§ II"; the book epigraph from «Недоросль» opens the foreword. FIXES lists the corrections of plain scan/typing errors."""
import difflib, html, json, re

FILES = [("0_izdatel", "I"), ("1_vystrel", "II"), ("2_metel", "III"), ("3_grobovshchik", "IV"), ("4_smotritel", "V"), ("5_baryshnya", "VI")]
FIXES = [("и не смотря на значительное", "и несмотря на значительное"),     # az.lib.ru: «несмотря»
         ("должно было ваять ему вправо", "должно было взять ему вправо"),   # scan: «ваять» (az.lib.ru: «взять»)
         ("желтую бутку", "желтую будку"),                                 # scan: «бутку» (az.lib.ru: «будку»)
         ("к Никитским воротам к обратно", "к Никитским воротам и обратно"),   # scan: «к обратно» (az.lib.ru: «и обратно»)
         ("unserer Rundleute", "unserer Kundleute"),                       # scan: R for K (az.lib.ru: Kundleute)
         ("еим переписанные", "им переписанные")]                          # scan: stray letter
NEDOROSL = ["Г-жа Простакова. То, мой батюшка, он еще сызмала к историям охотник.", "Скотинин. Митрофан по мне.", "Недоросль."]


USED = []


def strip(t):
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = t.replace("{{nbhy}}", "-").replace("''", "").replace("<br />", " ").replace("&nbsp;", " ")
    t = re.sub(r"<p style='text-indent:0px'>", "", t).replace("</p>", "")
    return t


def tale(key):
    t = open(f"raw/ws_{key}.wiki", encoding="utf-8").read()
    t = t[t.index("<onlyinclude>") + 13:t.index("</onlyinclude>")]
    t = re.sub(r"<ref>([^<]*?)\s*\(''Прим\. А\. С\. Пушкина\.''\)</ref>", lambda m: "\x00" + m.group(1) + "\x01", t)   # the author's own footnotes
    t = strip(t)
    for a, b in FIXES:
        if a in t:
            USED.append(a); t = t.replace(a, b)
    out = []
    # epigraphs
    for m in list(re.finditer(r"\{\{[Ээ]пиграф[23]\|.*?\}\}\n", t, flags=re.S)):
        pass
    if "Текст эпиграфа=" in t:                                    # Metel
        m = re.search(r"\{\{Эпиграф3\n\|Текст эпиграфа=<poem>(.*?)\{\{loop.*?</poem>\n\|Автор эпиграфа=(.*?)\.\}\}\n", t, flags=re.S)
        verse = (m.group(1) + re.search(r"\{\{loop[^\n]*\n(.*?)</poem>", t, flags=re.S).group(1))
        out += [" ".join(verse.split()), m.group(2) + "."]
        t = t[:m.start()] + t[m.end():]
    else:
        for m in re.finditer(r"\{\{[Ээ]пиграф[23]\|(?:<poem>)?(.*?)(?:</poem>)?\s*\|(.*?)\}\}\n", t, flags=re.S):
            out += [" ".join(m.group(1).split()), m.group(2).strip()]
        t = re.sub(r"\{\{[Ээ]пиграф[23]\|.*?\}\}\n", "", t, flags=re.S)
        # «Выстрел» has two {{Эпиграф2|text|source}} with nested links removed already; the regex above covers them
    # poem lines inside a paragraph: prev paragraph + verse + continuation are one paragraph
    t = re.sub(r"\n*\{\{poemx1\|\|\n?(.*?)\n?\|\}\}\n*(?:\{\{Noindent\|(.*?)\}\})?", lambda m: " " + " ".join(m.group(1).split()) + " " + (m.group(2) or ""), t, flags=re.S)
    t = re.sub(r"\{\{right\|(.*?)\}\}", r"\n\1\n", t)
    for line in t.split("\n"):
        line = " ".join(line.split())
        if not line:
            continue
        m = re.fullmatch(r"=+ ([IVX]+) =+", line)
        notes = re.findall("\x00(.*?)\x01", line)
        line = re.sub("\x00.*?\x01", "", line)
        out.append("§ " + m.group(1) if m else line)
        out += ["(" + n + ")" for n in notes]
    return out


parts = []
for key, rom in FILES:
    ps = tale(key)
    if key == "0_izdatel":
        ps = NEDOROSL + ps
    parts.append({"part": rom, "paragraphs": ps})
body = "\n".join(p for x in parts for p in x["paragraphs"])
bad = re.findall(r".{0,25}(?:\{\{|\}\}|<|>|\[\[|\]\]|&\w+;|\|).{0,25}", body)
assert not bad, bad[:10]


def tok(s):
    s = s.replace("ё", "е").replace("Ё", "Е").replace("’", "'").replace("§ ", "")
    s = re.sub(r"[—–]|--", " - ", s)
    return re.findall(r"[^\W_]+", s.lower())


d = open("raw/az_belkin.html", "rb").read().decode("cp1251", errors="replace")
d = d[d.index("Взявшись хлопотать"):]
d = d[:d.index("Примечания") if "Примечания" in d else len(d)]
d = html.unescape(re.sub(r"<[^>]*>", " ", d))
a, w = tok(d), tok(body)
print("tokens wiki", len(w), "az", len(a))
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, w, a, autojunk=False).get_opcodes():
    if op != "equal" and (i2 - i1 < 12 or j2 - j1 < 12):
        print(op, "| wiki:", " ".join(w[max(0, i1 - 3):i2 + 3]), "| az:", " ".join(a[max(0, j1 - 3):j2 + 3]))
    elif op != "equal":
        print(op, "BIG", i1, i2, j1, j2, " ".join(w[i1:i1 + 8]), "|", " ".join(a[j1:j1 + 8]))
assert len(USED) == len(FIXES), [f for f, _ in FIXES if f not in USED]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
print([len(x["paragraphs"]) for x in parts], [len(re.findall(W, " ".join(x["paragraphs"]))) for x in parts], len(re.findall(W, body)), "words")
