import os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

TT = os.environ.get("TTS_DIR", os.path.expanduser("~/tts/"))
SR = 24000

def music_bed(N):
    tt = np.arange(N) / SR
    beat = 60 / 96; bar = beat * 4
    music = np.zeros(N, dtype=np.float32)
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 261.63, 329.63], [196.0, 246.94, 293.66]]
    for i in range(int(N / SR / bar) + 1):
        t0 = i * bar; a, b = int(t0 * SR), min(N, int((t0 + bar) * SR))
        if a >= N: break
        x = tt[a:b] - t0
        env = np.minimum(1, x / 0.4) * np.minimum(1, (bar - x) / 0.4)
        for f in chords[i % 4]:
            music[a:b] += 0.12 * env * (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2 * f * x))
        music[a:b] += 0.18 * env * np.sin(2 * np.pi * chords[i % 4][0] / 2 * x)
    rng = np.random.default_rng(1)
    for j in range(int(N / SR / beat) + 1):
        a = int(j * beat * SR)
        if a >= N: break
        n = min(int(0.25 * SR), N - a); x = np.arange(n) / SR
        music[a:a + n] += 0.5 * np.exp(-x * 18) * np.sin(2 * np.pi * (55 + 60 * np.exp(-x * 30)) * x)
        h = int((j + 0.5) * beat * SR)
        if h < N:
            m = min(int(0.05 * SR), N - h)
            music[h:h + m] += 0.06 * rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 80)
    music /= (np.abs(music).max() + 1e-6)
    return music * np.minimum(1, tt / 1.0) * np.minimum(1, (tt[-1] - tt) / 1.2)

def build(make, CHUNKS, outname, voice="hm_omega", speed=1.1, gap_s=0.28):
    k = Kokoro(TT + "kokoro.onnx", TT + "voices.bin")
    parts = []
    for scene, chunks in zip(make.SCENES, CHUNKS):
        t = 0.25
        audio = np.zeros(int(SR * t), dtype=np.float32)
        for ch in chunks:
            line, els = ch[0], ch[1]
            sp = ch[2] if len(ch) > 2 else speed
            for e in els: scene["els"][e]["t"] = t
            s, sr = k.create(line, voice=voice, speed=sp, lang="hi")
            gap = np.zeros(int(SR * gap_s), dtype=np.float32)
            audio = np.concatenate([audio, s.astype(np.float32), gap]); t += len(s) / SR + gap_s
        dur = round((t + 0.4) * make.FPS) / make.FPS
        scene["dur"] = dur
        audio = np.concatenate([audio, np.zeros(int(SR * dur) - len(audio), dtype=np.float32)])
        parts.append(audio)
    make.TOTAL = sum(s["dur"] for s in make.SCENES)
    v = np.concatenate(parts); v = v / (np.abs(v).max() + 1e-6) * 0.9
    mix = v + 0.12 * music_bed(len(v)); mix = mix / (np.abs(mix).max() + 1e-6) * 0.95
    D = make.OUT
    sf.write(os.path.join(D, "audio.wav"), mix, SR)
    g = 0
    for i, s in enumerate(make.SCENES):
        make.render(i, s, g); g += s["dur"]
    with open(os.path.join(D, "list.txt"), "w") as f:
        for i in range(len(make.SCENES)): f.write(f"file 's{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(D, "list.txt"),
                    "-c", "copy", os.path.join(D, "silent.mp4")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(D, "silent.mp4"), "-i", os.path.join(D, "audio.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    os.path.join(D, outname)], check=True)
    print("total", round(make.TOTAL, 1), [round(s["dur"], 1) for s in make.SCENES])
