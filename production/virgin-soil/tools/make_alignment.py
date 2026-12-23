import json,bisect
T=json.load(open("translation_en.json")); en=json.load(open("raw/en_paras.json")); ru=json.load(open("raw/ru_clean.json"))
n=lambda s:len(s.replace(" ",""))
res={}
for c in T:
    cum=[0]
    for p in en[c]: cum.append(cum[-1]+n(p))
    pos=0; sets=[]
    for p in T[c]:
        L=n(p)
        if L==0: sets.append([]); continue
        a=pos;b=pos+L-1; pos+=L
        i0=bisect.bisect_right(cum,a)-1; i1=bisect.bisect_right(cum,min(b,cum[-1]-1))-1
        sets.append(list(range(i0,i1+1)))
    groups=[];cur=None
    for i,s in enumerate(sets):
        if not s: groups.append({"ru":[i],"en":[]}); cur=None; continue
        if cur and s[0]<=cur["en"][-1]: cur["ru"].append(i); cur["en"]=sorted(set(cur["en"])|set(s)); cur["en"]=list(range(cur["en"][0],cur["en"][-1]+1))
        else: cur={"ru":[i],"en":s}; groups.append(cur)
    res[c]=groups
json.dump(res,open("alignment.json","w"))
from collections import Counter
print(Counter((len(g["ru"]),len(g["en"])) for v in res.values() for g in v).most_common(8))
