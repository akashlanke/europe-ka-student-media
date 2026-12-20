"""Fast-cut kinetic Reel demo (1080x1920, 30 fps): punch-in text beats, flash cuts, shake, emoji pops."""
import sys, subprocess, numpy as np, soundfile as sf, random
sys.path.insert(0, "/home/claude/reel")
import make, make2_lib
from make import F, emoji_img
from kokoro_onnx import Kokoro
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 24000
NAVY, NAVY2, ORANGE, WHITE, DARK = (12, 26, 64), (34, 64, 154), (255, 122, 61), (255, 255, 255), (8, 14, 36)
LOGO = Image.open("/home/claude/europe-ka-student-media/assets/logo.png").convert("RGBA").resize((86, 86))

# Each line: (voice text, speed, [beats]); a beat = (lines[(text, size, color)], emoji, bg)
import importlib, json
SCRIPT = importlib.import_module(sys.argv[1]).SCRIPT
OUT = sys.argv[2]

import subprocess as sp2
def say(text, rate):
    sp2.run(["python3", "etts.py", text, "line.mp3", "hi-IN-MadhurNeural", rate], check=True)
    sp2.run(["ffmpeg", "-y", "-v", "error", "-i", "line.mp3", "-ar", str(SR), "-ac", "1", "line.wav"], check=True)
    x, _ = sf.read("line.wav", dtype="float32")
    nz = np.where(abs(x) > 0.01)[0]
    return x[max(nz[0] - 600, 0): nz[-1] + 1200] if len(nz) else x
audio, beats, t = [np.zeros(int(SR * 0.15), np.float32)], [], 0.15
for text, sp, bl in SCRIPT:
    s = say(text, "+%d%%" % int((sp - 1) * 100)); d = len(s) / SR + 0.12
    for i, b in enumerate(bl): beats.append((t + d * i / len(bl), b))
    audio += [s.astype(np.float32), np.zeros(int(SR * 0.12), np.float32)]; t += d
TOTAL = t + 0.5
a = np.concatenate(audio); a = np.concatenate([a, np.zeros(int(SR * TOTAL) - len(a), np.float32)])
a = a / (abs(a).max() + 1e-6) * 0.9; import lofi; mix = a + 0.20 * lofi.lofi_bed(len(a)); mix = mix / (abs(mix).max() + 1e-6) * 0.95
sf.write("a.wav", mix, SR)

def grad(bg):
    top = np.array(bg, float); bot = np.clip(top * 0.55, 0, 255)
    g = np.linspace(0, 1, H)[:, None, None]; arr = (top * (1 - g) + bot * g).astype(np.uint8)
    return Image.fromarray(np.repeat(arr, W, axis=1))
BG = {c: grad(c) for c in {NAVY, NAVY2, ORANGE}}

def card(beat):
    lines, emo, bg = beat
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fonts = [F("Bold", sz) for _, sz, _ in lines]
    hs = [f.getbbox(tx)[3] - f.getbbox(tx)[1] for (tx, _, _), f in zip(lines, fonts)]
    y = 860 - (sum(hs) + 40 * (len(lines) - 1)) // 2
    for (tx, sz, col), f, h in zip(lines, fonts, hs):
        while d.textlength(tx, font=f) > W - 120: sz -= 8; f = F("Bold", sz)
        bb = f.getbbox(tx); x = (W - d.textlength(tx, font=f)) / 2
        shadow = (0, 0, 0, 110) if bg != ORANGE else (120, 40, 0, 90)
        d.text((x + 6, y - bb[1] + 8), tx, font=f, fill=shadow); d.text((x, y - bb[1]), tx, font=f, fill=col)
        y += h + 40
    if emo:
        e = emoji_img(emo, 240).convert("RGBA"); im.alpha_composite(e, ((W - e.width) // 2, y + 40))
    return im, bg

def ease(x): return 1 - (1 - min(max(x, 0), 1)) ** 3
cards = [(st, *card(b)) for st, b in beats]
random.seed(3)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", "a.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                      "-shortest", OUT], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for fi in range(N):
    tt = fi / FPS
    idx = max(i for i, (st, _, _) in enumerate(cards) if st <= tt + 1e-6) if tt >= cards[0][0] else 0
    st, fg, bg = cards[idx]; lt = tt - st
    frame = BG[bg].copy()
    # slow zoom on bg grid lines for motion
    dr = ImageDraw.Draw(frame); off = int(tt * 18) % 120
    for yy in range(-120 + off, H, 120): dr.line([(0, yy), (W, yy)], fill=tuple(min(255, c + 14) for c in bg), width=2)
    sc = 1.06 - 0.06 * ease(lt / 0.5)        # punch-in then gentle breathe
    fgs = fg.resize((int(W * sc), int(H * sc)), Image.BILINEAR)
    sx = sy = 0
    sy = int(40 * (1 - ease(lt / 0.45)))  # impact shake
    alpha = ease(lt / 0.35); fgs.putalpha(fgs.getchannel('A').point(lambda v: int(v * alpha))); frame.paste(fgs, ((W - fgs.width) // 2 + sx, (H - fgs.height) // 2 + sy), fgs)
    frame.paste(LOGO, (40, 60), LOGO)
    d = ImageDraw.Draw(frame); d.text((140, 82), "EUROPE KA STUDENT", font=F("Bold", 34), fill=WHITE)
    d.rounded_rectangle([60, H - 120, W - 60, H - 108], 6, fill=(255, 255, 255, 60))
    d.rounded_rectangle([60, H - 120, 60 + int((W - 120) * tt / TOTAL), H - 108], 6, fill=ORANGE if bg != ORANGE else WHITE)
    p.stdin.write(frame.tobytes())
p.stdin.close(); p.wait(); print("total", TOTAL, "beats", len(cards))
