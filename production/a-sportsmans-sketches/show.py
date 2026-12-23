import json, sys
s = json.load(open('source_clean.json'))
en = json.load(open('raw/en_paras.json')) if 'en' in sys.argv else None
for x in s:
    if x['part'] in sys.argv[1:]:
        print('==', x['part'], x['title_ru'])
        n = 0
        for p in x['paragraphs']:
            if p.startswith('§'):
                print('   ', p); continue
            n += 1; print(f'[{n}]', p)
        if en:
            print('-- English (Constance Garnett, own paragraphing, not numbered like the Russian):')
            for i, p in enumerate(en[x['part']], 1): print(f'<{i}>', p)
