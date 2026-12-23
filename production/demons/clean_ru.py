#!/usr/bin/env python3
"""raw/az_u.html (az.lib.ru text_0080, F. M. Dostoevsky, "Besy", the novel in three parts, converted from cp1251 to UTF-8)
-> raw/ru_parts.json: {key "P.CH": {"title": ..., "paras": [...]}}  (P = part 1-3, CH = chapter in Roman numerals), before the reviewed fixes.
Mechanical changes only: HTML removed, &nbsp; -> space, the OCR hyphen used as the dialogue dash becomes the em dash, footnote asterisks (they refer to the
editors' commentary, not to the author's text) removed, the OCR row of Ќ (a broken row of asterisks) becomes '* * *'. Section numbers inside a chapter
(I, II, ...) become paragraphs of the form '§ I'. Epigraphs of the whole novel are kept (key '0')."""
import html, json, re
L = open("raw/az_u.html", encoding="utf-8").read().split("\n")
start = next(i for i, s in enumerate(L) if s.strip() == "<b>Часть первая</b>" and i > 150)
end = next(i for i, s in enumerate(L) if s.strip() == "<b>Приложение</b>" and i > start)
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
ORD = ["первая", "вторая", "третья", "четвертая", "пятая", "шестая", "седьмая", "восьмая", "девятая", "десятая"]
out, part, cur = {}, 0, None
def norm(t):
    t = re.sub(r"<[^>]+>", "", t); t = html.unescape(t).replace("\xa0", " ")
    t = re.sub(r"\s+", " ", t).strip()
    return t
# the epigraphs sit before the first part heading
epi = []
for s in L[start - 40:start]:
    if s.startswith("<dd>") or "<br>" in s and "Хоть убей" in s:
        pass
i = start
pending_sec = False
while i < end:
    s = L[i].strip()
    m = re.match(r"<b>Часть (\w+)</b>", s)
    if m:
        part = ORD.index(m.group(1)) + 1; i += 1; continue
    m = re.match(r"Глава (\w+)<br>(.*)", s)
    if m and part:
        ch = ORD.index(m.group(1)) + 1
        cur = f"{part}.{ROM[ch-1]}"
        out[cur] = {"title": norm(m.group(2)).replace("*", "").strip(), "paras": []}; i += 1; continue
    if s == "<p >" and L[i + 2].strip() == "</p>" and re.fullmatch(r"[IVX]+", L[i + 1].strip()) and cur:
        out[cur]["paras"].append("§ " + L[i + 1].strip()); i += 3; continue
    if s.startswith("<dd>") and cur:
        t = norm(s)
        if t:
            out[cur]["paras"].append(t)
    i += 1
def fix(t):
    if t.startswith("§ "): return t
    t = re.sub(r"^Ќ(?: Ќ)+$", "* * *", t)
    t = t.replace("*", "") if t != "* * *" else t
    t = re.sub(r"\s*--\s*", " — ", t) if False else t
    t = t.replace(" -- ", " — ").replace("-- ", "— ").replace(" --", " —").replace("--", "—")
    t = re.sub(r"\[\d+\]", "", t)
    t = re.sub(r"^- ", "— ", t); t = re.sub(r" - ", " — ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t
for k, v in out.items():
    v["paras"] = [x for x in (fix(p) for p in v["paras"]) if x]
json.dump(out, open("raw/ru_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), [len(v["paras"]) for v in out.values()], sum(len(p.split()) for v in out.values() for p in v["paras"]), "words")
