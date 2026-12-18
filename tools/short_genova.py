from reel_common import *
S = []
S.append(([T("UniGe Genova 2027", F("Bold", 80), 500), T("OPEN!", F("Bold", 190), 600, YEL), T("sirf €30 mein apply", F("Bold", 70), 860)],
          [("जेनोवा यूनिवर्सिटी, एडमिशन दो हज़ार सत्ताईस, खुल गया!", [0, 1], 1.15), ("अप्लिकेशन फ़ीस, सिर्फ़ तीस यूरो!", [2], 1.15)]))
S.append(([T("UniGeApply pre-selection", F("Bold", 70), 400), R("Opened", 560, "14 Dec"), R("Fee", 690, "€30"), R("Max applications", 820, "2"),
           R("Deadline course-wise check!", 950, hl=True)],
          [("यूनीजे अप्लाई, चौदह दिसंबर से खुला।", [0, 1], 1.15), ("फ़ीस तीस यूरो, मैक्सिमम दो अप्लिकेशन।", [2, 3], 1.15),
           ("डेडलाइन कोर्स के हिसाब से, जल्दी चेक करो!", [4], 1.15)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "genova-unigeapply-2027")
