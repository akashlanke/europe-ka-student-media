"""Overlay glass info cards, subtitles and logo on a Flow clip (720x1280 -> 1080x1920)."""
import sys, subprocess, numpy as np
sys.path.insert(0, "/home/claude/reel")
from make import F, emoji_img
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = 1080, 1920, 24
ORANGE, WHITE, NAVY = (255, 122, 61), (255, 255, 255), (12, 26, 64)
LOGO = Image.open("/home/claude/europe-ka-student-media/assets/logo.png").convert("RGBA").resize((80, 80))
SUBS = [(0.9, 3.2, ["Italy mein padhai", "FREE ho sakti hai?"]), (4.2, 7.0, ["Haan bhai,", "DSU scholarship se!"]), (8.4, 9.6, ["Fees", "MAAF!"]), (9.65, 11.5, ["Mensa ka", "khana!"]), (11.5, 13.9, ["Har saal", "€7,000 tak!"]), (14.0, 16.1, ["FOLLOW karo!", "Europe Ka Student"])]
CARD = (4.3, "DSU Scholarship", "🎓", [("Fees maaf", "✅", 8.4), ("Mensa khana", "✅", 9.7), ("€7,000/saal tak", "💶", 11.6)])
def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def glass(frame, box, r=36):
    x0, y0, x1, y1 = box; reg = frame.crop(box).filter(ImageFilter.GaussianBlur(18))
    ov = Image.new("RGBA", reg.size, (255, 255, 255, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([0, 0, reg.width - 1, reg.height - 1], r, fill=(15, 25, 60, 150), outline=(255, 255, 255, 90), width=3)
    reg = Image.alpha_composite(reg.convert("RGBA"), ov)
    m = Image.new("L", reg.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, reg.width - 1, reg.height - 1], r, fill=255)
    frame.paste(reg.convert("RGB"), (x0, y0), m)
def card_layer(t):
    st, title, emo, rows = CARD; lt = t - st
    if lt < 0: return None
    a = ease(lt / 0.5); return a, title, emo, rows, lt
def stroke_text(d, xy, txt, font, fill):
    d.text(xy, txt, font=font, fill=fill, stroke_width=8, stroke_fill=(0, 0, 0))
src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
out = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", sys.argv[1],
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", sys.argv[2]], stdin=subprocess.PIPE)
fi = 0
fb, fs, ft = F("Bold", 76), F("Bold", 42), F("Bold", 48)
while True:
    raw = src.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = fi / FPS; frame = Image.frombytes("RGB", (W, H), raw)
    c = card_layer(t)
    if c:
        a, title, emo, rows, lt = c; y0 = int(130 - 80 * (1 - a)); box = (150, y0, W - 150, y0 + 105 + 74 * len(rows))
        glass(frame, box); d = ImageDraw.Draw(frame)
        e = emoji_img(emo, 56).convert("RGBA"); frame.paste(e, (box[0] + 30, y0 + 26), e)
        d.text((box[0] + 110, y0 + 30), title, font=ft, fill=WHITE)
        for i, (txt, em, rt) in enumerate(rows):
            ra = ease((t - rt) / 0.35)
            if ra <= 0: continue
            yy = y0 + 100 + 74 * i; x = box[0] + 40 + int(40 * (1 - ra))
            e = emoji_img(em, 44).convert("RGBA"); frame.paste(e, (x, yy + 6), e)
            d.text((x + 70, yy + 2), txt, font=fs, fill=ORANGE if "€" in txt else WHITE)
    d = ImageDraw.Draw(frame)
    for s0, s1, lines in SUBS:
        if s0 <= t <= s1:
            for i, ln in enumerate(lines):
                w = d.textlength(ln, font=fb); stroke_text(d, ((W - w) / 2, 1430 + i * 100), ln, fb, ORANGE if i == 1 else WHITE)
    frame.paste(LOGO, (40, 60), LOGO); d.text((136, 80), "EUROPE KA STUDENT", font=F("Bold", 34), fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    out.stdin.write(frame.tobytes()); fi += 1
out.stdin.close(); out.wait(); print("frames", fi)
