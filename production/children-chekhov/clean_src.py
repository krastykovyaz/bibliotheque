import re, json
t = open('raw/dv.wiki', encoding='utf-8').read()
t = t.split('}}\n', 1)[1]
t = t.split('{{примечания ВТ}}')[0]
t = re.sub(r'\{\{Примечание ВТ\|.*?\}\}', '', t)
t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t)
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
t = t.replace('во в душе', 'но в душе').replace('чугунными, мозгами', 'чугунными мозгами').replace('Проверить!— говорит', 'Проверить! — говорит')
ps = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n\n')]
ps = [p for p in ps if p]
ps = [re.sub(r'^—\s*', '— ', p) for p in ps]
json.dump(ps, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(ps), sum(len(p.split()) for p in ps))
for i, p in enumerate(ps, 1): print(i, len(p.split()), p[:50])
