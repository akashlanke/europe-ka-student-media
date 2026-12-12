import os, sys
import make
from make import F, WHITE, YEL, MUTED

T = lambda text, font, y, color=WHITE: {"text": text, "font": font, "y": y, "color": color}
C = lambda title, sub, y: {"kind": "card", "title": title, "sub": sub, "y": y}
R = lambda title, y, value=None, check=False, hl=False: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl}

S = []
S.append(([T("Italy mein FREE paisa?", F("Bold", 76), 540), T("€7,000", F("Bold", 180), 650, YEL),
           T("tak har saal", F("Bold", 76), 880), T("DSU · non-EU bhi eligible", F("Italic", 52), 1000, MUTED)],
          [("इटली में पढ़ाई, और ऊपर से पैसे भी?", [0], 1.15), ("हाँ! सात हज़ार यूरो तक, हर साल!", [1, 2], 1.2),
           ("और नॉन-ईयू स्टूडेंट्स को भी!", [3], 1.15)]))
S.append(([T("Kya milta hai?", F("Bold", 96), 420), C("Cash", "~€7,000/yr tak (region + income pe)", 600),
           C("Fees maaf + mensa khana", "kuch regions mein housing bhi", 820), C("Income-based", "jitni kam income, utna zyada", 1040)],
          [("मिलता क्या है?", [0], 1.2), ("कैश, सात हज़ार यूरो तक,", [1], 1.15),
           ("फ़ीस माफ़, सस्ता खाना, और कहीं कहीं रहने की जगह भी!", [2], 1.15), ("सब फ़ैमिली इनकम पर बेस्ड।", [3], 1.15)]))
S.append(([T("Poori details", F("Bold", 84), 560), T("YouTube pe", F("Bold", 120), 660, YEL),
           T("Documents · Deadlines · Galtiyan", F("Medium", 52), 880), {"kind": "pill", "text": "Follow: Europe Ka Student", "y": 1040}],
          [("डॉक्यूमेंट्स, डेडलाइन्स और गलतियाँ,", [0, 2], 1.15), ("पूरी डिटेल यूट्यूब पर! लिंक बायो में।", [1], 1.15),
           ("फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.15)]))

make.SCENES = [{"dur": 4.0, "els": els} for els, _ in S]
for sc in make.SCENES:
    for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i

if sys.argv[1:] == ["preview"]:
    make.TOTAL = 20
    for i, sc in enumerate(make.SCENES):
        make.frame(sc, 3.9, 4 * i + 3.9).save(os.path.join(make.OUT, f"pi_{i}.jpg"), quality=85)
    sys.exit()

import make2_lib
make2_lib.build(make, [c for _, c in S], "DSU insta 30s.mp4")
