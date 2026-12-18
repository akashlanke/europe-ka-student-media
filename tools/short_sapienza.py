from reel_common import *
S = []
S.append(([T("Sapienza Rome 2027", F("Bold", 80), 500), T("€30", F("Bold", 200), 600, YEL), T("mein apply, form OPEN!", F("Bold", 68), 860)],
          [("सपिएन्ज़ा रोम, एडमिशन दो हज़ार सत्ताईस, फ़ॉर्म खुल गया!", [0, 2], 1.15), ("सिर्फ़ तीस यूरो में अप्लाई!", [1], 1.15)]))
S.append(([T("MoveIn pre-selection", F("Bold", 76), 400), R("Opened", 560, "15 Dec"), R("Non-EU (visa) deadline", 690, "30 Apr"),
           R("Max applications", 820, "2", hl=True)],
          [("प्लेटफ़ॉर्म का नाम है, मूव-इन।", [0], 1.12), ("पंद्रह दिसंबर से खुला है,", [1], 1.12),
           ("नॉन-ईयू वीज़ा स्टूडेंट्स के लिए लास्ट डेट, तीस अप्रैल।", [2], 1.12), ("और मैक्सिमम दो अप्लिकेशन, तो कोर्स सोच-समझ के चुनो!", [3], 1.12)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "sapienza-admission-2027")
