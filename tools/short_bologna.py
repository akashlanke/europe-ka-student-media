from reel_common import *
S = []
S.append(([T("Bologna Engg + AI master's", F("Bold", 66), 500), T("12 Jan", F("Bold", 190), 600, YEL), T("non-EU deadline, 1 PM!", F("Bold", 66), 860)],
          [("बोलोन्या, इंजीनियरिंग और ए आई मास्टर्स!", [0], 1.18), ("नॉन-ईयू की लास्ट डेट, बारह जनवरी!", [1, 2], 1.15)]))
S.append(([T("Intake 1: 8 courses", F("Bold", 76), 400), R("AI, Automation, Civil...", 560, check=True), R("Non-EU only (AI: sab)", 690, check=True),
           R("Result: 9 Feb tak", 820, check=True), R("Apply: Studenti Online", 950, hl=True)],
          [("इनटेक वन: ए आई, ऑटोमेशन, सिविल, आठ कोर्स।", [0, 1], 1.15), ("नॉन-ईयू के लिए, ए आई में सब के लिए।", [2], 1.15),
           ("रिज़ल्ट, नौ फ़रवरी तक।", [3], 1.15), ("अप्लाई, स्तुदेंती ऑनलाइन पर!", [4], 1.15)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "bologna-ai-masters-2027")
