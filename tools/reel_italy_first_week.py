# Italy arrival: first-week checklist.
# Sources (checked 11 Dec 2026): polimi.it residence permit page (kit at post offices with 'Sportello Amico'),
# unimi.it residency documents (permesso within 8 days of entering Italy; SSN voluntary registration EUR 700 per calendar year),
# Italian consulate page on codice fiscale (can be issued by a consulate abroad; Questura issues it with the permit application).
from reel_common import *

S = []
S.append(([T("Italy land kiya?", F("Bold", 80), 520), T("8 din", F("Bold", 190), 630, YEL),
           T("ke andar ye zaroori!", F("Bold", 70), 880), T("Pehle hafte ki checklist", F("Italic", 52), 1000, MUTED)],
          [("इटली पहुँच गए? बधाई हो!", [0], 1.15), ("लेकिन रुको! आठ दिन के अंदर एक काम ज़रूरी है!", [1, 2], 1.1),
           ("ये रही पहले हफ़्ते की चेकलिस्ट।", [3], 1.08)]))
S.append(([T("Sabse pehle", F("Bold", 90), 400), C("Permesso di soggiorno", "8 din ke andar apply karo", 560, "1"),
           C("Post office ka kit", "'Sportello Amico' wale office me", 780, "2"),
           C("Codice fiscale", "Questura / Agenzia Entrate", 1000, "3")],
          [("सबसे पहले, परमेसो दी सोजोर्नो, यानी रेज़िडेंस परमिट। आठ दिन के अंदर अप्लाई करो!", [0, 1], 1.05),
           ("इसका किट मिलता है पोस्ट ऑफ़िस में, जहाँ स्पोर्टेल्लो आमीको लिखा हो।", [2], 1.05),
           ("फिर कोदिचे फ़िस्काले, ये इटली का टैक्स कोड है, हर जगह काम आता है!", [3], 1.05)]))
S.append(([T("Phir ye bhi", F("Bold", 90), 400), R("Local SIM card", 560, check=True),
           R("Bank account", 690, check=True), R("University enrolment", 820, check=True),
           R("SSN (health)", 950, "€700/saal")],
          [("फिर ये भी, लोकल सिम कार्ड,", [0, 1], 1.1), ("बैंक अकाउंट,", [2], 1.1), ("यूनिवर्सिटी एनरोलमेंट,", [3], 1.1),
           ("और हेल्थ के लिए, एस-एस-एन रजिस्ट्रेशन। स्टूडेंट्स के लिए सात सौ यूरो, एक कैलेंडर ईयर के लिए।", [4], 1.02)]))
S.append(([T("PRO TIP", F("Bold", 64), 440, YEL), C("Codice fiscale India me hi", "Italian consulate se bhi mil sakta hai", 580),
           C("Codice fiscale kyun?", "bank account + contracts ke liye zaroori", 800),
           C("Uni ka international office", "pehle hafte zaroor milo", 1020)],
          [("प्रो टिप! कोदिचे फ़िस्काले, इंडिया में ही इटैलियन कॉन्सुलेट से भी मिल सकता है।", [0, 1], 1.05),
           ("ये बैंक अकाउंट और कॉन्ट्रैक्ट्स के लिए चाहिए होता है।", [2], 1.05),
           ("और पहले हफ़्ते, अपनी यूनिवर्सिटी के इंटरनेशनल ऑफ़िस से ज़रूर मिलो!", [3], 1.05)]))
S.append(([T("Ye checklist", F("Bold", 80), 560), T("Save karo", F("Bold", 120), 660, YEL),
           T("Italy aate hi kaam aayegi", F("Medium", 52), 880), P("Follow: Europe Ka Student", 1040)],
          [("तो ये चेकलिस्ट,", [0], 1.12), ("अभी सेव करो!", [1], 1.2), ("इटली आते ही काम आएगी।", [2], 1.1),
           ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

run(S, "italy-first-week")
