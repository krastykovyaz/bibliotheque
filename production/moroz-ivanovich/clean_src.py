import re, json
# Wikisource wikitext -> epigraph + paragraphs (rooster rhymes joined with " / ")
t = open('raw/m.wiki', encoding='utf-8').read()
t = t.split('<div class="indent">', 1)[1].split('</div>')[0]
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
t = re.sub(r'\{\{poemx1\|\|\s*(.*?)\s*\|\}\}', lambda m: '<<' + ' / '.join(l.strip() for l in m.group(1).splitlines() if l.strip()) + '>>', t, flags=re.S)
t = t.replace('<<', '').replace('>>', '')
paras = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n\n')]
paras = [p for p in paras if p]
epi = "Нам даром, без труда ничего не достаётся, — Недаром исстари пословица ведётся."
json.dump({'epigraph': epi, 'paras': paras}, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for i, p in enumerate(paras): print(i, len(p.split()), p[:70])
