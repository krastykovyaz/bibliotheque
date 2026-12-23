import re, json
t = open('raw/gn.wiki', encoding='utf-8').read()
t = t.split('<div class="indent">', 1)[1].split('</div>')[0]
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
parts = re.split(r'\n== (I+V?|IV) ==\n', t)
out = []
for i in range(1, len(parts), 2):
    ps = [re.sub(r'\s+', ' ', p).strip() for p in parts[i + 1].split('\n\n')]
    out.append({'part': parts[i], 'paragraphs': [p for p in ps if p], 'other_blocks': []})
json.dump(out, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for s in out:
    print(s['part'], len(s['paragraphs']), sum(len(p.split()) for p in s['paragraphs']))
    for i, p in enumerate(s['paragraphs'], 1): print('  ', i, len(p.split()), p[:60])
