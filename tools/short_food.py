from reel_common import *
S = []
S.append(([T("Roz €10 ka bahar khana?", F("Bold", 70), 500), T("€300", F("Bold", 200), 600, YEL), T("har mahine gaya!", F("Bold", 72), 860)],
          [("रोज़ दस यूरो का बाहर का खाना?", [0], 1.15), ("महीने के तीन सौ यूरो गए!", [1, 2], 1.15)]))
S.append(([T("Sasta khana: 4 tarike", F("Bold", 80), 400), R("Uni mensa: student price", 560, check=True), R("Lidl / Eurospin shopping", 690, check=True),
           R("Indian store: dal, masala", 820, check=True), R("Sunday batch cooking", 950, hl=True)],
          [("सस्ता खाना: यूनिवर्सिटी की मेंसा, स्टूडेंट प्राइस पर।", [0, 1], 1.15),
           ("लिडल, यूरोस्पिन जैसे स्टोर।", [2], 1.15), ("इंडियन स्टोर से दाल, मसाला।", [3], 1.15),
           ("और संडे को हफ़्ते भर का खाना बना लो!", [4], 1.15)]))
S.append(([T("Kharche ki guide YouTube pe", F("Bold", 64), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("खर्चे की पूरी गाइड यूट्यूब पर, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "europe-student-food-budget")
