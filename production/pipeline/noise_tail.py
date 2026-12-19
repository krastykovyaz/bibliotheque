"""gemini-3.8-flash-tts ends many chunks with 0.1-0.2 s of broadband white noise ("a TV with no signal") right before the pause.
cut_noise_tail() finds that burst in the last 0.6 s of a chunk (flat spectrum, energy in the low AND the high band, no voice harmonics;
a real sibilant has almost nothing below 1.5 kHz) and cuts it off. Used by make_audio_gemini.py for new chunks and by
fix_noise_tails.py for chunks that already exist."""
import numpy as np

STEP = 0.01


def _noisy(fr, sr):
    sp = np.abs(np.fft.rfft(fr * np.hanning(len(fr)))) ** 2
    f = np.fft.rfftfreq(len(fr), 1 / sr)
    tot = sp.sum() + 1e-12
    band = sp[(f > 80) & (f < 10000)] + 1e-12
    flat = np.exp(np.log(band).mean()) / band.mean()
    lo = sp[(f > 80) & (f < 1500)].sum() / tot
    rms = np.sqrt((fr ** 2).mean())
    return flat > 0.3 and lo > 0.1 and rms > 0.02


def cut_noise_tail(x, sr):
    """Returns (samples, seconds cut)."""
    H = int(STEP * sr)
    n = min(len(x) // H, 60)
    if n < 8:
        return x, 0.0
    base = len(x) - n * H
    fl = [_noisy(x[base + i * H: base + (i + 1) * H], sr) for i in range(n)]
    first = None                      # earliest noisy frame of the run that reaches (almost) the end, gaps of up to 2 frames allowed
    gap, i = 0, n - 1
    while i >= 0:
        if fl[i]:
            first, gap = i, 0
        else:
            gap += 1
            if gap > 2 and first is not None:
                break
            if gap > 3 and first is None:      # the last 3 frames may be the fade, but then the burst must start
                break
        i -= 1
    if first is None or sum(fl[first:]) < 5:
        return x, 0.0
    cut = base + first * H
    cut = max(cut - int(0.04 * sr), 1)
    y = x[:cut].copy()
    k = min(int(0.03 * sr), len(y))
    y[-k:] *= np.linspace(1, 0, k, dtype=y.dtype)
    return y, (len(x) - cut) / sr
