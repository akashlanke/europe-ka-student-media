from reel_common import *
S = []
S.append(([T("Bologna AI master's", F("Bold", 80), 500), T("12 Jan", F("Bold", 190), 600, YEL), T("non-EU deadline, 1 PM!", F("Bold", 66), 860)],
          [("बोलोन्या, ए आई और इंजीनियरिंग मास्टर्स!", [0], 1.18), ("नॉन-ईयू की लास्ट डेट, बारह जनवरी!", [1, 2], 1.15)]))
S.append(([T("Intake 1: non-EU ke liye", F("Bold", 70), 400), R("AI (EU + non-EU dono)", 560, check=True), R("Automation, Civil", 690, check=True),
           R("Electrical, Electronics +3", 820, check=True), R("Apply: Studenti Online", 950, hl=True)],
          [("इनटेक वन, नॉन-ईयू के लिए।", [0], 1.15), ("ए आई,", [1], 1.15),
           ("ऑटोमेशन, सिविल, इलेक्ट्रिकल, इलेक्ट्रॉनिक्स और बाकी।", [2, 3], 1.15), ("अप्लाई, स्तुदेंती ऑनलाइन पर।", [4], 1.15)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "bologna-ai-masters-2027")
