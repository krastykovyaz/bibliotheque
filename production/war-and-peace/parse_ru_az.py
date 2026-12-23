#!/usr/bin/env python3
"""az.lib.ru text_0040/0050/0060/0070 (Tolstoy, Complete Works in 90 vols, vols 9-12, as Lib.ru) -> raw/ru_az.json (same layout as ru_ws.json; volume 5 = the epilogue)."""
import re, json, html, collections
ROMAN = re.compile(r"^[IVXLCХІ]+\.?$")
def rom(s): return s.strip().rstrip(".").replace("Х", "X").replace("І", "I")
def txt(s):
    s = re.sub(r"<[^>]+>", "", s); s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()
res = {}
first_unnumbered = []
for vol, n in ((1, "0040"), (2, "0050"), (3, "0060"), (4, "0070")):
    s = open(f"raw/az_{n}.html", "rb").read().decode("cp1251", errors="replace")
    i = s.find("ТОМ"); s = s[s.find("<h4>", s.find("Война и мир") + 20):]
    # footnotes block
    k = s.find("Примечания</b>")
    body, fns = s[:k], s[k:]
    notes, cur = {}, None
    for line in re.split(r"\n(?=<dd>)", fns):
        m = re.match(r"<dd>(?:&nbsp;)*(?:<b>)?<u>(\d+)</u>(?:</b>)?\s*(.*)", line, re.S)
        if m: cur = m.group(1); notes[cur] = txt(m.group(2))
        elif cur and line.startswith("<dd>"):
            t = txt(line)
            if t.startswith("--"): t = "—" + t[2:]
            notes[cur] += " " + t
    part, ch = 0, None
    pat = re.compile(r"<h4>(.*?)</h4>|<dd>(.*?)(?=\n<dd>|\n<h4>|$)", re.S)
    epi = False
    for m in pat.finditer(body):
        h, p = m.groups()
        if h is not None:
            t = txt(h)
            if t.startswith("ЭПИЛОГ"): epi = True; part = 0; ch = None; continue
            if t.startswith("ЧАСТЬ"): part += 1; ch = None; continue
            if t.startswith(("ОБЗОР", "УКАЗАТЕЛЬ", "ПРЕДИСЛОВИЕ", "РЕДАКЦИОННЫЕ")): break
            if t.startswith("ТОМ") or t in ("Лев Николаевич Толстой", "Война и мир") or t.startswith("Предисловие"): continue
            if ROMAN.match(t):
                v = 5 if epi else vol
                ch = f"{v}.{part}.{rom(t)}"; res[ch] = []; continue
            print("heading?", vol, part, repr(t[:60])); continue
        def fn(m2): 
            t = notes.get(m2.group(1)); return (" [" + t + "]") if t else ""
        p = re.sub(r"<sup>(?:<b>)?<u>(\d+)</u>(?:</b>)?</sup>", fn, p)
        t = txt(p)
        if t.startswith("--"): t = "—" + t[2:]
        t = t.replace(" -- ", " — ").replace("[--", "[—").replace("--", "—")
        if not t: continue
        if ch is None and part == 0: continue
        if ch is None:   # the first chapter of a part has no numeral in the scan
            v = 5 if epi else vol; ch = f"{v}.{part}.I"; res[ch] = []; first_unnumbered.append(ch)
        if "ПЕЧАТНЫЕ ВАРИАНТЫ" in t:      # the apparatus after the epilogue ("Конец. ПЕЧАТНЫЕ ВАРИАНТЫ ...")
            t = t.split("ПЕЧАТНЫЕ ВАРИАНТЫ")[0].strip(); res[ch].append(t.removesuffix("Конец.").strip()); break
        res[ch].append(t)
c = collections.Counter(tuple(k.split(".")[:2]) for k in res)
print(sorted(c.items()))
print("first chapter without numeral:", first_unnumbered)
print(len(res), sum(len(" ".join(v).split()) for v in res.values()), "words")
json.dump(res, open("raw/ru_az.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
