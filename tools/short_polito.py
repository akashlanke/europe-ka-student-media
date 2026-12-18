from reel_common import *
S = []
S.append(([T("PoliTo admission 2027", F("Bold", 78), 500), T("OPEN!", F("Bold", 190), 600, YEL), T("Deadline: 28 Jan, 2 PM", F("Bold", 64), 860)],
          [("पोलीटो एडमिशन दो हज़ार सत्ताईस, खुल गया!", [0, 1], 1.18), ("लास्ट डेट, अट्ठाईस जनवरी!", [2], 1.15)]))
S.append(([T("Dhyaan do!", F("Bold", 90), 400), R("Application fee", 560, "€50"), R("Result", 690, "7 April"), R("Saal mein sirf 1 call!", 820, hl=True)],
          [("ध्यान दो!", [0], 1.15), ("फ़ीस पचास यूरो,", [1], 1.12), ("रिज़ल्ट सात अप्रैल को।", [2], 1.12),
           ("और साल में सिर्फ़ एक कॉल, रिजेक्ट हुए तो दूसरा चांस नहीं!", [3], 1.15)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "politecnico-torino-2027")
