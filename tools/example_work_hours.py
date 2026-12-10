import os, sys
import make
from make import F, WHITE, YEL, MUTED

T = lambda text, font, y, color=WHITE: {"text": text, "font": font, "y": y, "color": color}
C = lambda title, sub, y: {"kind": "card", "title": title, "sub": sub, "y": y}
R = lambda title, y, value=None, check=False, hl=False: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl}

S = []
S.append(([T("Padhai ke saath kaam?", F("Bold", 76), 540), T("20 ghante", F("Bold", 170), 650, YEL),
           T("har hafte, LEGAL", F("Bold", 76), 880), T("Italy · Germany", F("Italic", 56), 1000, MUTED)],
          [("यूरोप में पढ़ाई के साथ... काम?", [0], 1.12), ("हाँ भाई, बिल्कुल कर सकते हो! हफ़्ते में बीस घंटे तक!", [1, 2], 1.2),
           ("लेकिन... हर देश के रूल्स अलग हैं।", [3], 0.98)]))
S.append(([T("Italy", F("Bold", 110), 400, YEL), T("Study permit (permesso) pe", F("Medium", 48), 540, MUTED),
           R("Har hafte", 660, "20 ghante"), R("Saal mein", 800, "max 1,040 ghante"),
           R("Contract zaroori", 940, None, True)],
          [("पहले, इटली!", [0], 1.15), ("स्टडी परमिट है?", [1], 1.15), ("तो हफ़्ते में बीस घंटे तक काम कर सकते हो।", [2], 1.08),
           ("और पूरे साल में? ज़्यादा से ज़्यादा एक हज़ार चालीस घंटे।", [3], 1.05), ("और हाँ... काम हमेशा कॉन्ट्रैक्ट पर!", [4], 1.0)]))
S.append(([T("Germany", F("Bold", 110), 400, YEL), R("Saal mein", 560, "140 full days"),
           R("ya", 690, "280 half days"), R("Lecture period", 820, "20 ghante/hafta"),
           R("Semester break", 980, "No weekly limit", hl=True),
           T("Half day = 4 ghante tak", F("Italic", 42), 1130, MUTED)],
          [("अब जर्मनी! ये सुनके तुम चौंक जाओगे...", [0], 1.1), ("साल में एक सौ चालीस पूरे दिन,", [1], 1.08), ("या फिर, दो सौ अस्सी आधे दिन!", [2, 5], 1.12),
           ("पढ़ाई चल रही है? तो हफ़्ते में बीस घंटे।", [3], 1.1), ("और छुट्टियों में? कोई वीकली लिमिट नहीं!", [4], 1.15)]))
S.append(([T("PRO TIP", F("Bold", 64), 440, YEL), C("University student jobs", "Germany: 140-day limit me count nahi", 580),
           C("Bina contract kaam = risk", "permit renew me problem ho sakti hai", 800),
           C("Rules badalte rehte hain", "apni university se confirm karo", 1020)],
          [("अब एक प्रो टिप, ध्यान से सुनो!", [0], 1.1), ("जर्मनी में, यूनिवर्सिटी की स्टूडेंट जॉब्स, इस लिमिट में गिनी ही नहीं जातीं!", [1], 1.08),
           ("और बिना कॉन्ट्रैक्ट के काम? बिल्कुल नहीं! परमिट रिन्यू में दिक्कत हो सकती है।", [2], 1.08),
           ("रूल्स बदलते रहते हैं, तो अपनी यूनिवर्सिटी से एक बार कन्फ़र्म ज़रूर करो।", [3], 1.05)]))
S.append(([T("Agla country kaunsa?", F("Bold", 76), 560), T("Comment karo", F("Bold", 116), 660, YEL),
           T("Official links: link in bio", F("Medium", 52), 880), {"kind": "pill", "text": "Follow: Europe Ka Student", "y": 1040}],
          [("तो बताओ, अगला कौन सा देश कम्पेयर करूँ?", [0], 1.12), ("कमेंट में लिखो!", [1], 1.2), ("ऑफ़िशियल लिंक्स बायो में हैं।", [2], 1.08),
           ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

make.SCENES = [{"dur": 4.0, "els": els} for els, _ in S]
for sc in make.SCENES:
    for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i

if sys.argv[1:] == ["preview"]:
    make.TOTAL = 20
    for i, sc in enumerate(make.SCENES):
        make.frame(sc, 3.9, 4 * i + 3.9).save(os.path.join(make.OUT, f"p4_{i}.jpg"), quality=85)
    sys.exit()

import make2_lib
make2_lib.build(make, [c for _, c in S], "Student work hours reel v2.mp4")
