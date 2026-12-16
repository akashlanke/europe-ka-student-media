from reel_common import *
S = []
S.append(([T("Italy admission mil gaya?", F("Bold", 70), 520), T("NO VISA?!", F("Bold", 160), 640, YEL),
           T("agar ye step miss kiya", F("Bold", 66), 880)],
          [("इटली में एडमिशन मिल गया, फिर भी वीज़ा नहीं?", [0, 1], 1.15), ("अगर ये एक स्टेप मिस किया, तो!", [2], 1.15)]))
S.append(([T("Universitaly", F("Bold", 110), 400, YEL), C("Admission letter ke baad", "Universitaly pe pre-enrolment", 580),
           C("Uni validate karti hai", "file embassy ko jaati hai", 800), C("Tabhi milega visa", "Type D study visa", 1020)],
          [("उस स्टेप का नाम है, यूनिवर्सिटाली!", [0], 1.12), ("एडमिशन लेटर के बाद, यूनिवर्सिटाली पर प्री-एनरोलमेंट करो।", [1], 1.1),
           ("यूनिवर्सिटी वैलिडेट करेगी, और फ़ाइल एम्बेसी को जाएगी,", [2], 1.12), ("तभी मिलेगा टाइप डी स्टडी वीज़ा!", [3], 1.12)]))
S.append(([T("Poore 6 steps YouTube pe", F("Bold", 68), 560), T("Link bio mein", F("Bold", 100), 660, YEL), P("Follow: Europe Ka Student", 880)],
          [("पूरे छह स्टेप्स यूट्यूब पर, लिंक बायो में। और फ़ॉलो करो!", [0, 1, 2], 1.15)]))
run(S, "universitaly-steps")
