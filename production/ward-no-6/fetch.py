#!/usr/bin/env python3
"""Downloads the Russian text into raw/: ru.wikisource.org (wikitext, one file per chapter) and az.lib.ru (the whole story) for the comparison."""
import json, os, sys, time, urllib.parse, urllib.request
UA = "library-bot/1.0 (public-domain book project)"
os.makedirs("raw", exist_ok=True)
def get(url):
    for i in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except Exception as e:
            print("retry", url, e); time.sleep(5)
    raise SystemExit("failed " + url)
if __name__ == "__main__":
    t = urllib.parse.quote("Палата № 6 (Чехов)")
    api = "https://ru.wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&format=json&formatversion=2&titles="
    d = json.loads(get(api + t))
    open("raw/index.wiki", "w").write(d["query"]["pages"][0].get("revisions", [{}])[0].get("slots", {}).get("main", {}).get("content", "MISSING"))
    print(open("raw/index.wiki").read()[:1500])
