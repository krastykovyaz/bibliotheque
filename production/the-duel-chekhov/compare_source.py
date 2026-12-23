import json,re,difflib
d=json.load(open('source_clean.json'))
t=open('raw/lib_ru_duel.txt').read()
t=re.sub(r'<[^>]+>',' ',t).replace('&quot;','"').replace('&gt;','>').replace('&lt;','<')
def norm(s):
    s=s.lower().replace('ё','е').replace('…','...')
    s=re.sub(r'[—–−\-]',' ',s); s=re.sub(r'[«»“”„"]',' ',s)
    return re.findall(r'\w+',s)
a=[w for x in d for p in x['paragraphs'] for w in norm(p)]
b=norm(t.split('OCR Бычков М.Н.')[1].split('Популярность')[0])
va=set(a)
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
ops=[o for o in sm.get_opcodes() if o[0]!='equal']
print(len(ops))
for tag,i1,i2,j1,j2 in ops:
    wb=b[j1:j2]
    # lib.ru side OCR garbage if some word not in ws vocabulary
    if wb and all(w in va for w in wb) or tag=='delete' or tag=='insert' and False:
        print(tag,' '.join(a[max(0,i1-3):i2+3]),'||',' '.join(b[max(0,j1-3):j2+3]))
print('=====WS-side unknown')
vb=set(b)
for tag,i1,i2,j1,j2 in ops:
    wa=a[i1:i2]
    if wa and any(w not in vb for w in wa) and all(w in va for w in b[j1:j2]):
        print(tag,' '.join(a[max(0,i1-3):i2+3]),'||',' '.join(b[max(0,j1-3):j2+3]))
