import os, sys
import make
from make import F, WHITE, YEL, MUTED

T = lambda text, font, y, color=WHITE: {"text": text, "font": font, "y": y, "color": color}
C = lambda title, sub, y: {"kind": "card", "title": title, "sub": sub, "y": y}
R = lambda title, y, value=None, check=False, hl=False: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl}

S = []
S.append(([T("Italy mein FREE paisa?", F("Bold", 76), 540), T("€7,000", F("Bold", 180), 650, YEL),
           T("tak har saal", F("Bold", 76), 880), T("DSU scholarship · non-EU bhi", F("Italic", 52), 1000, MUTED)],
          [("इटली में पढ़ाई... और ऊपर से पैसे भी?", [0], 1.12), ("हाँ भाई! कुछ रीजन्स में सात हज़ार यूरो तक, हर साल!", [1, 2], 1.18),
           ("और ये नॉन-ईयू स्टूडेंट्स को भी मिलता है।", [3], 1.05)]))
S.append(([T("DSU kya hai?", F("Bold", 96), 420), C("Regional scholarship", "har region ki apni agency (ER.GO, DiSCo...)", 600),
           C("Family income pe based", "jitni kam income, utna zyada support", 820), C("Non-EU bhi eligible", "India, Pakistan, Bangladesh, Nepal", 1040)],
          [("डीएसयू है क्या?", [0], 1.15), ("ये रीजनल स्कॉलरशिप है, हर रीजन की अपनी एजेंसी।", [1], 1.08),
           ("और ये फ़ैमिली इनकम पर बेस्ड है। जितनी कम इनकम, उतना ज़्यादा सपोर्ट!", [2], 1.1), ("सबसे अच्छी बात? नॉन-ईयू स्टूडेंट्स भी अप्लाई कर सकते हैं!", [3], 1.12)]))
S.append(([T("Kya milta hai?", F("Bold", 96), 400), R("Cash (fuori sede)", 560, "~€7,000/yr tak"),
           R("University fees", 690, "Waiver"), R("Mensa meals", 820, None, True), R("Housing", 950, "kuch regions"),
           T("Amount region + income pe depend (2026/27)", F("Italic", 38), 1100, MUTED)],
          [("मिलता क्या है?", [0], 1.15), ("बाहर से आए स्टूडेंट्स को, सात हज़ार यूरो तक कैश।", [1], 1.08),
           ("यूनिवर्सिटी फ़ीस माफ़!", [2], 1.15), ("मेन्सा में खाना,", [3], 1.1), ("और कुछ रीजन्स में तो रहने की जगह भी!", [4, 5], 1.12)]))
S.append(([T("Documents (non-EU)", F("Bold", 80), 400), R("Family certificate", 560, check=True),
           R("Last year income proof", 690, check=True), R("Property + savings details", 820, check=True),
           R("Translated + legalised", 950, check=True), T("Italian embassy ya apostille se", F("Italic", 42), 1100, MUTED)],
          [("अब डॉक्यूमेंट्स, ध्यान से सुनो!", [0], 1.1), ("फ़ैमिली सर्टिफ़िकेट,", [1], 1.08), ("पिछले साल की इनकम का प्रूफ़,", [2], 1.08),
           ("प्रॉपर्टी और सेविंग्स की डिटेल्स,", [3], 1.08), ("और सब कुछ ट्रांसलेटेड और लीगलाइज़्ड होना चाहिए।", [4, 5], 1.05)]))
S.append(([T("PRO TIP", F("Bold", 64), 440, YEL), C("Har region ki deadline alag", "ER.GO (Parma) 2026/27: 4 Nov tak thi", 580),
           C("Documents abhi se banao", "legalisation mein hafte-mahine lagte hain", 800),
           C("Apni university ka bando padho", "wahi final rules hain", 1020)],
          [("प्रो टिप!", [0], 1.15), ("हर रीजन की डेडलाइन अलग होती है। पार्मा में पिछली बार चार नवंबर तक थी।", [1], 1.05),
           ("डॉक्यूमेंट्स अभी से बनाओ, लीगलाइज़ेशन में टाइम लगता है।", [2], 1.08),
           ("और अपनी यूनिवर्सिटी का बांदो ज़रूर पढ़ो, वही फ़ाइनल रूल्स हैं।", [3], 1.05)]))
S.append(([T("Apna region check karo", F("Bold", 70), 560), T("Link in bio", F("Bold", 120), 660, YEL),
           T("Save karo · Share karo", F("Medium", 56), 880), {"kind": "pill", "text": "Follow: Europe Ka Student", "y": 1040}],
          [("तो अपना रीजन चेक करो!", [0], 1.15), ("लिंक बायो में है।", [1], 1.12), ("सेव करो, और दोस्त को भेजो,", [2], 1.12),
           ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

make.SCENES = [{"dur": 4.0, "els": els} for els, _ in S]
for sc in make.SCENES:
    for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i

if sys.argv[1:] == ["preview"]:
    make.TOTAL = 20
    for i, sc in enumerate(make.SCENES):
        make.frame(sc, 3.9, 4 * i + 3.9).save(os.path.join(make.OUT, f"p5_{i}.jpg"), quality=85)
    sys.exit()

import make2_lib
make2_lib.build(make, [c for _, c in S], "DSU scholarship reel.mp4")
