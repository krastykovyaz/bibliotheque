"""The Frog Traveller (Garshin, 1887): the Russian text from ru.wikisource.org, page «Лягушка-путешественница (Гаршин)» (source named there: az.lib.ru, Moshkov's library), raw/v1.wiki.
Writes raw/clean.json: the paragraphs of the tale, whitespace normalised, nothing else changed."""
import re, json
t = open('raw/v1.wiki', encoding='utf-8').read()
t = t.split('<div class=text>', 1)[1].split('</div>')[0]
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
paras = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n\n')]
paras = [p for p in paras if p]
assert not any('{{' in p or '[[' in p or '<' in p or "''" in p for p in paras)
json.dump(paras, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    for i, p in enumerate(paras): print(i, len(p.split()), p[:70])
