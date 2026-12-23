#!/usr/bin/env python3
"""Adds music to the finished Filipok audiobook (no voice is made again).
Music: Schumann, Scenes from Childhood Op. 15 (Musopen recordings, public domain), files in music/.
- 28 s of music alone, then it ducks under the voice;
- a 12 s pause between the parts in which the music swells, then ducks again under the next part;
- a 20 s ending with the music swelling and fading out.
Writes Filipok_MUSIC_audiobook.mp3, Filipok_MUSIC_audiobook_timing.json, Filipok_MUSIC.srt, Filipok_MUSIC_youtube_description.txt.
Only ffmpeg and the standard library are needed."""
import json, re, subprocess, sys

SRC, TIMING = "Filipok_audiobook.mp3", "Filipok_audiobook_timing.json"
OUT, OUT_T = "Filipok_MUSIC_audiobook.mp3", "Filipok_MUSIC_audiobook_timing.json"
INTRO, GAP, OUTRO = 28.0, 12.0, 20.0
BED_BELOW_FULL = 14.0      # dB: how much quieter the music is under the voice than in the pauses
FULL_BELOW_VOICE = 9.0     # LU: music in the pauses is this much quieter than the voice
PIECES = ["i", "iii", "iv", "ii", "vi", "v"]      # intro, after I, after II, after III, after IV, ending
SR = 44100

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)

def lufs(path, ss=None, to=None):
    cmd = ["ffmpeg", "-nostats", "-hide_banner"]
    if ss is not None: cmd += ["-ss", str(ss)]
    if to is not None: cmd += ["-to", str(to)]
    cmd += ["-i", path, "-af", "ebur128", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1])

def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)

def main():
    t = json.load(open(TIMING))
    parts = t["parts"]
    nar = lufs(SRC)
    # new start/end of each part
    new = []
    cur = INTRO
    for p in parts:
        d = p["end"] - p["start"]
        new.append({"part": p["part"], "start": cur, "end": cur + d, "delta": cur - p["start"]})
        cur += d + GAP
    total = new[-1]["end"] + OUTRO
    print("narration", nar, "LUFS; new total", round(total, 2), "s")
    # music pieces: (file, global start, params)
    plan = []
    for k, name in enumerate(PIECES):
        f = f"music/schumann_{name}.ogg"
        L = duration(f)
        if k == 0:
            S, full_until, fade_in, end_local = 0.0, INTRO - 4.0, 3.0, new[0]["end"]
            duck_len = 6.0
        elif k < len(PIECES) - 1:
            S = new[k - 1]["end"]
            full_until, fade_in, end_local = GAP + 0.5, 1.5, new[k]["end"] - S
            duck_len = 3.0
        else:
            S = new[-1]["end"]
            full_until, fade_in, end_local = None, 2.0, total - S
            duck_len = 0.0
        g = (nar - FULL_BELOW_VOICE) - lufs(f)
        plan.append(dict(name=name, file=f, S=S, L=L, g=g, full_until=full_until, fade_in=fade_in, end_local=end_local, duck_len=duck_len))
    fc, mix = [], []
    # narration parts
    for i, (p, n) in enumerate(zip(parts, new)):
        ms = int(round(n["start"] * 1000))
        fc.append(f"[0:a]atrim=start={p['start']}:end={p['end']},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo,adelay={ms}|{ms}[n{i}]")
        mix.append(f"[n{i}]")
    # music pieces
    for k, p in enumerate(plan, start=1):
        cut_local = p["end_local"] + 4.0
        if p["full_until"] is None:       # ending: swell, hold, fade out over the last 8 s
            fo_start = p["end_local"] - 8.0
            duck = ""
            fo_d = 8.0
            cut_local = p["end_local"]
        else:
            fo_start = min(p["end_local"], p["L"] - 4.0)
            fo_d = 4.0
            cut_local = fo_start + 4.0
            a, b = p["full_until"], p["full_until"] + p["duck_len"]
            dn = 10 ** (-BED_BELOW_FULL / 20)
            duck = f",volume='if(lt(t,{a}),1,if(lt(t,{b}),pow(10,(-{BED_BELOW_FULL}*(t-{a})/{b - a})/20),{dn:.5f}))':eval=frame"
        ms = int(round(p["S"] * 1000))
        fc.append(f"[{k}:a]aresample={SR},aformat=channel_layouts=stereo,volume={p['g']:.2f}dB{duck},"
                  f"afade=t=in:st=0:d={p['fade_in']},afade=t=out:st={fo_start:.3f}:d={fo_d},atrim=end={cut_local:.3f},asetpts=PTS-STARTPTS,adelay={ms}|{ms}[m{k}]")
        mix.append(f"[m{k}]")
    fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,alimiter=limit=0.95,atrim=end={total:.3f}[out]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", SRC] + sum([["-i", p["file"]] for p in plan], []) + \
          ["-filter_complex", ";".join(fc), "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", OUT]
    run(cmd)
    print("wrote", OUT, round(duration(OUT), 2), "s")
    # timing json
    def shift(x):
        for n in new:
            if n["part"] == x.get("part") or (x["start"] >= parts[new.index(n)]["start"] - 1e-6 and x["end"] <= parts[new.index(n)]["end"] + 1e-6):
                return n["delta"]
        raise SystemExit("no part for " + str(x))
    t2 = dict(t)
    t2["total"] = round(total, 3)
    t2["parts"] = [{"part": n["part"], "start": round(n["start"], 3), "end": round(n["end"], 3)} for n in new]
    segs = []
    for s in t["segments"]:
        d = next(n["delta"] for n, p in zip(new, parts) if s["start"] >= p["start"] - 1e-6 and s["end"] <= p["end"] + 1e-6)
        segs.append({**s, "start": round(s["start"] + d, 3), "end": round(s["end"] + d, 3)})
    t2["segments"] = segs
    t2["paragraphs"] = [{**q, "start": round(q["start"] + next(n["delta"] for n in new if n["part"] == q["part"]), 3),
                         "end": round(q["end"] + next(n["delta"] for n in new if n["part"] == q["part"]), 3)} for q in t["paragraphs"]]
    t2["cards"] = [{"png": "video_assets/intro_info.png", "t0": 6.0, "t1": INTRO - 1.5, "fade": 1.5},
                   {"png": "video_assets/outro_card.png", "t0": new[-1]["end"] - 1.0, "t1": 1e9, "fade": 3.0}]
    json.dump(t2, open(OUT_T, "w"), indent=1)
    # srt
    def ts(x):
        h, r = divmod(int(round(x * 1000)), 3600000); m, r = divmod(r, 60000); s, ms = divmod(r, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    def unts(a):
        h, m, s, ms = map(int, re.split(r"[:,]", a)); return h * 3600 + m * 60 + s + ms / 1000
    out = []
    for blk in open("Filipok.srt", encoding="utf-8").read().strip().split("\n\n"):
        lines = blk.split("\n")
        a, b = lines[1].split(" --> ")
        a, b = unts(a), unts(b)
        d = next(n["delta"] for n, p in zip(new, parts) if a >= p["start"] - 0.05 and a <= p["end"] + 0.05)
        out.append("\n".join([lines[0], f"{ts(a + d)} --> {ts(b + d)}"] + lines[2:]))
    open("Filipok_MUSIC.srt", "w", encoding="utf-8").write("\n\n".join(out) + "\n")
    # description with new chapter times
    desc = open("Filipok_youtube_description.txt", encoding="utf-8").read()
    def mmss(x): return f"{int(x // 60):02d}:{int(x % 60):02d}"
    names = re.findall(r"^\d\d:\d\d (Part [IVX]+: .+)$", desc, re.M)
    chap = ["00:00 Music: Schumann, Scenes from Childhood"] + [f"{mmss(n['start'] - 1)} {nm}" for n, nm in zip(new, names)]
    chap[1] = f"{mmss(new[0]['start'])} {names[0]}"
    desc = re.sub(r"(Chapters\n)(?:\d\d:\d\d .+\n)+", lambda m: m.group(1) + "\n".join(chap) + "\n", desc)
    desc = desc.replace("about 4 minutes", "about 5 minutes")
    desc = desc.replace("Listen with the text:", "Music: Robert Schumann, Scenes from Childhood (Kinderszenen), Op. 15; public domain recordings by Musopen, via Wikimedia Commons.\n\nListen with the text:")
    open("Filipok_MUSIC_youtube_description.txt", "w", encoding="utf-8").write(desc)
    print(desc.split("Listen with")[0][-700:])

main()
