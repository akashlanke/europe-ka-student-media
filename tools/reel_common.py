"""Shared helpers for weekly reels. Usage in a reel script:
    from reel_common import *
    S = [...]; run(S, "slug")        # python3 reel_x.py preview  |  python3 reel_x.py
Each reel renders into ../build/<slug>/ so several can render at once.
"""
import os, sys
os.environ.setdefault("OUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build",
                                              os.path.splitext(os.path.basename(sys.argv[0]))[0]))
import make
from make import F, WHITE, YEL, MUTED, W
from PIL import ImageDraw, Image

T = lambda text, font, y, color=WHITE: {"text": text, "font": font, "y": y, "color": color}
C = lambda title, sub, y, badge=None: {"kind": "card", "title": title, "sub": sub, "y": y, **({"badge": badge} if badge else {})}
R = lambda title, y, value=None, check=False, hl=False: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl}
P = lambda text, y: {"kind": "pill", "text": text, "y": y}

def check_fit(S):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    bad = []
    for els, _ in S:
        for e in els:
            k = e.get("kind", "text")
            if k == "text":
                w = d.textlength(e["text"], font=e["font"]); lim = W - 100
            elif k == "card":
                w = max(d.textlength(e["title"], font=F("Bold", 58)), d.textlength(e["sub"], font=F("Regular", 38)))
                lim = W - 180 - (168 if e.get("badge") else 50) - 30
            elif k == "row":
                w = d.textlength(e["title"], font=F("Medium", 46)) + (d.textlength(e["value"], font=F("Bold", 50)) if e.get("value") else 0) + 40
                lim = W - 180 - (118 if e.get("check") else 44) - 44
            else:
                w = d.textlength(e["text"], font=F("Bold", 54)) + 100; lim = W - 60
            if w > lim: bad.append((e.get("text") or e.get("title"), int(w), lim))
    return bad

def run(S, outname):
    make.SCENES = [{"dur": 4.0, "els": els} for els, _ in S]
    for sc in make.SCENES:
        for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i
    bad = check_fit(S)
    if bad:
        print("TOO WIDE:", bad); sys.exit(1)
    if sys.argv[1:] == ["preview"]:
        make.TOTAL = 4 * len(S)
        for i, sc in enumerate(make.SCENES):
            make.frame(sc, 3.9, 4 * i + 3.9).save(os.path.join(make.OUT, f"prev_{i}.jpg"), quality=85)
        print("preview in", make.OUT); sys.exit()
    import make2_lib
    make2_lib.TT = os.path.expanduser("~/tts/")
    make2_lib.build(make, [c for _, c in S], outname + ".mp4")
