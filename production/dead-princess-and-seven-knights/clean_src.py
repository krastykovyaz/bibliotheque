import re, json
t = open('raw/t.wiki', encoding='utf-8').read()
t = t.split('{{F1|', 1)[1].split('\n|1831<ref>')[0]
t = re.sub(r'\{\{Rfloat\|[^}]*\}\}', '', t)
t = re.sub(r'\{\{indent\|2\}\}', '', t)
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
t = t.split('\n', 1)[1]   # drop the title line of F1
lines = [l.strip() for l in t.split('\n')]
out = []
for l in lines:
    out.append(l)
blocks, cur = [], []
for l in out:
    if l: cur.append(l)
    elif cur: blocks.append(cur); cur = []
if cur: blocks.append(cur)
flat = [l for b in blocks for l in b]
json.dump({'blocks': blocks, 'lines': flat}, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(blocks), len(flat))
n = 0
for bi, b in enumerate(blocks):
    print('--- block', bi)
    for l in b:
        print(n, l); n += 1
