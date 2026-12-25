from reel_common import *
S = []
S.append(([T("Bologna AI master's", F("Bold", 80), 500), T("12 Jan", F("Bold", 190), 600, YEL), T("non-EU deadline, 1 PM!", F("Bold", 66), 860)],
          [("बोलोन्या, आर्टिफ़िशियल इंटेलिजेंस मास्टर्स!", [0], 1.18), ("नॉन-ईयू की लास्ट डेट, बारह जनवरी!", [1, 2], 1.15)]))
S.append(([T("Intake 1: AI master's", F("Bold", 70), 400), R("Open: 26 Nov - 12 Jan, 1 PM", 560, check=True), R("Non-EU ke liye intake", 690, check=True),
           R("Result: 9 Feb tak", 820, check=True), R("Apply: Studenti Online", 950, hl=True)],
          [("इनटेक वन, सिर्फ़ ए आई मास्टर्स के लिए।", [0], 1.15), ("बारह जनवरी, दोपहर एक बजे तक।", [1], 1.15),
           ("नॉन-ईयू स्टूडेंट्स के लिए। रिज़ल्ट, नौ फ़रवरी तक।", [2, 3], 1.15), ("अप्लाई, स्तुदेंती ऑनलाइन पर।", [4], 1.15)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "bologna-ai-masters-2027")
