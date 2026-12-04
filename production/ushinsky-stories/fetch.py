"""The Stories of Ushinsky: fetches the raw wikitext of every story page of the category «Проза Константина Дмитриевича Ушинского» on ru.wikisource.org
into raw/<page>.wiki (category.json lists the pages; rerunnable)."""
import json, os, time, urllib.parse, urllib.request
UA = {"User-Agent": "bibliotheque-book-pipeline/1.0"}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read().decode("utf-8")
if not os.path.exists("category.json"):
    out, c = [], None
    while True:
        u = "https://ru.wikisource.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "list": "categorymembers", "cmtitle": "Категория:Проза Константина Дмитриевича Ушинского", "cmlimit": 500, "format": "json", "cmtype": "page", **({"cmcontinue": c} if c else {})})
        d = json.loads(get(u)); out += [m["title"] for m in d["query"]["categorymembers"]]; c = d.get("continue", {}).get("cmcontinue")
        if not c: break
    json.dump(out, open("category.json", "w", encoding="utf-8"), ensure_ascii=False)
os.makedirs("raw", exist_ok=True)
for t in json.load(open("category.json", encoding="utf-8")):
    fn = "raw/" + t.replace(" ", "_") + ".wiki"
    if not os.path.exists(fn):
        open(fn, "w", encoding="utf-8").write(get("https://ru.wikisource.org/w/index.php?title=" + urllib.parse.quote(t.replace(" ", "_")) + "&action=raw")); time.sleep(1)
