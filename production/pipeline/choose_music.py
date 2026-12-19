#!/usr/bin/env python3
"""Chooses the music for a book from the story itself: 1) book.json "music", 2) the hand-made table music/music_by_book.json (one mood per story, read for
its subject and tone), 3) for a book not in the table, keywords in book.json (kids flag, title, summary, tags, description).
  choose_music.py            table for every book of the English Gemini queue
  from add_music.py:         mood, why = choose_music.choose(book_dict)
"book.json" may force a mood with "music": "kids" | "quiet" | "calm" | "russian" (anything else, or nothing, means: choose by the story).
Moods are the folders of pipeline/music/. The pieces inside a mood are also rotated per book (rotation(slug)), so two books of one mood do not start alike."""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOODS = json.load(open(os.path.join(HERE, "music", "moods.json")))
# (mood, weight, words): words are searched as whole-word prefixes in the lower-cased text of the book
RULES = [
    ("russian", 3, "cossack cossacks steppe steppes taras zaporozhian ataman gypsy gypsies caucasus chechen tatar tatars khan hadji murat sevastopol crimea crimean "
                   "battle regiment soldier soldiers warrior knight knights tsar tsars epic merchant volga river sea wanderer wanderers bylina folk legend duel"),
    ("quiet",   2, "christmas eve snow snowy winter frost cellar dying death died funeral grief grieving mourning orphan orphaned lonely loneliness poor poverty beggar "
                   "hunger hungry sorrow tears tragic tragedy suicide hanged sacrifice kindness compassion lullaby cold freezing storm blizzard"),
    ("calm",    2, "dream dreams philosophy philosophical diary notes memoir memories reflection thoughts contemplation nature meadow country village garden summer love "
                   "loved lovers romance affair marriage wife husband family estate provincial landowner landowners youth childhood sketches essay confession madman"),
]
KIDS_MOOD = "kids"


def words(text):
    return re.findall(r"[a-z']+", text.lower())


def choose(b):
    forced = b.get("music")
    if forced in MOODS:
        return forced, "set in book.json"
    table = json.load(open(os.path.join(HERE, "music", "music_by_book.json")))
    if b.get("slug") in table:
        return table[b["slug"]], "chosen for this story (music/music_by_book.json)"
    text = " ".join(str(b.get(k, "")) for k in ("title", "summary", "site_description", "tags", "hashtags", "publication_note", "dedication"))
    ws = words(text)
    score, hits = {}, {}
    for mood, weight, vocab in RULES:
        for v in vocab.split():
            n = sum(1 for w in ws if w == v or w.startswith(v) and len(w) - len(v) <= 3)
            if n:
                score[mood] = score.get(mood, 0) + weight * min(n, 3)
                hits.setdefault(mood, []).append(v)
    if b.get("kids"):                 # children's books: gentle Schumann unless the story is clearly a winter/sad tale or a Russian epic
        best = max(score, key=score.get) if score else None
        if best and score[best] >= 8:
            return best, f"kids book, but strong {best} words: {', '.join(hits[best][:4])}"
        return KIDS_MOOD, "children's book"
    if not score:
        return "calm", "no strong words: neutral calm"
    best = max(score, key=score.get)
    return best, f"words: {', '.join(hits[best][:5])}"


def rotation(slug, n):
    """Per-book rotation of the pieces of a mood (0..n-1), stable for a slug."""
    return int(hashlib.sha1(slug.encode()).hexdigest(), 16) % n


if __name__ == "__main__":
    root = os.path.abspath(os.path.join(HERE, ".."))
    seen = set()
    for line in open(os.path.join(HERE, "gemini_queue.txt")):
        f = line.split()
        if len(f) < 2 or f[0].startswith("#") or f[0] in seen:
            continue
        seen.add(f[0])
        p = os.path.join(root, f[0], "book.json")
        if not os.path.exists(p):
            continue
        b = json.load(open(p, encoding="utf-8"))
        m, why = choose(b)
        print(f"{f[0]:42s} {m:8s} {why}")
