from reel_common import *
S = []
S.append(([T("Germany student visa?", F("Bold", 76), 520), T("€11,904", F("Bold", 180), 630, YEL),
           T("bank me dikhana padega!", F("Bold", 70), 880)],
          [("ग्यारह हज़ार नौ सौ चार यूरो!", [0, 1], 1.15), ("जर्मनी के स्टूडेंट वीज़ा के लिए, ये बैंक में दिखाने पड़ेंगे!", [2], 1.12)]))
S.append(([T("Blocked account", F("Bold", 84), 400), R("Har mahine max", 560, "€992"),
           R("x 12 mahine", 690, "x 12"), R("Total", 820, "€11,904", hl=True)],
          [("इसे कहते हैं ब्लॉक्ड अकाउंट।", [0], 1.15), ("जर्मनी में हर महीने, मैक्सिमम नौ सौ बानवे यूरो निकलते हैं,", [1], 1.12),
           ("बारह महीने, यानी टोटल ग्यारह हज़ार नौ सौ चार!", [2, 3], 1.12)]))
S.append(([T("Poori guide YouTube pe", F("Bold", 70), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरी गाइड यूट्यूब पर है, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "germany-blocked-account")
