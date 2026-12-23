import json,re
ru=json.load(open("ru_paras.json"))
C2L=dict(zip("АВСЕНКМОРТаceoрхуі","ABCEHKMOPTaceopxyi"))
C2L.update({"а":"a","с":"c","е":"e","о":"o","р":"p","х":"x","у":"y","і":"i"})
L2C={v:k for k,v in C2L.items() if k in "АВСЕНКМОРТасеорху"}
L2C.update({"a":"а","c":"с","e":"е","o":"о","p":"р","x":"х","y":"у"})
log=[]
def fixword(w,k,i):
    lat=len(re.findall("[A-Za-z]",w)); cyr=len(re.findall("[А-Яа-яЁё]",w))
    if not(lat and cyr): return w
    if w.startswith("Irềnе") or "Irềnе" in w: n=w.replace("Irềnе","Irène")
    elif cyr>lat or (cyr==lat and False):
        n="".join(L2C.get(c,c) if re.match("[A-Za-z]",c) else c for c in w)
    else:
        n="".join(C2L.get(c,c) if re.match("[А-Яа-яЁё]",c) else c for c in w)
    if n!=w: log.append((k,i,w,n))
    return n
out={}
for k,v in ru.items():
    out[k]=[re.sub(r"\S+",lambda m:fixword(m.group(0),k,i),p) for i,p in enumerate(v)]
# the non-breaking handling: also "Irềnе" has non-ascii; handled
for k,i,a,b in log: print(k,i,a,"->",b)
json.dump(out,open("ru_clean.json","w"),ensure_ascii=False,indent=1)
json.dump(log,open("ru_fixes.json","w"),ensure_ascii=False)
