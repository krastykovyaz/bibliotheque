#!/usr/bin/env python3
"""review/*.json (second readers) -> translation_en.json, alignment.json, differences.json, review/ru_fixes_applied.json; applies accepted Russian scan fixes to source_clean.json
(backup of the pre-review source: raw/source_clean_before_review.json) and checks that no English word was lost or added except the typo fixes."""
import json, glob, re, os, shutil
REJECT = {('X', 2), ('XI', 69), ('XI', 88), ('XI', 229), ('XX', 75)}
src = json.load(open('source_clean.json', encoding='utf-8'))
if not os.path.exists('raw/source_clean_before_review.json'): shutil.copy('source_clean.json', 'raw/source_clean_before_review.json')
F = {'ru_fixes': [], 'en_fixes': [], 'differences': [], 'alignment_notes': []}
for f in sorted(glob.glob('review/findings_*.json')):
    d = json.load(open(f, encoding='utf-8'))
    for k in F: F[k] += d.get(k, [])
applied, rejected = [], []
for x in F['ru_fixes']:
    part = next(s for s in src if s['part'] == x['story']); idx = [i for i, p in enumerate(part['paragraphs']) if not p.startswith('§')][x['n'] - 1]
    if (x['story'], x['n']) in REJECT: rejected.append(x); continue
    p = part['paragraphs'][idx]
    if x['old'] in p: part['paragraphs'][idx] = p.replace(x['old'], x['new']); applied.append(x)
    else: rejected.append(dict(x, why_not='text not found'))
json.dump(src, open('source_clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'applied': applied, 'rejected': rejected}, open('review/ru_fixes_applied.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# translation: one English paragraph per Russian paragraph; '§' rows copied
tr, al, nwords_en = {}, {}, 0
orig = json.load(open('raw/en_paras.json', encoding='utf-8'))
for s in src:
    k = s['part']; rows = json.load(open(f'review/{k}.json', encoding='utf-8')); it = iter(rows); out = []; a = []
    n = 0
    for p in s['paragraphs']:
        if p.startswith('§'): out.append(p); continue
        r = next(it); n += 1; out.append(r['en'].strip()); a.append({'ru': n, 'empty': not r['en'].strip()})
    assert next(it, None) is None
    tr[k] = out; al[k] = a
    # word check against Garnett (typo fixes make small differences)
    ew = re.sub(r'[^\w]+', ' ', ' '.join(out)).lower().split(); ow = re.sub(r'[^\w]+', ' ', ' '.join(orig[k])).lower().split()
    from collections import Counter
    dif = (Counter(ew) - Counter(ow)) + (Counter(ow) - Counter(ew))
    print(k, len(ew), len(ow), 'word-multiset differences:', sum(dif.values()))
json.dump(tr, open('translation_en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'note': "Paragraph n of translation_en.json is paragraph n of source_clean.json in every story ('§' rows are section marks copied unchanged). Garnett's own paragraphing differs from the Russian: her sentences were assigned to the Russian paragraphs by a sentence aligner and checked by second readers (boundary moves only; empty string = Garnett has no English for that paragraph). 'empty' lists the Russian paragraphs (numbered 1.. without section marks) with no English.", 'stories': {k: [x['ru'] for x in v if x['empty']] for k, v in al.items()}}, open('alignment.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(F, open('differences.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ru fixes applied', len(applied), 'rejected', len(rejected), '| en fixes', len(F['en_fixes']), '| differences', len(F['differences']))
tot = sum(len(re.findall(r'\w+', p)) for v in tr.values() for p in v if not p.startswith('§')); print('EN words', tot)
