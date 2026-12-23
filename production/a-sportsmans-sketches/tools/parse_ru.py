#!/usr/bin/env python3
"""az.lib.ru text_0080 (cp1251 html) -> raw/ru_az.json {title: [paragraph strings]} ; sections = '§ I', asterisks = '§ * * *'"""
import re, json, html
t = open('raw/az80.utf8.html', encoding='utf-8').read()
parts = re.split(r'<h4><div align="center" >', t)[1:]
out = {}
for p in parts:
    title = re.search(r'<b>(.*?)</b>', p, re.S).group(1).strip()
    body = p.split('</h4>', 1)[1]
    # cut the site footer
    for mark in ['<hr', '<table', 'Связаться с программистом', '<!--', '<noindex']:
        pass
    body = re.sub(r'<i>\(Из цикла "Записки охотника"\)</i>', '', body, 1)
    # section numerals / asterisks: centered blocks
    body = re.sub(r'<div align="center" >\s*<p >\s*(.*?)\s*</p>\s*</div>', lambda m: '\n<dd>§ ' + re.sub('<[^>]+>', '', m.group(1)).strip() + '\n', body, flags=re.S)
    lines = body.split('<dd>')
    paras = []
    for ln in lines:
        ln = re.sub(r'<br\s*/?>', '\n', ln)
        ln = re.sub(r'<[^>]+>', '', ln)
        ln = html.unescape(ln).replace('\xa0', ' ')
        ln = re.sub(r'\s*\n\s*', ' ', ln).strip()
        if ln: paras.append(ln)
    out[title] = paras
json.dump(out, open('raw/ru_az.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in out.items():
    print(k, len(v), sum(len(x.split()) for x in v), [x for x in v if x.startswith('§')][:3], v[-1][:60])
