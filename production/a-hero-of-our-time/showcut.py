import json,re,sys
src={x['part']:x['paragraphs'] for x in json.load(open('source_clean.json'))}
rows=json.load(open('_rows_tmp.json'))
for a in sys.argv[1:]:
    k,n=a.split(':'); n=int(n)
    print('=====',k,n); print('RU:',src[k][n-1])
    for r in rows:
        if r['part']==k and r['paragraph']==n: print('  EN',r['speaker'][:4],':',r['text'][:70],'...',r['text'][-35:] if len(r['text'])>105 else '')
