#!/usr/bin/env python3
"""raw/en_djvu.xml -> raw/en_paras.json: chapters of paragraphs, rebuilt from line indents; running heads and page numbers dropped."""
import json, re, xml.etree.ElementTree as ET
def fit(pts):
    n = len(pts); my = sum(p[0] for p in pts)/n; mx = sum(p[1] for p in pts)/n
    d = sum((p[0]-my)**2 for p in pts)
    a = sum((p[0]-my)*(p[1]-mx) for p in pts)/d if d else 0
    return a, mx - a*my
from collections import Counter
CNT = Counter(w.lower() for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", open('raw/en_djvu.txt').read()))
WORDS = set(w.strip().lower() for w in open('/usr/share/dict/words'))
def isw(w):
    w = w.lower().strip('.,;:!?"\'')
    return w in WORDS or any(w.endswith(s) and (w[:-len(s)] in WORDS or w[:-len(s)] + 'e' in WORDS) for s in ('s', 'es', 'ed', 'ing', 'd', 'ly', 'er'))
pages = ET.parse('raw/en_djvu.xml').getroot().findall('.//OBJECT')
chapters, cur, flags = [], None, []
for pn, p in enumerate(pages):
    if pn < 13: continue
    L = []
    for l in p.findall('.//LINE'):
        ws = l.findall('WORD')
        if not ws: continue
        c0 = ws[0].get('coords').split(','); c1 = ws[-1].get('coords').split(',')
        L.append([int(c0[0]), int(c0[1]), int(c1[2]), ' '.join(w.text for w in ws)])
    L.sort(key=lambda x: x[1])
    # drop running head, folio and signature lines
    body = []
    for x in L:
        s = re.sub(r'\s+', ' ', x[3]).strip()
        if x[1] < 320 and re.search(r'M[YV] *CHILDH', s): continue
        if re.fullmatch(r'[\divxlI•·.,\'"*^\- ]{1,6}', s) and (x[1] < 320 or x[1] > 2500): continue
        if s == 'MY CHILDHOOD': continue
        x[3] = s; body.append(x)
    if not body: continue
    wide = [x for x in body if x[2] - x[0] > 1100]
    if len(wide) >= 4:
        cut = sorted(x[0] for x in wide)[len(wide)//5] + 40
        keep = [(x[1], x[0]) for x in wide if x[0] < cut]
        a, b = fit(keep) if len(keep) > 3 else (0, min(x[0] for x in wide))
    else:
        a, b = 0, min(x[0] for x in body)
        if b > 120 + 60: b = 100
    for x in body:
        s = x[3]
        m = re.fullmatch(r'CHAPTER +([IVXHL1l]+)\.?', s)
        if m:
            cur = []; chapters.append(cur); continue
        if cur is None: continue
        ind = x[0] - (a * x[1] + b)
        new = not cur or (ind > 35 and bool(re.search(r'[.!?:"\x27)…—*^\d]$', cur[-1]['t'])) and not (len(cur) == 1 and x[1] - cur[0].get('y', 0) < 200))
        if new: cur.append({'t': s, 'y': x[1], 'p': pn, 'ind': int(ind), 'w': x[2] - x[0]})
        else:
            t = cur[-1]['t']
            if re.search(r'\w-$', t):
                head = t.split()[-1][:-1]; tail = s.split()[0]
                h, tl = head.lower().strip('"\'('), tail.lower().strip('.,;:!?"\')')
                j, hy = h + tl, h + '-' + tl
                if CNT[hy] > CNT[j]: pass
                elif CNT[j] or isw(j) or j.endswith(('ied', 'ies', 'ily', 'ness', 'ing', 'tion', 'ment')) or not (isw(h) and isw(tl)): t = t[:-1]
                cur[-1]['t'] = t + s
                flags.append(f'{head}-{tail} -> {"kept" if t.endswith("-") else "joined"}')
            else:
                cur[-1]['t'] = t + ' ' + s
def clean(t):
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r' +([;:!?,.])(?!\.)', r'\1', t)
    t = re.sub(r'(^|[ (—-])" +', r'\1"', t)
    t = re.sub(r' +"($|[ —),.;:])', r'"\1', t)
    return t
for c in chapters:
    for q in c: q['t'] = clean(q['t'])
json.dump(chapters, open('raw/en_paras.json', 'w'), ensure_ascii=False, indent=0)
open('raw/hyphen_joins.txt', 'w').write('\n'.join(flags))
print(len(chapters), [(len(c), sum(len(q['t'].split()) for q in c)) for c in chapters])
