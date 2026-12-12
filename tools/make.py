import subprocess, sys, os, math
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
OUT = os.environ.get("OUT_DIR", os.path.dirname(os.path.abspath(__file__)))
FD = "/usr/share/fonts/truetype/google-fonts/"
def F(w, s): return ImageFont.truetype(FD + f"Poppins-{w}.ttf", s)

BG1, BG2 = (10, 22, 56), (24, 48, 110)
WHITE, YEL, MUTED = (255, 255, 255), (255, 122, 61), (178, 192, 228)  # accent = brand orange #FF7A3D
CARD = (255, 255, 255)
_lg = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "logo.png")).convert("RGBA").resize((84, 84), Image.LANCZOS)
_m = Image.new("L", (84 * 4, 84 * 4), 0); ImageDraw.Draw(_m).ellipse([0, 0, 84 * 4 - 1, 84 * 4 - 1], fill=255)
_lg.putalpha(_m.resize((84, 84), Image.LANCZOS))
LOGO = Image.new("RGBA", (84, 84), (0, 0, 0, 0)); LOGO.alpha_composite(_lg)
ImageDraw.Draw(LOGO).ellipse([1, 1, 82, 82], outline=(255, 255, 255, 90), width=2)

# background gradient, made once
bg = Image.new("RGB", (W, H))
bd = ImageDraw.Draw(bg)
for y in range(H):
    k = y / H
    bd.line([(0, y), (W, y)], fill=tuple(int(BG1[i] + (BG2[i] - BG1[i]) * k) for i in range(3)))
# EU-style ring of small stars (dots) faintly in the top right
for i in range(0):
    a = i * math.pi / 6
    cx, cy = 900 + 120 * math.cos(a), 260 + 120 * math.sin(a)
    bd.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(60, 80, 140))

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def blend(c, a):
    return c  # alpha handled via layer

TOTAL = None

_EMO = {}
def emoji_img(ch, size):
    k = (ch, size)
    if k not in _EMO:
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)
        sh = Image.new("RGBA", (size + 60, size + 60), (0, 0, 0, 0))
        from PIL import ImageFilter
        shadow = Image.new("RGBA", im.size, (0, 0, 0, 120)); shadow.putalpha(im.getchannel("A").point(lambda v: int(v * .5)))
        sh.alpha_composite(shadow, (40, 50)); sh = sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(im, (30, 20))
        _EMO[k] = sh
    return _EMO[k]

def draw_text_c(layer, text, font, color, y, alpha):
    d = ImageDraw.Draw(layer)
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=color + (int(255 * alpha),))

def frame(scene, t, gt):
    img = bg.copy().convert("RGBA")
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dur = scene["dur"]
    out_a = 1 - ease((t - (dur - 0.25)) / 0.25) if t > dur - 0.25 else 1.0
    for el in scene["els"]:
        p = ease((t - el.get("t", 0)) / 0.45)
        if p <= 0: continue
        a = p * out_a
        dy = (1 - p) * 50
        kind = el.get("kind", "text")
        if kind == "text":
            txt = el["text"]
            if callable(txt): txt = txt(t)
            if "x" in el:
                d.text((el["x"], el["y"] + dy), txt, font=el["font"], fill=el.get("color", WHITE) + (int(255 * a),))
            elif "cx" in el:
                tw = d.textlength(txt, font=el["font"])
                d.text((el["cx"] - tw / 2, el["y"] + dy), txt, font=el["font"], fill=el.get("color", WHITE) + (int(255 * a),))
            else:
                draw_text_c(layer, txt, el["font"], el.get("color", WHITE), el["y"] + dy, a)
        elif kind == "emoji":
            em = emoji_img(el["char"], el.get("size", 260))
            bob = math.sin((gt + el.get("phase", 0)) * 1.6) * 14
            em2 = em.copy(); em2.putalpha(em.getchannel("A").point(lambda v: int(v * a)))
            layer.alpha_composite(em2, (int(el["x"] - em.width / 2), int(el["y"] + dy + bob)))
        elif kind == "card":
            x0, x1, y0 = el.get("x0", 90), el.get("x1", W - 90), el["y"] + dy
            h = el.get("h", 180)
            d.rounded_rectangle([x0, y0, x1, y0 + h], 36, fill=(255, 255, 255, int(28 * a)),
                                outline=YEL + (int(200 * a),), width=4)
            if el.get("badge"):
                d.ellipse([x0 + 36, y0 + h / 2 - 48, x0 + 132, y0 + h / 2 + 48], fill=YEL + (int(255 * a),))
                bf = F("Bold", 52)
                bw = d.textlength(el["badge"], font=bf)
                d.text((x0 + 84 - bw / 2, y0 + h / 2 - 38), el["badge"], font=bf, fill=BG1 + (int(255 * a),))
                tx = x0 + 168
            else:
                tx = x0 + 50
            d.text((tx, y0 + 34), el["title"], font=F("Bold", 58), fill=WHITE + (int(255 * a),))
            d.text((tx, y0 + 108), el["sub"], font=F("Regular", 38), fill=MUTED + (int(255 * a),))
        elif kind == "row":
            x0, x1, y0, h = el.get("x0", 90), el.get("x1", W - 90), el["y"] + dy, 112
            hl = el.get("hl", False)
            d.rounded_rectangle([x0, y0, x1, y0 + h], 28,
                                fill=(YEL + (int(235 * a),)) if hl else (255, 255, 255, int(28 * a)),
                                outline=YEL + (int(160 * a),), width=3)
            tc = BG1 if hl else WHITE
            tx = x0 + 44
            if el.get("check"):
                cx, cy = x0 + 64, y0 + h / 2
                d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=YEL + (int(255 * a),))
                d.line([(cx - 12, cy), (cx - 3, cy + 10), (cx + 13, cy - 10)], fill=BG1 + (int(255 * a),), width=6)
                tx = x0 + 118
            d.text((tx, y0 + 24), el["title"], font=F("Medium", 46), fill=tc + (int(255 * a),))
            if el.get("value"):
                vf = F("Bold", 50)
                vw = d.textlength(el["value"], font=vf)
                d.text((x1 - 44 - vw, y0 + 22), el["value"], font=vf, fill=(BG1 if hl else YEL) + (int(255 * a),))
        elif kind == "pill":
            f = F("Bold", 54)
            w = d.textlength(el["text"], font=f)
            x0 = (W - w) / 2 - 50
            y0 = el["y"] + dy
            d.rounded_rectangle([x0, y0, x0 + w + 100, y0 + 110], 55, fill=YEL + (int(255 * a),))
            d.text((x0 + 50, y0 + 18), el["text"], font=f, fill=BG1 + (int(255 * a),))
    # brand + progress bar (always on)
    layer.paste(LOGO, (70, 104), LOGO)
    d.text((168, 120), "EUROPE KA STUDENT", font=F("Bold", 40), fill=WHITE + (235,))
    d.rectangle([168, 178, 300, 184], fill=YEL + (230,))
    d.rounded_rectangle([70, H - 140, W - 70, H - 128], 6, fill=(255, 255, 255, 50))
    d.rounded_rectangle([70, H - 140, 70 + (W - 140) * gt / TOTAL, H - 128], 6, fill=YEL + (255,))
    img.alpha_composite(layer)
    return img.convert("RGB")

def count(t):
    v = int(1400 * ease((t - 0.2) / 1.1))
    return f"€{v:,}"

SCENES = [
    {"dur": 3.6, "els": [
        {"text": "EU aapko", "font": F("Medium", 72), "y": 560+120, "t": 0},
        {"text": count, "font": F("Bold", 230), "color": YEL, "y": 660+120, "t": 0.15},
        {"text": "har mahine dega", "font": F("Bold", 84), "y": 960+120, "t": 0.7},
        {"text": "sirf padhne ke liye", "font": F("Italic", 64), "color": MUTED, "y": 1080+120, "t": 1.2},
    ]},
    {"dur": 4.0, "els": [
        {"text": "Iska naam hai", "font": F("Medium", 60), "color": MUTED, "y": 560+120, "t": 0},
        {"text": "Erasmus Mundus", "font": F("Bold", 110), "y": 650+120, "t": 0.25},
        {"text": "Joint Masters", "font": F("Bold", 110), "color": YEL, "y": 780+120, "t": 0.5},
        {"text": "2 saal  ·  2-3 countries  ·  1 degree", "font": F("Medium", 50), "y": 980+120, "t": 1.2},
    ]},
    {"dur": 5.2, "els": [
        {"text": "Kya milta hai?", "font": F("Bold", 96), "y": 380+120, "t": 0},
        {"kind": "card", "y": 580+120, "t": 0.5, "title": "€1,400 har mahine", "sub": "max 24 months  (≈ €33,600)"},
        {"kind": "card", "y": 800+120, "t": 1.3, "title": "Tuition fees: FREE", "sub": "poori degree ki"},
        {"kind": "card", "y": 1020+120, "t": 2.1, "title": "Travel + settle support", "sub": "ghar se Europe tak"},
    ]},
    {"dur": 5.2, "els": [
        {"text": "Apply kaise karein?", "font": F("Bold", 92), "y": 380+120, "t": 0},
        {"kind": "card", "y": 580+120, "t": 0.5, "badge": "1", "title": "Programme chuno", "sub": "official EMJM catalogue se"},
        {"kind": "card", "y": 800+120, "t": 1.3, "badge": "2", "title": "Seedha apply karo", "sub": "har programme ka alag form"},
        {"kind": "card", "y": 1020+120, "t": 2.1, "badge": "3", "title": "Deadline: Oct - Jan", "sub": "2027 intake: abhi chal rahi hai!"},
    ]},
    {"dur": 3.8, "els": [
        {"text": "Save karo", "font": F("Bold", 120), "color": YEL, "y": 600+120, "t": 0},
        {"text": "aur us dost ko bhejo", "font": F("Medium", 66), "y": 790+120, "t": 0.4},
        {"text": "jise Europe jaana hai", "font": F("Medium", 66), "y": 880+120, "t": 0.6},
        {"kind": "pill", "text": "Follow: Europe Ka Student", "y": 1080+120, "t": 1.1},
    ]},
]
TOTAL = sum(s["dur"] for s in SCENES)

def render(i, s, g0):
    tmp = os.path.join(OUT, f"tmp_s{i}.mp4"); fin = os.path.join(OUT, f"s{i}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    n = int(round(s["dur"] * FPS))
    for k in range(n):
        t = k / FPS
        p.stdin.write(frame(s, t, g0 + t).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, fin)

if __name__ == "__main__":
    if sys.argv[1:] == ["preview"]:
        g = 0
        for i, s in enumerate(SCENES):
            frame(s, s["dur"] - 0.4, g + s["dur"] - 0.4).save(os.path.join(OUT, f"prev{i}.jpg"), quality=85)
            g += s["dur"]
    else:
        g = 0
        for i, s in enumerate(SCENES):
            render(i, s, g); g += s["dur"]
        with open(os.path.join(OUT, "list.txt"), "w") as f:
            for i in range(len(SCENES)): f.write(f"file 's{i}.mp4'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", os.path.join(OUT, "list.txt"), "-c", "copy",
                        os.path.join(OUT, "Erasmus Mundus Reel sample.mp4")], check=True)
