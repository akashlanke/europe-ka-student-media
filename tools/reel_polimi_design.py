# Alert reel: Politecnico di Milano Architecture & Design MSc 2027/28, deadline 28 Jan 2027.
# Source (checked 11 Dec 2026): polimi.it > admission to Laurea Magistrale > foreign qualification > deadlines
from reel_common import *

S = []
S.append(([T("DEADLINE ALERT", F("Bold", 80), 520, YEL), T("28 Jan", F("Bold", 190), 630),
           T("Politecnico di Milano", F("Bold", 70), 880), T("Architecture & Design MSc · 2027/28", F("Italic", 48), 990, MUTED)],
          [("अलर्ट! डिज़ाइन या आर्किटेक्चर में मास्टर्स का सपना है?", [0], 1.12),
           ("तो ये डेट अभी नोट करो, अट्ठाईस जनवरी!", [1], 1.15),
           ("पोलितेक्निको दी मिलानो, इटली।", [2], 1.05), ("आर्किटेक्चर और डिज़ाइन मास्टर्स, दो हज़ार सत्ताईस के लिए।", [3], 1.05)]))
S.append(([T("Kya chal raha hai?", F("Bold", 90), 400), R("Window", 560, "1 Oct - 28 Jan"),
           R("Last time (Italy)", 690, "11:59 PM CET"), R("India time", 820, "29 Jan, 4:29 AM", hl=True),
           R("Result", 950, "May 2027 end tak")],
          [("तो चल क्या रहा है?", [0], 1.15), ("एप्लिकेशन एक अक्टूबर से खुली है, और अट्ठाईस जनवरी को बंद!", [1], 1.08),
           ("इटली टाइम से रात ग्यारह बजकर उनसठ मिनट तक।", [2], 1.02),
           ("मतलब इंडिया में, उनतीस जनवरी, सुबह चार बजकर उनतीस मिनट।", [3], 1.0),
           ("और रिज़ल्ट? मई दो हज़ार सत्ताईस के एंड तक।", [4], 1.08)]))
S.append(([T("Fees kitni?", F("Bold", 96), 400), R("Application fee", 560, "€150"),
           R("Early bird €50", 690, "1 Dec: khatam"), R("Refund", 820, "Nahi milega"),
           R("Apply: PoliMi Online Services", 950, check=True)],
          [("अब फ़ीस कितनी है?", [0], 1.15), ("एप्लिकेशन फ़ीस, एक सौ पचास यूरो।", [1], 1.05),
           ("पचास यूरो वाली अर्ली बर्ड, एक दिसंबर को ख़त्म हो गई।", [2], 1.05),
           ("और ध्यान रखो, ये फ़ीस वापस नहीं मिलती!", [3], 1.0),
           ("अप्लाई करना है, पोलिमी के ऑनलाइन सर्विसेज़ पोर्टल पर।", [4], 1.05)]))
S.append(([T("PRO TIP", F("Bold", 64), 440, YEL), C("Engineering ki call alag", "2nd call: 12 Jan - 25 Feb 2027", 580),
           C("Architectural Engineering?", "woh Engineering call me aata hai", 800),
           C("Last din ka wait mat karo", "portfolio + documents abhi ready karo", 1020)],
          [("अब प्रो टिप, ध्यान से सुनो!", [0], 1.1),
           ("इंजीनियरिंग वालों की कॉल अलग है, सेकंड कॉल बारह जनवरी से पच्चीस फ़रवरी तक।", [1], 1.05),
           ("आर्किटेक्चरल इंजीनियरिंग? वो इंजीनियरिंग वाली कॉल में आता है!", [2], 1.08),
           ("और आख़िरी दिन का वेट मत करो। पोर्टफ़ोलियो और डॉक्यूमेंट्स, अभी से तैयार करो!", [3], 1.05)]))
S.append(([T("Kis dost ko bhejoge?", F("Bold", 76), 560), T("Share karo", F("Bold", 116), 660, YEL),
           T("Official link: link in bio", F("Medium", 52), 880), P("Follow: Europe Ka Student", 1040)],
          [("तो, किस दोस्त को डिज़ाइन में मास्टर्स करना है?", [0], 1.12), ("उसे अभी शेयर करो!", [1], 1.2),
           ("ऑफ़िशियल लिंक बायो में है।", [2], 1.08), ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

run(S, "polimi-design-alert")
