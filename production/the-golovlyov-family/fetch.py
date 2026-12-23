#!/usr/bin/env python3
"""Fetches the 37 section pages of «Господа Головлёвы» from ru.wikisource.org into raw/ (page revision ids into raw/revisions.json)."""
import json, os, time, urllib.parse, urllib.request, urllib.error
BASE = os.path.dirname(os.path.abspath(__file__))
T = "Господа Головлёвы (Салтыков-Щедрин)"
CHAPTERS = [("Семейный суд", 7), ("По-родственному", 7), ("Семейные итоги", 6), ("Племяннушка", 6),
            ("Недозволенные семейные радости", 4), ("Выморочный", 4), ("Расчёт", 5)]


def api(**p):
    p.update(format="json", formatversion="2")
    req = urllib.request.Request("https://ru.wikisource.org/w/api.php?" + urllib.parse.urlencode(p), headers={"User-Agent": "reading-edition-builder/1.0"})
    for i in range(8):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(15 * (i + 1))
    raise SystemExit("rate limited")


if __name__ == "__main__":
    titles = {f"{c:d}-{i}.wiki": f"{T}/{name}/{i}" for c, (name, n) in enumerate(CHAPTERS, 1) for i in range(1, n + 1)}
    revs, names = {}, list(titles.values())
    pages = {}
    for k in range(0, len(names), 10):
        for p in api(action="query", prop="revisions", rvprop="content|ids", rvslots="main", titles="|".join(names[k:k + 10]))["query"]["pages"]:
            pages[p["title"]] = p["revisions"][0]
        time.sleep(3)
    for path, t in titles.items():
        r = pages[t]
        open(os.path.join(BASE, "raw", path), "w", encoding="utf-8").write(r["slots"]["main"]["content"])
        revs[path] = {"title": t, "revid": r["revid"]}
    json.dump(revs, open(os.path.join(BASE, "raw", "revisions.json"), "w"), ensure_ascii=False, indent=1)
    print(len(revs), "pages")
