"""Original warm lo-fi backing bed (chords, soft kick/snare/hat, light vinyl noise), 24 kHz mono."""
import numpy as np
SR = 24000
def _tone(f, n, sr=SR):
    t = np.arange(n) / sr
    env = np.minimum(1, t / 0.08) * np.exp(-t * 0.9)
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)) * env
def lofi_bed(n, bpm=82, seed=7):
    rng = np.random.default_rng(seed); beat = int(SR * 60 / bpm); bar = beat * 4
    out = np.zeros(n + bar, np.float32)
    # Fmaj7 - Em7 - Dm7 - Cmaj7 (warm, original progression voicing)
    chords = [[174.6, 220.0, 261.6, 329.6], [164.8, 196.0, 246.9, 293.7], [146.8, 174.6, 220.0, 261.6], [130.8, 164.8, 196.0, 246.9]]
    for b, s in enumerate(range(0, n, bar)):
        ch = chords[b % 4]
        for i, f in enumerate(ch):
            seg = _tone(f * (1 + rng.normal(0, 0.0015)), bar) * 0.16
            off = s + i * 120
            out[off:off + bar] += seg[: len(out[off:off + bar])]
        for k in range(4):
            p = s + k * beat
            if k in (0, 2):  # soft kick
                t = np.arange(int(0.25 * SR)) / SR
                kick = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 25)) * t) * np.exp(-t * 14) * 0.5
                out[p:p + len(kick)] += kick[: len(out[p:p + len(kick)])]
            else:  # soft snare
                m = int(0.18 * SR); sn = rng.normal(0, 1, m) * np.exp(-np.arange(m) / SR * 22) * 0.12
                out[p:p + m] += sn[: len(out[p:p + m])]
            for h in (0, beat // 2):  # hats
                m = int(0.04 * SR); hh = rng.normal(0, 1, m) * np.exp(-np.arange(m) / SR * 90) * 0.05
                q = p + h; out[q:q + m] += hh[: len(out[q:q + m])]
    out = out[:n]
    out += rng.normal(0, 0.004, n).astype(np.float32)  # vinyl hiss
    k = 6; out = np.convolve(out, np.ones(k) / k, mode="same")  # warm low-pass
    return (out / (abs(out).max() + 1e-6)).astype(np.float32)
