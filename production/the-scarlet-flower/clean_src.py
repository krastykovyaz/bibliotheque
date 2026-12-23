import re, json
t = open('raw/v2.wiki', encoding='utf-8').read().split('__NOTOC__', 1)[1].split('== Примечания ==')[0]
t = re.sub(r'<ref>.*?</ref>', '', t, flags=re.S)
t = re.sub(r'\{\{акут\}\}|\{\{\^\}\}', '', t)
t = t.replace('&nbsp;', ' ').replace('\xa0', ' ')
paras = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n\n')]
paras = [p for p in paras if p]
assert not any('{{' in p or '[[' in p or '<' in p for p in paras)
json.dump(paras, open('raw/clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    for i, p in enumerate(paras): print(i, p)
