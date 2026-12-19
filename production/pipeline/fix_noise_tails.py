#!/usr/bin/env python3
"""Cuts the white-noise burst off the end of already finished chunks (segments_gemini*/chunk_*.wav). Originals go to <dir>/_orig_noise/.
  fix_noise_tails.py <segments dir> [...]      then run make_audio_gemini.py again with the same arguments plus --assemble-only"""
import glob, os, shutil, sys
import soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noise_tail import cut_noise_tail
for d in sys.argv[1:]:
    n = cut = 0
    os.makedirs(os.path.join(d, "_orig_noise"), exist_ok=True)
    for p in sorted(glob.glob(os.path.join(d, "chunk_*.wav"))):
        bak = os.path.join(d, "_orig_noise", os.path.basename(p))
        src = bak if os.path.exists(bak) else p          # run again from the originals
        x, sr = sf.read(src, dtype="float32")
        y, s = cut_noise_tail(x, sr)
        if not os.path.exists(bak):
            shutil.copy2(p, bak)
        sf.write(p + ".tmp.wav", y, sr, subtype="PCM_16"); os.replace(p + ".tmp.wav", p)
        if s: n += 1; cut += s
    print(f"{d}: {n} chunks had a noise tail, {cut:.1f} s cut")
