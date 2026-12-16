from reel_common import *
S = []
S.append(([T("Italy pahunch gaye?", F("Bold", 76), 520), T("8 din", F("Bold", 190), 630, YEL),
           T("ke andar ye zaroori!", F("Bold", 70), 880)],
          [("इटली पहुँचे? सिर्फ़ आठ दिन हैं!", [0, 1], 1.15), ("इसके अंदर ये काम ज़रूरी है!", [2], 1.15)]))
S.append(([T("Checklist", F("Bold", 100), 400, YEL), C("Permesso di soggiorno", "8 din ke andar, post office kit", 580),
           C("Codice fiscale", "bank, SIM, rent, sab mein", 800), C("SSN health", "students: €700 / calendar year", 1020)],
          [("पहला, परमेसो दी सोजोर्नो, आठ दिन के अंदर, पोस्ट ऑफ़िस से किट।", [0, 1], 1.1),
           ("दूसरा, कोदिचे फ़िस्काले, हर जगह काम आता है।", [2], 1.12),
           ("तीसरा, हेल्थ के लिए एस-एस-एन। स्टूडेंट्स के लिए सात सौ यूरो साल का।", [3], 1.1)]))
S.append(([T("Save karo + poori list", F("Bold", 68), 560), T("YouTube pe", F("Bold", 110), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("सेव करो! पूरी लिस्ट यूट्यूब पर, लिंक बायो में।", [0, 1, 2], 1.15)]))
run(S, "italy-first-week")
