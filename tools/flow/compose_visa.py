"""Overlay glass info cards, subtitles and logo on a Flow clip (720x1280 -> 1080x1920)."""
import sys, subprocess, numpy as np
sys.path.insert(0, "/home/claude/reel")
from make import F, emoji_img
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = 1080, 1920, 24
ORANGE, WHITE, NAVY = (255, 122, 61), (255, 255, 255), (12, 26, 64)
LOGO = Image.open("/home/claude/europe-ka-student-media/assets/logo.png").convert("RGBA").resize((80, 80))
SUBS = [(0.05, 1.7, ["Bank mein €7,000...", ""]), (1.8, 2.9, ["Visa pakka!", ""]), (3.1, 6.0, ["KYA?!", "Ab €10,000+ chahiye?!"]), (9.4, 11.6, ["€10,180", "har saal!"]), (11.8, 13.4, ["6 mahine ka", "bank statement"]), (13.5, 14.6, ["+ ghar ka proof", ""]), (14.7, 16.0, ["SAVE karo!", "Follow: Europe Ka Student"])]
CARD = (6.2, "Italy study visa 2026/27", "💶", [("€10,180 / saal (approx.)", "💶", 9.5), ("6 mahine ka bank statement", "🏦", 11.9), ("Ghar (accommodation) ka proof", "🏠", 13.6)])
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
fb, fs, ft = F("Bold", 72), F("Bold", 36), F("Bold", 42)
while True:
    raw = src.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = fi / FPS; frame = Image.frombytes("RGB", (W, H), raw)
    c = card_layer(t)
    if c:
        a, title, emo, rows, lt = c; y0 = int(160 - 80 * (1 - a)); box = (70, y0, W - 70, y0 + 92 + 56 * len(rows))
        glass(frame, box); d = ImageDraw.Draw(frame)
        e = emoji_img(emo, 92).convert("RGBA").resize((44, 44)); frame.paste(e, (box[0] + 30, y0 + 26), e)
        d.text((box[0] + 86, y0 + 26), title, font=ft, fill=WHITE)
        for i, (txt, em, rt) in enumerate(rows):
            ra = ease((t - rt) / 0.35)
            if ra <= 0: continue
            yy = y0 + 88 + 56 * i; x = box[0] + 40 + int(40 * (1 - ra))
            e = emoji_img(em, 92).convert("RGBA").resize((34, 34)); frame.paste(e, (x, yy + 8), e)
            d.text((x + 58, yy + 2), txt, font=fs, fill=ORANGE if "€" in txt else WHITE)
    d = ImageDraw.Draw(frame)
    for s0, s1, lines in SUBS:
        if s0 <= t <= s1:
            for i, ln in enumerate(lines):
                w = d.textlength(ln, font=fb); stroke_text(d, ((W - w) / 2, 1430 + i * 100), ln, fb, ORANGE if i == 1 else WHITE)
    frame.paste(LOGO, (40, 60), LOGO); d.text((136, 80), "EUROPE KA STUDENT", font=F("Bold", 34), fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    out.stdin.write(frame.tobytes()); fi += 1
out.stdin.close(); out.wait(); print("frames", fi)
