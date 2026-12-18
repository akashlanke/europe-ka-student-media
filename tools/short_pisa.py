from reel_common import *
S = []
S.append(([T("Pisa: AI / Data MSc", F("Bold", 80), 500), T("1 Feb", F("Bold", 190), 600, YEL), T("non-EU deadline!", F("Bold", 72), 860)],
          [("पीसा, इंग्लिश में ए आई और डेटा मास्टर्स!", [0], 1.18), ("नॉन-ईयू लास्ट डेट, एक फ़रवरी!", [1, 2], 1.15)]))
S.append(([T("English-taught MSc", F("Bold", 78), 400), R("AI & Data Engineering", 560, check=True), R("Computer Science / Engg", 690, check=True),
           R("Cybersecurity", 820, check=True), R("Data Science & Business", 950, check=True)],
          [("इन कोर्सेज़ की डेडलाइन, एक फ़रवरी रात तक:", [0], 1.15), ("ए आई एंड डेटा इंजीनियरिंग, कंप्यूटर साइंस और इंजीनियरिंग,", [1, 2], 1.15),
           ("साइबर सिक्योरिटी, और डेटा साइंस!", [3, 4], 1.15)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "pisa-msc-english-2027")
