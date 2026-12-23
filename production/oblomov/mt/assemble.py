import json,glob,re
src={}; tr={}
for n in range(1,9):
    src.update(json.load(open(f'mt/in/chunk_{n}.json')))
    for f in sorted(glob.glob(f'mt/out/chunk_{n}_part_*.json')): tr.update(json.load(open(f)))
S=json.load(open('source_clean.json')); S=S['parts'] if isinstance(S,dict) and 'parts' in S else S
it=S.items() if isinstance(S,dict) else [(p['part'],p) for p in S]
T={k:[tr[f'{k}:{i}'].strip() for i in range(len(v['paragraphs'] if isinstance(v,dict) else v))] for k,v in it}
assert set(tr)==set(src)
fix=[('Andrei Ivanovich','Andrei Ivanych'),('Andrey Ivanych','Andrei Ivanych'),('Andrey Ivanovich','Andrei Ivanych'),('Andrey','Andrei'),('Sergevna','Sergeyevna'),('Shtoltz','Stolz'),('Stoltz','Stolz'),('Vyborg side','Vyborg Side'),('Tarantiev','Tarantyev'),('Alekseyev','Alexeyev'),('Matveievna','Matveyevna'),('Oblomovitis','Oblomovism')]
for k in T:
    for i,p in enumerate(T[k]):
        for a,b in fix: p=p.replace(a,b)
        T[k][i]=p
p=T['4.XI'][19]
if p.endswith('“'): T['4.XI'][19]=p[:-1].rstrip()+'”'
json.dump(T,open('translation_en.json','w'),ensure_ascii=False,indent=1)
