#!/usr/bin/env python3
"""helper: raw/ws_index.html -> chapters (list of (key, title, [paragraphs])), footnote marks removed, editorial footnote paragraphs set aside."""
import html, re
KEYS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII"]

def wikisource(path="raw/ws_index.html"):
    h = open(path, encoding="utf-8").read()
    h = h[h.find('class="mw-content-ltr mw-parser-output"'):]
    h = h[:h.find('Примечания</h2>')]
    parts = re.split(r'<h3[^>]*>', h)[1:]
    out = []
    for k, chunk in zip(KEYS, parts):
        title = html.unescape(re.sub(r'<[^>]+>', '', chunk.split('</h3>')[0])).replace('\xa0', ' ').strip()
        title = title.split('. ', 1)[1]
        paras, notes = [], []
        for p in re.findall(r'<p[^>]*>(.*?)</p>', chunk, flags=re.S):
            isnote = bool(re.match(r'\s*<sup[^>]*>\s*\d+\s*</sup>', p))
            p = re.sub(r'<sup[^>]*>.*?</sup>', '', p, flags=re.S)
            t = html.unescape(re.sub(r'<[^>]+>', '', p)).replace('\xa0', ' ').replace('́', '')
            t = re.sub(r'\s+', ' ', t).strip()
            if not t: continue
            (notes if isnote else paras).append(t)
        out.append((k, title, paras, notes))
    return out

if __name__ == "__main__":
    tot = 0
    for k, t, p, n in wikisource():
        w = sum(len(x.split()) for x in p); tot += w
        print(k, t, len(p), w, n)
    print(tot)
