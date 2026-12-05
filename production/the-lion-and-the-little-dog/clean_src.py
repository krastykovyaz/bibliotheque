"""The Lion and the Little Dog (Tolstoy, 1880): the Russian text from ru.wikisource.org, page «Лев и собачка (Толстой)» (source: RVB), raw/v1.wiki.
Writes raw/clean.json: the paragraphs of the page, whitespace normalised, nothing else changed."""
import re, json
t = open('raw/v1.wiki', encoding='utf-8').read().split('}}', 1)[1]
t = t.split('[[Категория:')[0]
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
paras = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n\n')]
paras = [p for p in paras if p]
assert not any('{{' in p or '[[' in p or '<' in p or "''" in p for p in paras)
json.dump(paras, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    for i, p in enumerate(paras): print(i, len(p.split()), p)
