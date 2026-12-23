#!/usr/bin/env python3
"""raw/az_u.html (az.lib.ru text_0060, F. M. Dostoevsky, "Prestuplenie i nakazanie", Complete Works vol. 5, Nauka, Leningrad 1973; the lib.ru text is cp1251, converted to UTF-8)
-> source_clean.json: six parts + epilogue, keys "1.I".."6.VIII", "E.I", "E.II" (part number . chapter number). Only mechanical changes: HTML removed, the OCR dashes "--"
become the em dash, editors' translations of foreign words (bracketed [..] and the numbered note paragraphs with their marks) are removed because they are not Dostoevsky's text,
the editors' notes at the end (Primechaniya) are not part of the novel. A few obvious scan errors are fixed (FIXES, also written to source_fixes.json)."""
import html, json, re
raw = open("raw/az_u.html", encoding="utf-8").read()
a = raw.index("<b>Часть первая</b>"); b = raw.index("П</b><b>римечания")
body = raw[a - 80:b]
chunks = re.split(r'<h4><div align="center" >\s*<p >\s*<b>([^<]+)</b>\s*</p>\s*</div></h4>', body)
# chunks: [pre, title1, text1, ...]
PARTNO = {"Часть первая": "1", "ЧАСТЬ ВТОРАЯ": "2", "ЧАСТЬ ТРЕТЬЯ": "3", "ЧАСТЬ ЧЕТВЕРТАЯ": "4", "ЧАСТЬ ПЯТАЯ": "5", "ЧАСТЬ ШЕСТАЯ": "6", "ЭПИЛОГ": "E"}
FIXES = []   # log of every change beyond the mechanical ones: [key, old, new, why]
parts, cur = [], None
for title, text in zip(chunks[1::2], chunks[2::2]):
    if title in PARTNO:
        cur = PARTNO[title]; continue
    key = f"{cur}.{title}"
    ps, note = [], False
    for m in re.finditer(r"<dd>(.*?)(?=<dd>|$)", text, flags=re.S):
        h = m.group(1)
        t0 = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("\xa0", " ").strip()
        if not t0:
            note = False; continue
        if t0.startswith("1 ") and False: pass
        if re.match(r"(<i>)?<sup>", h.strip().replace("&nbsp;", "").strip()) or t0.startswith("* "):
            note = True; continue
        if note: continue
        h = re.sub(r"<sup>.*?</sup>", "", h)
        t = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("\xa0", " ")
        t = re.sub(r"\s*\[[^\]]*\(?(?:франц|нем|лат|фр)[^\]]*\]", "", t)       # editors' translations in brackets
        t = t.replace("\x07", "")
        t = re.sub(r"\s+", " ", t).strip()
        t = t.replace(" -- ", " — ").replace("-- ", "— ").replace(" --", " —").replace("--", "—")
        t = re.sub(r"(?<=[?!.]) \* ", " ", t)       # an asterisk footnote mark
        t = re.sub(r"\s+([.,;:!?)])", r"\1", t)
        if t: ps.append(t)
    parts.append({"part": key, "paragraphs": ps})
def fix(key, old, new, why):
    p = next(x for x in parts if x["part"] == key)
    hit = [n for n, t in enumerate(p["paragraphs"]) if old in t]
    assert len(hit) >= 1, (key, old)
    for n in hit: p["paragraphs"][n] = p["paragraphs"][n].replace(old, new)
    FIXES.append([key, old, new, why])
for key, old, new, why in [
 ("1.I", "в С — м переулке", "в С—м переулке", "Dostoevsky's elided place name is printed without spaces (S—m lane)"),
 ("1.I", "к К — ну мосту", "к К—ну мосту", "same: K—n bridge"),
 ("1.III", "через В — й проспект", "через В—й проспект", "same: V—y prospect"),
 ("1.V", "на Т — в мост", "на Т—в мост", "same: T—v bridge"),
 ("2.II", "по В — му проспекту", "по В—му проспекту", "same"), ("2.II", "с В — го проспекта", "с В—го проспекта", "same"),
 ("2.VI", "к В — му.", "к В—му.", "same"), ("5.IV", "на В — м проспекте", "на В—м проспекте", "same"),
 ("2.VI", "минутy", "минуту", "scan error: Latin y in a Russian word"),
 ("5.V", "franГais", "français", "scan error: Cyrillic Г inside a French word"),
 ("3.V", "A это я ловко", "А это я ловко", "scan error: Latin A for Cyrillic А (found by comparing with ru.wikisource)"),
 ("2.III", "я Петрова, а не", "я Петровна, а не", "scan error: Petrovna (Nastasya's patronymic), cf. ru.wikisource"),
 ("1.II", "тем \x07паче", "тем паче", "stray control character"),
]:
    if "\x07" in old: continue
    fix(key, old, new, why)
# the page numbers of the printed edition (196, 298) stand alone as paragraphs
for p in parts:
    n0 = len(p["paragraphs"]); keep = []
    for t in p["paragraphs"]:
        if re.fullmatch(r"\d{1,4}", t): FIXES.append([p["part"], t, "", "page number of the printed edition removed"]); continue
        if re.fullmatch(r"\.{20,}", t) and t is p["paragraphs"][-1]:
            FIXES.append([p["part"], t[:12] + "...", "", "a line of dots at the very end of the part (a printer's ornament, not a break inside the text) removed"]); continue
        if re.fullmatch(r"\.{20,}", t):
            FIXES.append([p["part"], t[:12] + "...", "§ * * *", "a line of dots (the author's section break) shown as a section mark, the same mark as in the English"]); t = "§ * * *"
        keep.append(t)
    p["paragraphs"] = keep
import os
if os.path.exists("review/ru_fixes_accepted.json"):   # fixes accepted after the second reading (see apply_review.py)
    for ch, a, b in json.load(open("review/ru_fixes_accepted.json", encoding="utf-8")):
        p = next(x for x in parts if x["part"] == ch)
        hit = [n for n, t in enumerate(p["paragraphs"]) if a in t]
        assert len(hit) == 1, (ch, a, hit)
        p["paragraphs"][hit[0]] = p["paragraphs"][hit[0]].replace(a, b); FIXES.append([ch, a, b, "second reader"])
json.dump(FIXES, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(parts), [len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
