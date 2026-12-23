#!/usr/bin/env python3
"""Wikisource (ru) 'Война и мир (Толстой)' Том 1-4 + Эпилог (the text of the 1937 Complete Works in 90 vols, vols 9-12) -> raw/ru_ws.json
{ "<vol>.<part>.<chapter roman>": {"paragraphs": [...], "footnotes_inserted": n} }, volume 5 = the epilogue (parts 1,2). Footnote translations are put in [..] after their marker."""
import re, json, html, sys
ROM = re.compile(r"^[IVXLCХІ]+\.?$")  # note the Cyrillic Х that occurs in the scans
def rom(s): return s.strip().rstrip(".").replace("Х", "X").replace("І", "I")
def clean(s, notes):
    s = re.sub(r'<span><span class="noprint ws-noexport pagenumber".*?</span></span>', "", s, flags=re.S)
    s = re.sub(r'<span class="noprint[^>]*>.*?</span>', "", s, flags=re.S)
    s = s.replace("<br />", " ").replace("<br/>", " ").replace("<br>", " ")
    def fn(m):
        n = m.group(1)
        t = notes.get(n)
        return " [" + t + "]" if t else ""
    s = re.sub(r'<sup id="cite&#95;ref-n(\d+)&#95;[^"]*" class="reference">.*?</sup>', fn, s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace(" [", " [").replace(" ]", "]")
    return s
first_unnumbered = []
def parse(path, vol, nparts_offset=0):
    h = open(path, encoding="utf-8").read()
    notes = {}
    for m in re.finditer(r'<li id="cite&#95;note-n(\d+)-\d+">(.*?)</li>', h, re.S):
        t = re.sub(r"<[^>]+>", "", re.search(r'<span class="reference-text">(.*?)</span>\s*$', m.group(2).strip(), re.S).group(1) if re.search(r'<span class="reference-text">', m.group(2)) else "")
        notes[m.group(1)] = html.unescape(re.sub(r"\s+", " ", t)).strip()
    h = h[h.find('<div class="drama text">'):]
    h = h[:h.find('<ol class="references">')] if '<ol class="references">' in h else h
    out, part, chap, ch_key, order = {}, 0, None, None, []
    pat = re.compile(r'<h3[^>]*>(.*?)</h3>|<div role="heading"[^>]*>(.*?)</div>|<div style="text-align: ?center;?">(.*?)</div>|<p>(.*?)</p>', re.S)
    for m in pat.finditer(h):
        h3, dv, ctr, p = m.groups()
        t = None
        if h3 is not None or dv is not None or ctr is not None:
            t = clean(h3 or dv or ctr or "", notes)
            if re.match(r"^ЧАСТЬ", t) or t.startswith("ЭПИЛОГ"):
                part += 1; ch_key = None; continue
            if ROM.match(t):
                ch_key = f"{vol}.{part}.{rom(t)}"; out[ch_key] = []; order.append(ch_key); continue
            if re.fullmatch(r"[—\-–\s]*", t): continue
            if vol == 3 and part == 1 and len(t) < 5: continue   # a table of letters/numbers
            print("heading?", vol, part, repr(t[:60])); continue
        s = clean(p, notes)
        if not s: continue
        if ch_key is None:
            if part == 0: continue
            ch_key = f"{vol}.{part}.I"; out[ch_key] = []; order.append(ch_key); first_unnumbered.append(ch_key)
        out[ch_key].append(s)
    return out, order
if __name__ == "__main__":
    res = {}
    for vol, f in ((1, "raw/ws_t1.html"), (2, "raw/ws_t2.html"), (3, "raw/ws_t3.html"), (4, "raw/ws_t4.html"), (5, "raw/ws_ep.html")):
        o, order = parse(f, vol)
        res.update(o)
        from collections import Counter
        c = Counter(k.split(".")[1] for k in order)
        print(vol, dict(c), sum(len(v) for v in o.values()), "paragraphs")
    print("first chapter without numeral:", first_unnumbered)
    json.dump(res, open("raw/ru_ws.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(res), "chapters", sum(len(" ".join(v).split()) for v in res.values()), "words")
