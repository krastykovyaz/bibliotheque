#!/usr/bin/env python3
"""Gutenberg 8597 + 8744 (Garnett) -> raw/en_garnett.json: list of {num, title, paras}; sections '§ I', breaks '§ * * *'; verse lines joined with ' / '."""
import re, json
ROM = lambda n: ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII','XXIII','XXIV','XXV'][n-1]
stories = []
def body_of(path):
    L = open(path, encoding='utf-8').read().replace('\r', '').split('\n')
    s = next(i for i, l in enumerate(L) if l.startswith('*** START OF'))
    e = next(i for i, l in enumerate(L) if l.startswith('*** END OF'))
    return L[s+1:e]
v1 = body_of('raw/pg8597.txt'); v2 = body_of('raw/pg8744.txt')
TITLES = {}
def split(L, first, last, skip_to_pat):
    # find headers: sequential
    i = next(k for k, l in enumerate(L) if re.match(r'^\s*HOR AND KALINITCH\s*$|^TATYANA BORISSOVNA AND HER NEPHEW\s*$', l) and k > 60)
    return L, i
def run(L, nums, tstart):
    # story starts: line == roman numeral (expected next) followed (after blanks) by an uppercase title line
    pos = tstart; res = []
    idx = []
    cur = 0
    k = 0
    for n in nums:
        r = ROM(n)
        if n == 25:
            j = next(i for i in range(k, len(L)) if L[i].strip() == 'EPILOGUE')
            t = L[j+2].strip(); idx.append((n, j, j+2, t)); k = j+3; continue
        j = next((i for i in range(k, len(L)) if L[i].strip() == r and any(x.strip().isupper() for x in L[i+1:i+4] if x.strip())), None)
        if j is None: raise SystemExit('no header '+r)
        # title = next nonblank line(s) uppercase
        m = j + 1
        while not L[m].strip(): m += 1
        t = L[m].strip()
        idx.append((n, j, m, t)); k = m + 1
    for a, b in zip(idx, idx[1:] + [(None, len(L), len(L), None)]):
        res.append((a[0], a[3], L[a[2]+1:b[1]]))
    return res
# volume 1: skip contents block (first occurrence of 'I' after the contents lines)
start1 = next(i for i, l in enumerate(v1) if l.strip() == 'I' and i > 20)
for n, t, ls in run(v1[start1:], range(1, 15), 0): stories.append((n, t, ls))
start2 = next(i for i, l in enumerate(v2) if l.strip() == 'XV' and i > 20)
for n, t, ls in run(v2[start2:], range(15, 26), 0): stories.append((n, t, ls))

def conv(s):
    s = s.replace('_', '')
    s = s.replace('----', '—').replace('--', '—')
    s = re.sub(r'(\w)\'(\w)', r'\1’\2', s)
    s = re.sub(r'"', '"', s)
    out = []
    for i, ch in enumerate(s):
        if ch == "'":
            prev = s[i-1] if i else ' '
            out.append('‘' if (prev in ' —([“"‘' or i == 0) else '’')
        elif ch == '"':
            prev = s[i-1] if i else ' '
            out.append('“' if (prev in ' —([‘\'' or i == 0) else '”')
        else: out.append(ch)
    return ''.join(out)

res = []
for n, t, ls in stories:
    # paragraphs
    paras = []; cur = []; verse = False
    def flush():
        global cur
        if cur:
            if all(x.startswith('  ') for x in cur) and len(cur) > 1:
                paras.append(' / '.join(x.strip() for x in cur))
            else:
                paras.append(' '.join(x.strip() for x in cur))
        cur = []
    for l in ls:
        if not l.strip(): flush(); continue
        if re.match(r'^\s*\*(\s+\*)+\s*$', l): flush(); paras.append('§ * * *'); continue
        if re.match(r'^\s*[IVXL]{1,6}\s*$', l) and n == 22: flush(); paras.append('§ ' + l.strip()); continue
        if cur and (l.startswith('  ') != cur[-1].startswith('  ')): flush()
        cur.append(l)
    flush()
    paras = [conv(p) if not p.startswith('§') else p for p in paras]
    res.append({'num': ROM(n), 'title': t.title(), 'paras': paras})
json.dump(res, open('raw/en_garnett.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for r in res:
    print(r['num'], r['title'], len(r['paras']), sum(len(p.split()) for p in r['paras']), [p for p in r['paras'] if p.startswith('§')][:3])
