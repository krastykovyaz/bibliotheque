"""Voice one book script with Qwen3-TTS (runs on aak-llm, CPU): one cloned narrator voice per language.
  qwen_audio.py <voice_script.json> <out-dir> <ru|en>
Writes <out-dir>/parts/NNNN.wav (kept, so a stopped run goes on), book.wav and qwen_voice_timing.json.
The model and the voice samples are in $QWEN_HOME (default ~/tts-trial): model/, ref.wav (ru), ref_en.wav + ref_en.txt (en)."""
import json
import os
import pathlib
import re
import sys
import time

import numpy as np
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

HOME = pathlib.Path(os.environ.get("QWEN_HOME", "~/tts-trial")).expanduser()
REF_RU = ("Придя домой, Червяков рассказал жене о своем невежестве. Жена, как показалось ему, слишком легкомысленно "
          "отнеслась к происшедшему; она только испугалась, а потом, когда узнала, что Бризжалов «чужой», успокоилась.")
PAUSE = 0.45  # seconds between script rows


def chunks(text, limit=240):
    cur = ""
    for s in re.split(r"(?<=[.!?…;:])\s+", text.strip()):
        if cur and len(cur) + len(s) > limit:
            yield cur
            cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur:
        yield cur


def main():
    script, out, lang = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
    ref_wav, ref_text, language = (HOME / "ref.wav", REF_RU, "Russian") if lang == "ru" else (
        HOME / "ref_en.wav", (HOME / "ref_en.txt").read_text().strip(), "English")
    parts_dir = out / "parts"
    parts_dir.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(int(os.environ.get("QWEN_THREADS", "16")))
    model = Qwen3TTSModel.from_pretrained(str(HOME / "model"), device_map="cpu", dtype=torch.float32)
    prompt = model.create_voice_clone_prompt(ref_audio=str(ref_wav), ref_text=ref_text)
    rows = json.load(open(script, encoding="utf-8"))
    audio, sr, t, start = [], 24000, 0.0, time.time()
    segments, paragraphs, parts = [], {}, {}
    for n, row in enumerate(rows, 1):
        f = parts_dir / f"{n:04d}.wav"
        if not f.exists():
            got = []
            for c in chunks(row["text"]):
                if not re.search(r"\w", c):
                    continue
                w, sr = model.generate_voice_clone(text=c, language=language, voice_clone_prompt=prompt, max_new_tokens=600)
                got += [w[0], np.zeros(int(sr * 0.2), dtype=np.float32)]
            # written under another name first: a stopped run must not leave a half file that looks finished
            tmp = f.with_suffix(".tmp.wav")
            sf.write(tmp, np.concatenate(got) if got else np.zeros(int(sr * 0.2), dtype=np.float32), sr)
            tmp.rename(f)
        w, sr = sf.read(f, dtype="float32")
        s, e = round(t, 3), round(t + len(w) / sr, 3)
        t += (len(w) + int(sr * PAUSE)) / sr
        audio += [w, np.zeros(int(sr * PAUSE), dtype=np.float32)]
        segments.append({"id": row["id"], "start": s, "end": e})
        key = (row.get("part"), row.get("paragraph"))
        paragraphs.setdefault(key, {"part": key[0], "paragraph": key[1], "start": s, "end": e})["end"] = e
        parts.setdefault(key[0], {"part": key[0], "start": s, "end": e})["end"] = e
        print(n, "/", len(rows), round(t), "s audio", round(time.time() - start), "s spent", flush=True)
    sf.write(out / "book.wav", np.concatenate(audio), sr)
    json.dump({"sample_rate": sr, "total": round(t, 3), "segments": segments, "paragraphs": list(paragraphs.values()),
               "parts": list(parts.values())}, open(out / "qwen_voice_timing.json", "w"), indent=1)
    print("BOOK DONE", flush=True)


if __name__ == "__main__":
    main()
