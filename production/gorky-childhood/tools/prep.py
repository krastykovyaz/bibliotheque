#!/usr/bin/env python3
"""raw/en_paras.json (from parse_en.py) + source_clean.json -> raw/en_sents.json, review/in/<ch>.txt for the aligners.
The 1915 book prints the chapters that are V and VI in the Russian the other way round: they are put back in the Russian order."""
import json, re
R = "I II III IV V VI VII VIII IX X XI XII XIII".split()
C = json.load(open('raw/en_paras.json')); C[4], C[5] = C[5], C[4]
def fix(t):
    t = re.sub(r"(?<=\w) '11\b", "'ll", t)
    t = re.sub(r"(?<=\w) '(s|d|m|ll|ve|re)\b", r"'\1", t)
    t = re.sub(r"(?<=\w) n't\b", "n't", t)
    t = re.sub(r"(?<=[A-Za-z])[1*4^](?=[?!])", "", t)
    t = re.sub(r" ?\*(?=[?!])", "", t)
    t = re.sub(r"\b[1J](?=WAS\b|The author)", "I " if False else "", t)
    t = re.sub(r"\s*(\d+ )?MY[!']? CHILDHOOD( \d+)?\s*", " ", t).strip()
    return t
ES = {}
RU = {x['part']: x['paragraphs'] for x in json.load(open('source_clean.json'))}
for k, c in zip(R, C):
    ES[k] = []
    for pi, q in enumerate(c):
        t = fix(q['t'])
        t = re.sub(r"^1WAS", "I WAS", t)
        parts = re.split(r'(?<=[.!?…])(["\')\]]*)\s+(?=["\'A-Z(\[])', t)
        out = []; cur = parts[0]
        for i in range(1, len(parts), 2): out.append(cur + parts[i]); cur = parts[i + 1]
        out.append(cur)
        ES[k] += [[pi, x.strip(), q['p']] for x in out if x.strip()]
    with open(f'review/in/{k}.txt', 'w') as f:
        f.write(f'CHAPTER {k}\n\n=== RUSSIAN PARAGRAPHS (index in [..]) ===\n')
        for i, p in enumerate(RU[k]): f.write(f'[{i}] {p}\n')
        f.write('\n=== ENGLISH SENTENCES (id in <..>; blank line = English paragraph break; {p.N} = leaf N of the scan) ===\n')
        last, pg = 0, None
        for i, (pi, x, p) in enumerate(ES[k]):
            if pi != last: f.write('\n'); last = pi
            if p != pg: f.write(f'{{p.{p}}} '); pg = p
            f.write(f'<{i}> {x}\n')
    print(k, len(RU[k]), 'ru paras', len(ES[k]), 'en sents')
json.dump(ES, open('raw/en_sents.json', 'w'), ensure_ascii=False)
