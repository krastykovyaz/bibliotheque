import re, json
# Wikisource wikitext (Sochineniya 1954 version, first column) -> 14 stanzas, one string each
t = open('raw/borodino.wiki', encoding='utf-8').read()
a = t.index('{{poemx1|БОРОДИНО|'); a = t.index('<small>', a) + 7
b = t.index('</small>', a)
body = t[a:b]
body = re.sub(r'\{\{№\|\d+\}\}', '', body)
body = re.sub(r'\{\{indent\|\d+\|([^{}]*)\}\}', r'\1', body)
body = body.replace('\xa0', ' ')
stanzas = []
for blk in body.strip().split('\n\n'):
    lines = [re.sub(r'\s+', ' ', l).strip() for l in blk.splitlines() if l.strip()]
    stanzas.append(lines)
assert len(stanzas) == 14 and all(len(s) == 7 for s in stanzas), [len(s) for s in stanzas]
json.dump(stanzas, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for s in stanzas: print(' / '.join(s))
