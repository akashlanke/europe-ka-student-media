"""Meme Reel maker: python3 mk.py spec.json out.mp4
spec: {name, steps, html (with /*HIDE*/ and .s1.. classes), hook, lines: [[text, voice, speed, step]]}"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/europe-ka-student-media/tools")
import make2_lib
from kokoro_onnx import Kokoro
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, SR = 1080, 1920, 30, 24000
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
subprocess.run(["node", "render.js", sys.argv[1]], check=True)
steps = [Image.open(f"{spec['name']}_{k}.png").convert("RGB") for k in range(1, spec["steps"] + 1)]
k = Kokoro(os.path.expanduser("~/tts/kokoro.onnx"), os.path.expanduser("~/tts/voices.bin"))
audio = [np.zeros(int(SR * 0.08), np.float32)]; t = 0.08; starts = {}
for text, voice, sp, st in spec["lines"]:
    s, _ = k.create(text, voice=voice, speed=sp, lang="hi")
    nz = np.where(abs(s) > 0.01)[0]; s = s[max(nz[0] - 300, 0):nz[-1] + 600].astype(np.float32)
    starts.setdefault(st, t); audio += [s, np.zeros(int(SR * 0.18), np.float32)]; t += len(s) / SR + 0.18
TOTAL = t + 0.9
a = np.concatenate(audio); a = np.concatenate([a, np.zeros(int(SR * TOTAL) - len(a), np.float32)])
a = a / (abs(a).max() + 1e-6) * 0.9; mix = a + 0.12 * make2_lib.music_bed(len(a)); mix = mix / (abs(mix).max() + 1e-6) * 0.95
sf.write("a.wav", mix, SR)
FD = "/usr/share/fonts/truetype/google-fonts/"
bg = Image.new("RGB", (W, H)); d = ImageDraw.Draw(bg)
for y in range(H):
    q = y / H; d.line([(0, y), (W, y)], fill=(int(10 + 14 * q), int(22 + 26 * q), int(56 + 54 * q)))
logo = Image.open("/home/claude/europe-ka-student-media/assets/logo.png").convert("RGBA").resize((84, 84))
m = Image.new("L", (84, 84), 0); ImageDraw.Draw(m).ellipse([0, 0, 83, 83], fill=255); logo.putalpha(m)
bg.paste(logo, (70, 104), logo); d.text((168, 120), "EUROPE KA STUDENT", font=ImageFont.truetype(FD + "Poppins-Bold.ttf", 40), fill=(255, 255, 255))
hf = ImageFont.truetype(FD + "Poppins-Bold.ttf", 58); hw = d.textlength(spec["hook"], font=hf)
d.text(((W - hw) / 2, 1700), spec["hook"], font=hf, fill=(255, 122, 61))
Y0 = 300
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "a.wav",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
for fi in range(int(TOTAL * FPS)):
    tt = fi / FPS
    cur = max([s for s, st in starts.items() if st <= tt + 1e-6] or [1])
    lt = tt - starts.get(cur, 0)
    sc = 1.0 + 0.035 * max(0, 1 - lt / 0.25)  # small pop on each reveal
    im = steps[cur - 1]
    if sc > 1.001: im = im.resize((int(W * sc), int(1350 * sc)), Image.BILINEAR)
    fr = bg.copy(); fr.paste(im, ((W - im.width) // 2, Y0 - (im.height - 1350) // 2))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print("total", round(TOTAL, 2), starts)
