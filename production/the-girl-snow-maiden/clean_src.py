import re, json, html
# nukadeti.ru page (Dal's text) -> paragraphs; the two songs are kept as one paragraph each, lines joined with " / "
t = open('raw/nuka.html', encoding='utf-8', errors='ignore').read()
i = t.find('<div class="tale-text'); seg = t[i:t.find('<p class="cnr">', i)]
seg = re.sub(r'<img[^>]*>', '', seg); seg = re.sub(r'<sup[^>]*>.*?</sup>', '', seg)
paras = []
for m in re.finditer(r'<p>(.*?)</p>', seg, flags=re.S):
    p = html.unescape(re.sub(r'<br\s*/?>\s*', ' / ', m.group(1))); p = re.sub(r'<[^>]+>', '', p)
    p = re.sub(r'\s+', ' ', p.replace('\xa0', ' ')).strip().replace('–', '—')
    if p: paras.append(p)
json.dump({'paras': paras}, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, p in enumerate(paras): print(k, len(p.split()), p[:80])
