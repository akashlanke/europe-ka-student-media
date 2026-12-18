"""Landscape 1920x1080 YouTube long videos. Usage in a script:
    from wide_lib import *
    S = [(els, [(hindi_line, [el idx], speed), ...]), ...]; run(S, "slug")
python3 wide_x.py preview -> frames in ../build/<script>/ ; python3 wide_x.py -> mp4.
Voice B = Edge hi-IN-MadhurNeural (falls back to Kokoro hm_psi)."""
import os, sys, subprocess, numpy as np, soundfile as sf
os.environ.setdefault("OUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build",
                                              os.path.splitext(os.path.basename(sys.argv[0]))[0]))
os.makedirs(os.environ["OUT_DIR"], exist_ok=True)
from PIL import Image, ImageDraw
import make, make2_lib
from make import F, WHITE, MUTED
make.W, make.H = 1920, 1080
W, H = 1920, 1080
bg = Image.new("RGB", (W, H)); bd = ImageDraw.Draw(bg)
for y in range(H):
    k = y / H
    bd.line([(0, y), (W, y)], fill=tuple(int(make.BG1[i] + (make.BG2[i] - make.BG1[i]) * k) for i in range(3)))
for r, a in [(520, 18), (360, 26), (220, 34)]:
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([1480 - r, 520 - r, 1480 + r, 520 + r], fill=(255, 122, 61, a // 3))
    bg = Image.alpha_composite(bg.convert("RGBA"), glow).convert("RGB")
make.bg = bg
O = make.YEL; L = 120; CW = 1180
T = lambda text, font, y, color=WHITE, x=L: {"text": text, "font": font, "y": y, "color": color, "x": x}
C = lambda title, sub, y, x0=L, x1=CW: {"kind": "card", "title": title, "sub": sub, "y": y, "x0": x0, "x1": x1}
R = lambda title, y, value=None, check=False, hl=False, x0=L, x1=CW: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl, "x0": x0, "x1": x1}
E = lambda ch, x, y, size=300, phase=0: {"kind": "emoji", "char": ch, "x": x, "y": y, "size": size, "phase": phase}
CT = lambda text, font, y, color=WHITE: {"text": text, "font": font, "y": y, "color": color}
P = lambda text, y: {"kind": "pill", "text": text, "y": y}
SR = 24000
ETTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calm", "etts.py")

def check_fit(S):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10))); bad = []
    for els, _ in S:
        for e in els:
            k = e.get("kind", "text")
            if k == "text":
                w = d.textlength(e["text"], font=e["font"]); x = e.get("x", (W - w) / 2); lim = (1880 - x) if "x" in e else W - 80
            elif k == "card":
                w = max(d.textlength(e["title"], font=F("Bold", 58)), d.textlength(e["sub"], font=F("Regular", 38))); lim = e["x1"] - e["x0"] - 100
            elif k == "row":
                w = d.textlength(e["title"], font=F("Medium", 46)) + (d.textlength(e["value"], font=F("Bold", 50)) if e.get("value") else 0) + 40
                lim = e["x1"] - e["x0"] - (118 if e.get("check") else 44) - 44
            else: continue
            if w > lim: bad.append((e.get("text") or e.get("title"), int(w), int(lim)))
    return bad

_kok = None
def say(text, speed):
    try:
        subprocess.run(["python3", ETTS, text, "/tmp/wl_line.mp3", "hi-IN-MadhurNeural", "%+d%%" % int(round((speed - 1) * 100))],
                       check=True, timeout=60, capture_output=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/wl_line.mp3", "-ar", str(SR), "-ac", "1", "/tmp/wl_line.wav"], check=True)
        x, _ = sf.read("/tmp/wl_line.wav", dtype="float32")
    except Exception as ex:
        global _kok
        print("edge failed, kokoro fallback:", ex)
        if _kok is None:
            from kokoro_onnx import Kokoro
            _kok = Kokoro(os.path.expanduser("~/tts/kokoro.onnx"), os.path.expanduser("~/tts/voices.bin"))
        x, _ = _kok.create(text, voice="hm_psi", speed=speed, lang="hi"); x = x.astype(np.float32)
    nz = np.where(abs(x) > 0.01)[0]
    return x[max(nz[0] - 300, 0): nz[-1] + 900] if len(nz) else x

def run(S, outname, gap_s=0.25):
    make.SCENES = [{"dur": 6.0, "els": els} for els, _ in S]
    for sc in make.SCENES:
        for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i
    bad = check_fit(S)
    if bad: print("TOO WIDE:", bad); sys.exit(1)
    if sys.argv[1:] == ["preview"]:
        make.TOTAL = 6 * len(S)
        for i, sc in enumerate(make.SCENES):
            make.frame(sc, 5.0, 6 * i + 5).save(os.path.join(make.OUT, f"w_{i}.jpg"), quality=85)
        print("preview in", make.OUT); sys.exit()
    parts, chapters, g = [], [], 0.0
    for si, (scene, (_, chunks)) in enumerate(zip(make.SCENES, S)):
        t = 0.05 if si == 0 else 0.25          # first scene: voice + hook from frame 1
        audio = np.zeros(int(SR * t), dtype=np.float32)
        for ch in chunks:
            line, els = ch[0], ch[1]; sp = ch[2] if len(ch) > 2 else 1.08
            for e in els: scene["els"][e]["t"] = max(0.0, t - (0.15 if si == 0 else 0))
            s = say(line, sp)
            audio = np.concatenate([audio, s, np.zeros(int(SR * gap_s), np.float32)]); t += len(s) / SR + gap_s
        dur = round((t + 0.4) * make.FPS) / make.FPS; scene["dur"] = dur
        audio = np.concatenate([audio, np.zeros(int(SR * dur) - len(audio), dtype=np.float32)])
        parts.append(audio); chapters.append(round(g, 2)); g += dur
    make.TOTAL = g
    v = np.concatenate(parts); v = v / (np.abs(v).max() + 1e-6) * 0.9
    mix = v + 0.10 * make2_lib.music_bed(len(v)); mix = mix / (np.abs(mix).max() + 1e-6) * 0.95
    D = make.OUT; sf.write(os.path.join(D, "audio.wav"), mix, SR)
    gg = 0
    for i, s in enumerate(make.SCENES):
        make.render(i, s, gg); gg += s["dur"]
    with open(os.path.join(D, "list.txt"), "w") as f:
        for i in range(len(make.SCENES)): f.write(f"file 's{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(D, "list.txt"), "-c", "copy", os.path.join(D, "silent.mp4")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(D, "silent.mp4"), "-i", os.path.join(D, "audio.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(D, outname + ".mp4")], check=True)
    print("total", round(g, 1), "chapters", ["%d:%02d" % (c // 60, c % 60) for c in chapters])
