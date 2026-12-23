#!/usr/bin/env python3
"""Fetches the pages of «История одного города» from ru.wikisource.org into raw/01..15.wiki (and the page revision ids into raw/revisions.json)."""
import json, os, time, urllib.parse, urllib.request
BASE = os.path.dirname(os.path.abspath(__file__))
T = "История одного города (Салтыков-Щедрин)"


def api(**p):
    p.update(format="json", formatversion="2")
    req = urllib.request.Request("https://ru.wikisource.org/w/api.php?" + urllib.parse.urlencode(p), headers={"User-Agent": "reading-edition-builder/1.0"})
    for i in range(6):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(10 * (i + 1))


def get(title, path, revs):
    p = api(action="query", prop="revisions", rvprop="content|ids", rvslots="main", titles=title)["query"]["pages"][0]
    r = p["revisions"][0]
    open(os.path.join(BASE, "raw", path), "w", encoding="utf-8").write(r["slots"]["main"]["content"])
    revs[path] = {"title": title, "revid": r["revid"]}
    time.sleep(2)


if __name__ == "__main__":
    revs = {}
    for i in range(1, 16):
        get(f"{T}/{i}", f"{i:02d}.wiki", revs)
    json.dump(revs, open(os.path.join(BASE, "raw", "revisions.json"), "w"), ensure_ascii=False, indent=1)
    print(len(revs), "pages")
    # the text the edition is made from: one page, transcribed from az.lib.ru (Collected Works in 20 volumes, vol. 8, 1969)
    get(f"{T}/Версия 2", "v2.wiki", revs)
    json.dump(revs, open(os.path.join(BASE, "raw", "revisions.json"), "w"), ensure_ascii=False, indent=1)
