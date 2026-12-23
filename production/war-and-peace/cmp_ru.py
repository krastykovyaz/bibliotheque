import json,re,difflib,unicodedata,collections
a=json.load(open('raw/ru_az.json'));w=json.load(open('raw/ru_ws.json'))
def norm(t):
    t=unicodedata.normalize('NFD',t); t=t.replace('\u0301','')
    t=unicodedata.normalize('NFC',t).replace('ò','о').replace('ё','е').replace('Ё','Е')
    t=t.lower()
    return re.findall(r"[a-zа-яàâçéèêëîïôûùüœæ0-9]+",t)
out={}
tot=0
for k in a:
    if k not in w: continue
    A=norm(" ".join(a[k]));W=norm(" ".join(w[k]))
    sm=difflib.SequenceMatcher(None,A,W,autojunk=False)
    d=[(op,' '.join(A[i1:i2]),' '.join(W[j1:j2])) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    if d: out[k]=d; tot+=len(d)
print(tot,len(out))
json.dump(out,open('raw/ru_diffs.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter(k for k,d in out.items() for _ in d); print(c.most_common(15))
