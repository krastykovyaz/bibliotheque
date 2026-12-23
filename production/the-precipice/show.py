import json,sys
s=json.load(open('source_clean.json'))
for x in s:
    if x['part'] in sys.argv[1:]:
        print('==',x['part'])
        for n,p in enumerate(x['paragraphs'],1): print(f'[{n}]',p)
