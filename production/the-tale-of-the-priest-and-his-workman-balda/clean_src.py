"""The Tale of the Priest and of His Workman Balda (Pushkin, 1830/1831): Russian text from ru.wikisource.org, page «Сказка о попе и о работнике его Балде (Пушкин)»
(after Pushkin's Complete Works in 10 vols., Nauka 1977-79, vol. 4: the original text with the priest, not the later "merchant Ostolop" edit), raw/t.wiki.
Writes raw/clean.json (lines, stanza blocks) and raw/numbered.txt: only the markup is removed, the words are not touched."""
import re, json
t = open('raw/t.wiki', encoding='utf-8').read()
t = t.split('{{poemx|', 1)[1].split('\n|1831}}')[0]
t = t.split('|\n', 1)[1] if t.split('\n')[0].count('|') else t
t = t.replace('::::', '').replace("''", '').replace('&nbsp;', ' ').replace('\xa0', ' ')
lines = [l.strip() for l in t.split('\n')]
blocks, cur = [], []
for l in lines:
    if l: cur.append(l)
    elif cur: blocks.append(cur); cur = []
if cur: blocks.append(cur)
flat = [l for b in blocks for l in b]
bad = [l for l in flat if re.search(r'[{}<>\[\]|]', l)]
print('suspicious lines:', bad)
json.dump({'blocks': blocks, 'lines': flat}, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(blocks), len(flat))
with open('raw/numbered.txt', 'w', encoding='utf-8') as f:
    for n, l in enumerate(flat): f.write(f'{n} {l}\n')
