import urllib.request, urllib.parse, time
base="Обыкновенная история (Гончаров)"
subs=[("p1c%d"%i,"/Часть 1/Глава %d"%i) for i in range(1,7)]+[("p2c%d"%i,"/Часть 2/Глава %d"%i) for i in range(1,7)]+[("epi","/Эпилог")]
for k,s in subs:
    url="https://ru.wikisource.org/w/index.php?title="+urllib.parse.quote((base+s).replace(" ","_"))+"&action=raw"
    for i in range(6):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"bibliotheque-book-pipeline/1.0"})
            d=urllib.request.urlopen(req,timeout=60).read().decode("utf-8")
            open("raw/%s.wiki"%k,"w",encoding="utf-8").write(d); print(k,len(d)); break
        except urllib.error.HTTPError as e:
            print(k,e.code); time.sleep(5*2**i)
    time.sleep(2)
