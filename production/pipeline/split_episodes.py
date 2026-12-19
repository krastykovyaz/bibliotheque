#!/usr/bin/env python3
"""Cuts the finished video into the episodes listed in book.json ("episodes": title, blurb, letters [first, last]) at letter
boundaries (these are the starts of the video's scenes, so the cut is clean and nothing is re-encoded), and writes a
description with chapters for every episode. Run on aak-llm in the book folder (BOOK_DIR) after the video exists.
Output: <prefix><tag>_EP<n>.mp4 and <prefix><tag>_EP<n>_youtube_description.txt. The tag is "" (the first English voice),
_GEMINI (BOOK_TAG, the English Gemini voice) or _RU (BOOK_LANG=ru; episodes then need "title_ru" and "blurb_ru")."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book
B, BASE = book.load()
P = B["prefix"]; LEAD = 1.0
RU = os.environ.get("BOOK_LANG") == "ru"
TAG = "_RU" if RU else os.environ.get("BOOK_TAG", "")
NAMES = B["ru"]["names"] if RU else B["names"]
timing = json.load(open(os.path.join(BASE, f"{P}{TAG}_audiobook_timing.json")))
seg = {s["id"]: s["start"] for s in timing["segments"]}
rows = json.load(open(os.path.join(BASE, f"{P}_voice_script{'_ru' if RU else ''}.json"), encoding="utf-8"))
letters = [(r["id"], r["text"]) for r in rows if r["speaker"] == "NARRATOR"]
def lstart(n): return 0.0 if n == 1 else max(0.0, seg[letters[n - 1][0]] - LEAD)
# episodes defined by parts ("from_part"/"to_part"): cut at part starts
parts_order = list(dict.fromkeys(r["part"] for r in rows))
first_row = {}
for r in rows:
    first_row.setdefault(r["part"], r["id"])
def pstart(part, par=None):
    if par is not None:     # start of paragraph <par> of the part (episodes that begin or end inside a part)
        # the Russian script may number a verse paragraph differently: take the first row at or after it
        rid = next((r["id"] for r in rows if r["part"] == part and r["paragraph"] >= par), None)
        if rid is None:
            i = parts_order.index(part) + 1
            return pstart(parts_order[i]) if i < len(parts_order) else timing["total"]
        return 0.0 if rid == rows[0]["id"] else max(0.0, seg[rid] - LEAD)
    return 0.0 if part == parts_order[0] else max(0.0, seg[first_row[part]] - LEAD)
def stamp(t):
    t = int(t); h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"
eps, N = B["episodes"], len(B["episodes"])
for i, ep in enumerate(eps, 1):
    if "from_part" in ep:
        pa, pb = parts_order.index(ep["from_part"]), parts_order.index(ep["to_part"])
        t0 = pstart(parts_order[pa], ep.get("from_paragraph")); t1 = pstart(parts_order[pb + 1]) if pb + 1 < len(parts_order) else timing["total"]
        if "to_paragraph" in ep: t1 = pstart(ep["to_part"], ep["to_paragraph"] + 1)     # optional: end inside the last part
    else:
        a, b = ep["letters"]
        t0 = lstart(a); t1 = lstart(b + 1) if b < len(letters) else timing["total"]
    cuts = timing.get("episode_cuts")      # with music every video has its own intro and ending: cut inside the music between two videos
    if cuts and len(cuts) == N + 1:
        t0, t1 = cuts[i - 1], cuts[i]
        if timing.get("episode_ends"): t1 = timing["episode_ends"][i - 1]      # optional: end earlier than the next video's start (drops a silent tail)
    out = os.path.join(BASE, f"{P}{TAG}_EP{i}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", os.path.join(BASE, f"{P}{TAG}_YouTube.mp4"),
                    "-c", "copy", "-avoid_negative_ts", "make_zero", "-movflags", "+faststart", out], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    chapters = []
    if "from_part" in ep:
        own = ep.get("chapters_ru" if RU else "chapters")      # optional: [[part, paragraph, title], ...]
        if own:
            for ci, (cp, cpar, ctitle, *_) in enumerate(own):
                chapters.append(f"{stamp(0 if ci == 0 else max(0.0, pstart(cp, cpar) - t0))} {ctitle}")
        else:
          for q in range(pa, pb + 1):
            chapters.append(f"{stamp(0 if q == pa else max(0.0, pstart(parts_order[q]) - t0))} " + (NAMES[parts_order[q]] if RU else f"Part {parts_order[q]}: {NAMES[parts_order[q]]}"))
    else:
      for n in range(a, b + 1):
        head = letters[n - 1][1].split(".")[0]
        who = "Makar" if "Makar" in letters[n - 1][1] else "Varenka"
        chapters.append(f"{stamp(lstart(n) - t0)} Letter {n}: {head} ({who})")
    if RU:
        R = B["ru"]
        if not ep.get("title_ru") or not ep.get("blurb_ru"):
            raise SystemExit(f'episode {i} has no "title_ru" / "blurb_ru" in book.json')
        kids = bool(B.get("kids"))
        title = f"{R['title']}. Часть {i} из {N}: {ep['title_ru']} | {R['author'].split()[-1]} | {'Аудиокнига для детей' if kids else 'Аудиокнига'}"
        if len(title) > 100:
            title = f"{R['title']}. Часть {i} из {N}: {ep['title_ru']} | {R['author'].split()[-1]}"
        if len(title) > 100:
            title = f"{R['title']}. Часть {i} из {N} | {R['author'].split()[-1]}"
        ch = ("\nСодержание\n" + "\n".join(chapters) + "\n") if len(chapters) >= 3 else ""
        desc = f"""{R['title']}. {R['author']}, часть {i} из {N}: {ep['title_ru']}. Аудиокнига{' для детей' if kids else ''}, около {int(round(dur / 60))} мин. Голоса сделаны с помощью ИИ.

{ep['blurb_ru']}

Часть {i} из {N}{', продолжение в части ' + str(i + 1) if i < N else ''}
{ch}
Читать и скачать книгу (PDF): https://biblio.unilu.space/ru/book/{B['slug']}/

{R.get('hashtags', '#сказка #аудиокнига #длядетей' if kids else '#аудиокнига #русскаяклассика #общественноедостояние')}
"""
        tags = R.get("tags", [])
    else:
        ch = ("\nChapters\n" + "\n".join(chapters) + "\n") if len(chapters) >= 3 else ""
        title = f"{B['title']}, Part {i} of {N}: {ep['title']} | {B['author'].split()[-1]} | Full-Cast Audiobook (English)"
        if len(title) > 100:  # YouTube cuts a title at 100 characters
            title = title.replace("Full-Cast Audiobook", "Audiobook")
        if len(title) > 100:
            title = f"{B['title']}, Part {i} of {N} | {B['author'].split()[-1]} | Audiobook (English)"
        # a playlist in book.json belongs to the first English voice only
        where = ('All ' + str(N) + ' parts in order: https://www.youtube.com/playlist?list=' + B['series_playlist']) if B.get('series_playlist') and not TAG else \
                ('Part ' + str(i) + ' of ' + str(N) + (', continued in part ' + str(i + 1) if i < N else ''))
        desc = f"""{B['title']} by {B['author']} ({B['year']}), part {i} of {N}: {ep['title']}. A full-cast audiobook in English, about {int(round(dur / 60))} minutes.

{ep['blurb']}

{where}
{ch}
Read the text and download the book (PDF): https://biblio.unilu.space/book/{B['slug']}/

{B['hashtags']}
"""
        tags = B["tags"]
    if timing.get("music"):
        credit = timing.get("music_credit_ru" if RU else "music_credit", "")
        desc = desc.replace("\nЧитать и скачать книгу" if RU else "\nRead the text and download", (f"\nМузыка: {credit}.\n" if RU else f"\nMusic: {credit}.\n") + ("\nЧитать и скачать книгу" if RU else "\nRead the text and download"), 1)
    open(os.path.join(BASE, f"{P}{TAG}_EP{i}_youtube_description.txt"), "w", encoding="utf-8").write(
        f"TITLE\n{title}\n\nDESCRIPTION\n{desc}\nTAGS\n{', '.join(tags)}\n")
    print(f"part {i}: {stamp(t0)}-{stamp(t1)} = {dur / 60:.1f} min, {len(chapters)} chapters -> {out}")
