import urllib.parse, urllib.request, re, os, time, concurrent.futures as cf
def R(n):
    s=''
    for a,b in [(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        while n>=a: s+=b; n-=a
    return s
def raw(t):
    u='https://ru.wikisource.org/w/index.php?title='+urllib.parse.quote(t)+'&action=raw'
    for a in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'bibliotheque-reader/1.0'}),timeout=40).read().decode('utf-8')
        except Exception as e: time.sleep(3)
toc=raw('Анна Каренина (Толстой)'); open('raw/toc.wiki','w').write(toc)
counts={}
for m in re.finditer(r'\[\[/Часть ([IVX]+)/Глава ([IVXL]+)\|',toc):
    counts.setdefault(m.group(1),[]).append(m.group(2))
print({k:len(v) for k,v in counts.items()}, sum(len(v) for v in counts.values()))
jobs=[(p,c) for p,l in counts.items() for c in l]
RP={R(i):i for i in range(1,9)}
def get(j):
    p,c=j; out=f'raw/ws/{RP[p]}.{c}.wiki'
    if os.path.exists(out) and os.path.getsize(out)>200: return
    d=raw(f'Анна Каренина (Толстой)/Часть {p}/Глава {c}')
    if d: open(out,'w').write(d)
    else: print('FAIL',j)
    time.sleep(0.3)
with cf.ThreadPoolExecutor(3) as ex: list(ex.map(get,jobs))
print(len(os.listdir('raw/ws')))
