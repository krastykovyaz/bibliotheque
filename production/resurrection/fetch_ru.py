import urllib.parse, urllib.request, concurrent.futures as cf, os, re, time
rom=lambda n: __import__('functools').reduce(lambda a,b:a+b,[])
def R(n):
    v=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')];s=''
    for a,b in v:
        while n>=a: s+=b;n-=a
    return s
jobs=[(p,c) for p,n in ((1,59),(2,42),(3,28)) for c in range(1,n+1) for p in [p]]
jobs=[(1,c) for c in range(1,60)]+[(2,c) for c in range(1,43)]+[(3,c) for c in range(1,29)]
def get(j):
    p,c=j; out=f'ws/{p}.{R(c)}.wiki'
    if os.path.exists(out) and os.path.getsize(out)>200: return
    t='Воскресение_(Толстой)/Часть_%s/Глава_%s'%('I'*p if p<4 else '',R(c))
    t=t.replace('Часть_'+'I'*p,'Часть_'+R(p))
    u='https://ru.wikisource.org/w/index.php?title='+urllib.parse.quote(t)+'&action=raw'
    for a in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'bibliotheque-reader/1.0'}),timeout=40).read();open(out,'wb').write(d);return
        except Exception as e: time.sleep(2)
    print('FAIL',j)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(get,jobs))
