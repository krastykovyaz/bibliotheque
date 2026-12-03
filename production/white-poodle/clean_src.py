"""White Poodle (Kuprin, 1904): the Russian text from ru.wikisource.org, page «Белый пудель (Куприн)/Б-ка миров. лит-ры для детей 1983 (СО)»
(modern spelling), raw/v2.wiki. Writes raw/clean.json: {"1": [paragraphs], ...}; whitespace normalised, stress marks and wiki markup removed, nothing reworded."""
import re, json
t = open('raw/v2.wiki', encoding='utf-8').read().split("<div class='text'>", 1)[1].split('== Примечания ==')[0]
t = re.sub(r'<ref>.*?</ref>', '', t, flags=re.S)
t = re.sub(r'\{\{ПримВТ\|.*?\}\}\}\}', '', t, flags=re.S) if '{{ПримВТ|' in t else t
t = t.replace('{{Акут}}', '').replace('{{fsp}}', ' ').replace("''", '').replace('&nbsp;', ' ').replace('\xa0', ' ')
t = re.sub(r'</?center>|<div[^>]*>|</div>', '', t)
parts = re.split(r'\{\{roman\|(\d)\}\}', t)
out = {}
for k, s in zip(parts[1::2], parts[2::2]):
    ps = [re.sub(r'\s+', ' ', p).strip() for p in s.split('\n\n')]
    out[k] = [p for p in ps if p]
bad = [p for v in out.values() for p in v if re.search(r'[{}<>\[\]|=]', p)]
print('suspicious:', bad)
json.dump(out, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open('raw/numbered.txt', 'w', encoding='utf-8') as f:
    for k, v in out.items():
        for i, p in enumerate(v, 1): f.write(f"[{k}.{i}] {p}\n\n")
print({k: (len(v), sum(len(p.split()) for p in v)) for k, v in out.items()})
