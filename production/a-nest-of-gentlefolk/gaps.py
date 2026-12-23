import re,glob,json
src=json.load(open('source_clean.json')); keys=[x['part'] for x in src]
T={};part=None
for f in sorted(glob.glob('tr/0*.txt')):
    for l in open(f).read().split('\n'):
        if not l.strip(): continue
        if l.startswith('== '): part=l[3:].strip(); T[part]=[]; continue
        T[part].append(l)
W=lambda s: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*",s))
pos={};c=0
for i,k in enumerate(keys):
    for n,l in enumerate(T[k],1):
        pieces=re.sub(r'\|\w+\|','',l).split('¦')
        for j,p in enumerate(pieces,1):
            pos[(i,n,j)]=c; c+=W(p)
sc=json.load(open('scenes_plan.json'))
pl=[(keys.index(s['part']),s['paragraph'],s['sub'],s['art']) for s in sc]
pl.sort()
for a,b in zip(pl,pl[1:]+[(99,0,0,'END')]):
    e=pos.get(b[:3],c)
    if e-pos[a[:3]]>470: print(keys[a[0]],a[1],a[2],a[3],e-pos[a[:3]])
print(c,len(pl))
