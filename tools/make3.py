import os, sys, subprocess, numpy as np, soundfile as sf
import make
from make import F, WHITE, YEL, MUTED

T = lambda text, font, y, color=WHITE: {"text": text, "font": font, "y": y, "color": color}
C = lambda title, sub, y: {"kind": "card", "title": title, "sub": sub, "y": y}
R = lambda title, y, value=None, check=False, hl=False: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl}

S = []  # (elements, chunks)
S.append(([T("Master's in Europe", F("Medium", 66), 560), T("Tuition: €0", F("Bold", 150), 660, YEL),
           T("+ €1,400 har mahine", F("Bold", 80), 880), T("Erasmus Mundus", F("Italic", 60), 1010, MUTED)],
          [("यूरोप में मास्टर्स,", [0]), ("ट्यूशन फ़ीस ज़ीरो,", [1]), ("और ऊपर से हर महीने चौदह सौ यूरो।", [2]), ("ये है इरास्मस मुंडस।", [3])]))
S.append(([T("Ye hai kya?", F("Bold", 96), 420), C("EU ki scholarship", "EU ka paisa, 180+ programmes", 620),
           C("12 - 24 months", "full-time Master's programme", 840), C("Min. 2 countries", "ek degree, alag-alag desh", 1060)],
          [("ये है क्या?", [0]), ("यूरोपियन यूनियन की स्कॉलरशिप, एक सौ अस्सी से ज़्यादा प्रोग्राम्स में।", [1]),
           ("प्रोग्राम बारह से चौबीस महीने का होता है।", [2]), ("और पढ़ाई कम से कम दो देशों में होती है।", [3])]))
S.append(([T("Paisa kitna?", F("Bold", 96), 400), T("€1,400 × 24 = €33,600", F("Bold", 70), 560, YEL),
           R("Tuition + fees", 720, "Free", True), R("Health insurance", 860, "Covered", True),
           T("Travel, visa, rent, khana:", F("Medium", 52), 1030), T("sab isi €1,400 se", F("Bold", 64), 1100, YEL)],
          [("पैसा कितना?", [0]), ("चौबीस महीने के प्रोग्राम में, कुल तैंतीस हज़ार छह सौ यूरो।", [1]), ("ट्यूशन फ़ीस नहीं लगती,", [2]),
           ("और इंश्योरेंस भी कवर होता है।", [3]), ("लेकिन ध्यान रखो, ट्रैवल, वीज़ा, किराया और खाना,", [4]), ("सब इसी चौदह सौ में से।", [5])]))
S.append(([T("Ek mahine ka example", F("Bold", 76), 400), T("(city pe depend karta hai)", F("Italic", 44), 500, MUTED),
           R("Rent", 600, "€450"), R("Khana", 730, "€250"), R("Transport + phone", 860, "€60"), R("Baaki kharche", 990, "€140"),
           R("Bachat", 1150, "~€500", hl=True)],
          [("एक महीने का उदाहरण लेते हैं।", [0, 1]), ("किराया साढ़े चार सौ यूरो,", [2]), ("खाना ढाई सौ,", [3]),
           ("ट्रांसपोर्ट और फ़ोन साठ,", [4]), ("बाकी खर्चे एक सौ चालीस।", [5]),
           ("तब भी हर महीने करीब पाँच सौ यूरो बच सकते हैं। पर ये शहर पर निर्भर है।", [6])]))
S.append(([T("Kaun apply kar sakta hai?", F("Bold", 66), 420), C("Bachelor's degree", "final year wale bhi apply kar sakte hain", 600),
           C("Koi bhi nationality", "India, Pakistan, Bangladesh, Nepal, sab", 820), C("2 naye desh", "jo aapke residence country se alag ho", 1040)],
          [("कौन अप्लाई कर सकता है?", [0]), ("बैचलर्स डिग्री चाहिए, फ़ाइनल ईयर वाले भी अप्लाई कर सकते हैं।", [1]),
           ("किसी भी देश का स्टूडेंट।", [2]), ("और पढ़ाई ऐसे दो देशों में, जो आपके रहने वाले देश से अलग हों।", [3])]))
S.append(([T("Documents checklist", F("Bold", 80), 400), R("CV", 560, check=True), R("Motivation letter", 690, check=True),
           R("2 recommendation letters", 820, check=True), R("Transcripts + degree", 950, check=True),
           R("English proof (IELTS ~6.5)", 1080, check=True), R("Passport", 1210, check=True),
           T("Har programme ki list thodi alag hoti hai", F("Italic", 40), 1350, MUTED)],
          [("डॉक्यूमेंट्स की लिस्ट।", [0]), ("सीवी, और मोटिवेशन लेटर।", [1, 2]), ("दो रिकमेंडेशन लेटर।", [3]), ("मार्कशीट और डिग्री।", [4]),
           ("इंग्लिश प्रूफ़, आमतौर पर आईईएलटीएस साढ़े छह के आसपास।", [5]),
           ("और पासपोर्ट। हर प्रोग्राम की लिस्ट थोड़ी अलग होती है।", [6, 7])]))
S.append(([T("PRO TIP", F("Bold", 60), 470, YEL), T("Ek nationality: max 10%", F("Bold", 76), 560),
           T("scholarships har programme me", F("Medium", 52), 680, MUTED),
           C("2-3 jagah apply karo", "alag programmes = zyada chance", 860), C("Deadline: Oct - Jan", "2027 intake ke liye abhi chal rahi hai", 1080)],
          [("एक प्रो टिप।", [0]), ("हर प्रोग्राम में, एक ही देश के स्टूडेंट्स को दस प्रतिशत से ज़्यादा स्कॉलरशिप नहीं मिलती।", [1, 2]),
           ("इसलिए दो-तीन प्रोग्राम्स में अप्लाई करो।", [3]), ("और डेडलाइन ज़्यादातर अक्टूबर से जनवरी के बीच होती है।", [4])]))
S.append(([T("Poori guide + programme list", F("Bold", 58), 560), T("Link in bio", F("Bold", 120), 650, YEL),
           T("Save karo  ·  Share karo", F("Medium", 58), 880), {"kind": "pill", "text": "Follow: Europe Ka Student", "y": 1040}],
          [("पूरी गाइड और प्रोग्राम लिस्ट के लिए,", [0]), ("बायो में लिंक देखो।", [1]), ("सेव करो, दोस्त को भेजो,", [2]),
           ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3])]))

make.SCENES = [{"dur": 4.0, "els": els} for els, _ in S]
for sc in make.SCENES:
    for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i

if sys.argv[1:] == ["preview"]:
    make.TOTAL = 32
    for i, sc in enumerate(make.SCENES):
        make.frame(sc, 3.6, 4 * i + 3.6).save(os.path.join(make.OUT, f"p3_{i}.jpg"), quality=85)
    sys.exit()

import make2_lib
make2_lib.build(make, [c for _, c in S], "Erasmus Mundus Reel v3 new theme.mp4")
