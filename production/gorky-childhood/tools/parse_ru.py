#!/usr/bin/env python3
"""raw/ru_*.wiki -> source_clean.json (text unchanged; wiki markup removed, footnotes set aside in raw/ru_notes.json)."""
import json, re
R = "I II III IV V VI VII VIII IX X XI XII XIII".split()
out, notes = [], {}
for r in R:
    s = open(f'raw/ru_{r}.wiki').read()
    s = s[s.index('{{h2|'):]; s = s[s.index('\n'):]
    s = re.split(r'\{\{примечания|\[\[Категория', s)[0]
    notes[r] = re.findall(r'<ref>(.*?)</ref>', s, re.S)
    s = re.sub(r'\{\{poemx1\|\|(.*?)\|?\}\}', lambda m: '\n\n' + '\n\n'.join(x for x in m.group(1).split('\n') if x.strip()) + '\n\n', s, flags=re.S)
    s = re.sub(r'\{\{Якорь\|[^}]*\}\}|&nbsp;', ' ', s)
    ps = []
    for x in s.split('\n'):
        x = x.strip()
        if not x: continue
        refs = re.findall(r'<ref>(.*?)</ref>', x, re.S)
        ps.append(re.sub(r'<ref>.*?</ref>', '*', x))
        ps += ['* ' + n.strip() for n in refs]
    out.append({'part': r, 'paragraphs': ps})
json.dump(out, open('source_clean.json', 'w'), ensure_ascii=False, indent=1)
json.dump(notes, open('raw/ru_notes.json', 'w'), ensure_ascii=False, indent=1)
print([(x['part'], len(x['paragraphs']), sum(len(p.split()) for p in x['paragraphs'])) for x in out])
