#!/usr/bin/env python3
"""Fetch raw wikitext of the novel's chapter pages from ru.wikisource.org (sequential, polite)."""
import json,urllib.parse,urllib.request,os,time
pages=json.load(open('raw/pages.json'))
os.makedirs('raw/ws',exist_ok=True)
for d,x in pages:
    if d.count('/')==0 and d!='Эпилог' and not d.endswith('От_автора'):
        if d.split('/')[-1]!='От_автора': 
            if '/' not in d.split('(Достоевский)/',1)[-1] and 'От_автора' not in d: continue
    name=d.split('(Достоевский)/',1)[-1]
    if '/' not in name and name!='От_автора': continue
    out='raw/ws/'+name.replace('/','__')+'.txt'
    if os.path.exists(out) and os.path.getsize(out)>200: continue
    u='https://ru.wikisource.org/w/index.php?title='+urllib.parse.quote(d)+'&action=raw'
    for a in range(8):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'BiblioReadingEdition/1.0 (public-domain classics project)'}),timeout=60).read()
            open(out,'wb').write(b);break
        except Exception as e:
            time.sleep(10*(a+1))
    else: print('FAIL',d)
    time.sleep(2)
print('done')
