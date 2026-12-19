#!/usr/bin/env python3
"""Adds music to a finished audiobook (the voice is never made again). Run in the book folder, needs only ffmpeg and the standard library.
  add_music.py --src X_voice.mp3 --timing X_voice_timing.json --out X.mp3 --out-timing X_timing.json
Music by mood (book.json "music": kids | quiet | calm | russian, default kids; pipeline/music/<mood>/1..N, public domain or CC0). Pieces: the first is the
intro, the last is the ending, the ones between go to the gaps between the parts (the list repeats if there are more gaps).
- INTRO seconds of music alone, then it ducks under the voice; GAP seconds between the parts where the music swells; OUTRO seconds at the end;
- the timing json gets the new times, "music": true and "cards" (video_assets/intro_info.png and outro_card.png, if they exist: make_intro_outro.py).
make_package.py then makes the subtitles and the description from the new timing."""
import argparse, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
INTRO, GAP, OUTRO = 28.0, 12.0, 20.0
BED_BELOW_FULL, FULL_BELOW_VOICE, SR = 14.0, 9.0, 44100
import glob


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def lufs(path):
    err = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


ap = argparse.ArgumentParser()
for a in ("--src", "--timing", "--out", "--out-timing"):
    ap.add_argument(a, required=True)
a = ap.parse_args()
t = json.load(open(a.timing))
parts = t["parts"]
nar = lufs(a.src)
book_json = json.load(open("book.json"))
# A long book cut into several videos (book.json "episodes" by whole parts): every video gets its own intro and ending, so the cut falls
# inside the music between two videos. Episodes that start inside a part are not supported: then the whole book is one sequence.
eps = book_json.get("episodes") or []
ep_starts = {0}
if len(eps) > 1 and all("from_part" in e and "from_paragraph" not in e and "to_paragraph" not in e for e in eps):
    names_of_parts = [p["part"] for p in parts]
    ep_starts = {0} | {names_of_parts.index(e["from_part"]) for e in eps if e["from_part"] in names_of_parts}
new, cur = [], INTRO
for i, p in enumerate(parts):
    if i and i in ep_starts:
        cur += OUTRO + INTRO - GAP    # the ending of the previous video, then the intro of the next one (no silent gap between them)
    new.append({"part": p["part"], "start": cur, "end": cur + p["end"] - p["start"], "delta": cur - p["start"]})
    cur += p["end"] - p["start"] + GAP
total = new[-1]["end"] + OUTRO
cuts = [0.0] + [round(new[i]["start"] - INTRO, 3) for i in sorted(ep_starts) if i] + [round(total, 3)]
MOODS = json.load(open(os.path.join(HERE, "music", "moods.json")))
import sys
sys.path.insert(0, HERE)
import choose_music
mood, why = choose_music.choose(book_json)
files = sorted(glob.glob(os.path.join(HERE, "music", mood, "*.*")), key=lambda p: int(os.path.basename(p).split(".")[0]))
assert len(files) >= 3, f"music folder {mood} needs at least 3 pieces"
rot = choose_music.rotation(book_json.get("slug", ""), len(files))     # each book of a mood starts with another piece
files = files[rot:] + files[:rot]
gaps = files[1:-1]
print(f"music mood: {mood} ({why}); pieces: {[os.path.basename(f) for f in files]}")
plan, gi = [], 0
def add(kind, S, end_local, first=False):
    global gi
    if kind == "outro":
        f = files[-1]
    elif first:
        f = files[0]
    else:
        f = gaps[gi % len(gaps)]; gi += 1
    L = duration(f)
    spec = {"intro": (INTRO - 4.0, 3.0, 6.0), "gap": (GAP + 0.5, 1.5, 3.0), "outro": (None, 2.0, 0.0)}[kind]
    plan.append(dict(file=f, S=S, L=L, g=(nar - FULL_BELOW_VOICE) - lufs(f), full_until=spec[0], fade_in=spec[1], end_local=end_local, duck_len=spec[2]))
for i in range(len(parts)):
    if i in ep_starts:
        if i:
            add("outro", new[i - 1]["end"], OUTRO)
        add("intro", new[i]["start"] - INTRO, new[i]["end"] - (new[i]["start"] - INTRO), first=(i == 0))
    else:
        add("gap", new[i - 1]["end"], new[i]["end"] - new[i - 1]["end"])
add("outro", new[-1]["end"], OUTRO)
fc, mix = [], []
for i, (p, n) in enumerate(zip(parts, new)):
    ms = int(round(n["start"] * 1000))
    fc.append(f"[0:a]atrim=start={p['start']}:end={p['end']},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo,adelay={ms}|{ms}[n{i}]")
    mix.append(f"[n{i}]")
for k, p in enumerate(plan, start=1):
    if p["full_until"] is None:
        fo_start, fo_d, cut, duck = p["end_local"] - 8.0, 8.0, p["end_local"], ""
    else:
        fo_start = min(p["end_local"], p["L"] - 4.0); fo_d = 4.0; cut = fo_start + 4.0
        x, y = p["full_until"], p["full_until"] + p["duck_len"]
        duck = f",volume='if(lt(t,{x}),1,if(lt(t,{y}),pow(10,(-{BED_BELOW_FULL}*(t-{x})/{y - x})/20),{10 ** (-BED_BELOW_FULL / 20):.5f}))':eval=frame"
    ms = int(round(p["S"] * 1000))
    fc.append(f"[{k}:a]aresample={SR},aformat=channel_layouts=stereo,volume={p['g']:.2f}dB{duck},afade=t=in:st=0:d={p['fade_in']},"
              f"afade=t=out:st={max(0, fo_start):.3f}:d={fo_d},atrim=end={cut:.3f},asetpts=PTS-STARTPTS,adelay={ms}|{ms}[m{k}]")
    mix.append(f"[m{k}]")
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,alimiter=limit=0.95,atrim=end={total:.3f}[out]")
run(["ffmpeg", "-v", "error", "-y", "-i", a.src] + sum([["-i", p["file"]] for p in plan], []) +
    ["-filter_complex", ";".join(fc), "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", a.out])
t2 = dict(t)
t2["total"] = round(total, 3)
t2["parts"] = [{"part": n["part"], "start": round(n["start"], 3), "end": round(n["end"], 3)} for n in new]
def delta_of(start, end):
    return next(n["delta"] for n, p in zip(new, parts) if start >= p["start"] - 1e-6 and end <= p["end"] + 1e-6)
t2["segments"] = [{**s, "start": round(s["start"] + delta_of(s["start"], s["end"]), 3), "end": round(s["end"] + delta_of(s["start"], s["end"]), 3)} for s in t["segments"]]
t2["paragraphs"] = [{**q, "start": round(q["start"] + delta_of(q["start"], q["end"]), 3), "end": round(q["end"] + delta_of(q["start"], q["end"]), 3)} for q in t.get("paragraphs", [])]
t2["music"] = True
t2["music_credit"] = MOODS[mood]["credit"]
t2["music_credit_ru"] = MOODS[mood]["credit_ru"]
ASSETS = "video_assets_ru" if os.environ.get("BOOK_LANG") == "ru" else "video_assets"
cards = []
if os.path.exists(f"{ASSETS}/intro_info.png"):
    for i in sorted(ep_starts):
        S = new[i]["start"] - INTRO
        cards.append({"png": f"{ASSETS}/intro_info.png", "t0": round(S + 6.0, 3), "t1": round(S + INTRO - 1.5, 3), "fade": 1.5})
if os.path.exists(f"{ASSETS}/outro_card.png"):
    for i in sorted(ep_starts) + [None]:
        if i == 0:
            continue
        last = i is None
        end = new[-1]["end"] if last else new[i - 1]["end"]
        cards.append({"png": f"{ASSETS}/outro_card.png", "t0": round(end - 1.0, 3), "t1": 1e9 if last else round(end + OUTRO, 3), "fade": 3.0})
t2["cards"] = cards
if len(cuts) > 2:
    t2["episode_cuts"] = cuts      # split_episodes.py cuts here (inside the music between two videos)
json.dump(t2, open(a.out_timing, "w"), indent=1)
print("episode cuts:", cuts if len(cuts) > 2 else "one video")
print(f"music added: {t['total']} s -> {total:.1f} s, {len(plan)} pieces, {len(cards)} cards")
