#!/usr/bin/env python3
"""raw/ws/NN.wiki (ru.wikisource, action=raw) -> raw/ru_ws.json {NN: [paragraphs]}; footnotes (<ref>) are dropped and listed in raw/ws_notes.json"""
import re, json, glob, html
out, notes = {}, {}
for f in sorted(glob.glob('raw/ws/[0-9][0-9].wiki')):
    n = f[-7:-5]
    t = open(f, encoding='utf-8').read()
    if t.startswith('#перенаправление') or len(t) < 300: print('redirect/short', n, t[:80]); continue
    # drop the balanced {{Отексте ...}} header
    depth, k = 0, 0
    while True:
        a, b = t.find('{{', k), t.find('}}', k)
        if a != -1 and a < b: depth += 1; k = a + 2
        else: depth -= 1; k = b + 2
        if depth == 0: break
    t = t[k:]
    t = re.sub(r'\{\{tocline\|.*?\}\}\n', '', t)
    t = t.replace('__NOTOC__', '')
    t = t[:t.index('== См. также ==')] if '== См. также ==' in t else t
    t = re.sub(r'^==\s*([IVXL]+)\s*==\s*$', lambda m: '\n\n§ ' + m.group(1) + '\n\n', t, flags=re.M)
    t = re.sub(r'\{\{indent\|\d+\|([^{}]*)\}\}', r'\1', t)
    t = re.sub(r'\{\{heading\|\d+\|([^{}]*)\}\}', r'\n\n\1\n\n', t)
    t = re.sub(r'\{\{Эпиграф2\|<poem>\n(.*?)\n</poem>\|(.*?)\}\}', lambda m: '\n\n' + ' / '.join(x.strip() for x in m.group(1).split('\n') if x.strip()) + '\n\n' + m.group(2) + '\n\n', t, flags=re.S)
    t = re.sub(r'\{\{poemx1\|\|\n(.*?)\n\|\}\}', lambda m: '\n\n' + ' / '.join(x.strip() for x in m.group(1).split('\n') if x.strip()) + '\n\n', t, flags=re.S)
    t = t[:t.index('== Примечания ==')] if '== Примечания ==' in t else t
    t = re.sub(r'\[\[(?:Файл|File|Изображение):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]', '', t)
    t = re.sub(r'\[\[Категория:[^\]]*\]\]', '', t); t = re.sub(r'\[\[[a-z]{2}:[^\]]*\]\]', '', t)
    nn = re.findall(r'<ref[^>/]*>(.*?)</ref>', t, flags=re.S)
    notes[n] = nn
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S); t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'<references\s*/>|\{\{примечания\}\}', '', t)
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'</?div[^>]*>', '', t)
    for _ in range(4):
        t = re.sub(r'\{\{(?:langi|lang|lang-[a-z]+)\|(?:[a-z]+\|)?([^{}]*)\}\}', r'\1', t)
        t = re.sub(r'\{\{(?:nobr|nowrap|right|razr|разр)\|([^{}]*)\}\}', r'\1', t)
    t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'<br\s*/?>', '\n', t)
    t = re.sub(r'</?(i|b|u|span|small|center|poem|big)[^>]*>', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = t.replace("'''", '').replace("''", '').replace('&nbsp;', ' ').replace('\xa0', ' ')
    t = html.unescape(t)
    left = re.findall(r'\{\{[^}]*\}\}', t)
    if left: print(n, 'LEFT', left[:6])
    bl = [re.sub(r'\s*\n\s*', ' ', b).strip() for b in re.split(r'\n\s*\n', t)]
    out[n] = [b for b in bl if b]
    print(n, len(out[n]), sum(len(b.split()) for b in out[n]))
json.dump(out, open('raw/ru_ws.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(notes, open('raw/ws_notes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
