import re, json
t = open('raw/sp.wiki', encoding='utf-8').read()
t = t.split('{{indent|2}}', 1)[1].split('|1831}}')[0]
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ').replace("''", '')
lines = [re.sub(r'\s+', ' ', l).strip() for l in t.split('\n') if l.strip()]
json.dump(lines, open('raw/lines.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for i, l in enumerate(lines): print(i, l)
