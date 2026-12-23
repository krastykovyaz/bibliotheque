import urllib.request, urllib.parse, sys
def get(t):
    url="https://ru.wikisource.org/w/index.php?title="+urllib.parse.quote(t.replace(" ","_"))+"&action=raw"
    req=urllib.request.Request(url,headers={"User-Agent":"bibliotheque-book-pipeline/1.0"})
    return urllib.request.urlopen(req,timeout=60).read().decode("utf-8")
if __name__=="__main__":
    print(get(sys.argv[1])[:2500])
