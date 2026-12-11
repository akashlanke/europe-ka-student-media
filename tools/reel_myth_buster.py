# Myth buster: Europe me Master's sirf ameeron ke liye?
# Sources (checked 11 Dec 2026): daad.de (finances), mwk.baden-wuerttemberg.de (EUR 1,500/semester),
# tum.de (fees), polimi.it (2026/27 fees: EUR 157.04 - 3,943.04), INL note (Italy 20h/week), EACEA (Erasmus Mundus).
from reel_common import *

S = []
S.append(([T("Europe me Master's =", F("Bold", 76), 520), T("₹30-40 lakh?", F("Bold", 140), 630, YEL),
           T("Ye MYTH hai!", F("Bold", 80), 880), T("Public universities ka sach", F("Italic", 52), 1000, MUTED)],
          [("यूरोप में मास्टर्स, मतलब तीस-चालीस लाख रुपये?", [0, 1], 1.1),
           ("बिल्कुल ग़लत भाई! ये एक मिथ है!", [2], 1.18), ("आज पब्लिक यूनिवर्सिटीज़ का सच सुनो।", [3], 1.08)]))
S.append(([T("Germany", F("Bold", 110), 400, YEL), R("Tuition (most public unis)", 560, "€0"),
           R("Semester contribution", 690, "€70-430"), R("Baden-Württ.", 820, "€1,500/sem", hl=True),
           T("Non-EU ke liye · TUM jaisi kuch unis bhi fees leti hain", F("Italic", 36), 960, MUTED)],
          [("पहले जर्मनी! ज़्यादातर पब्लिक यूनिवर्सिटीज़ में, ट्यूशन फ़ीस, ज़ीरो!", [0, 1], 1.1),
           ("बस हर सेमेस्टर एक छोटा सा कॉन्ट्रिब्यूशन, सत्तर से चार सौ तीस यूरो।", [2], 1.05),
           ("लेकिन ध्यान दो! बाडेन-वुर्टेमबर्ग में नॉन-ईयू स्टूडेंट्स से, पंद्रह सौ यूरो हर सेमेस्टर।", [3], 1.02),
           ("और टी-यू-एम जैसी कुछ यूनिवर्सिटीज़ भी फ़ीस लेती हैं।", [4], 1.05)]))
S.append(([T("Italy", F("Bold", 110), 400, YEL), R("Fees family income pe", 560, check=True),
           R("PoliMi minimum", 690, "€157/saal"), R("PoliMi maximum", 820, "€3,943/saal", hl=True),
           T("Master's 2026/27 · foreign-degree non-EU = max", F("Italic", 34), 960, MUTED)],
          [("अब इटली! यहाँ फ़ीस फ़ैमिली इनकम पर डिपेंड करती है।", [0, 1], 1.08),
           ("पोलिमी जैसी बड़ी यूनिवर्सिटी में भी, मिनिमम, एक सौ सत्तावन यूरो साल का।", [2], 1.05),
           ("और मैक्सिमम? लगभग उनतालीस सौ यूरो साल का!", [3], 1.12),
           ("हाँ, विदेशी डिग्री वाले नॉन-ईयू स्टूडेंट्स आमतौर पर मैक्सिमम देते हैं, अगर स्कॉलरशिप नहीं है।", [4], 1.0)]))
S.append(([T("Aur upar se...", F("Bold", 80), 440, YEL), C("Erasmus Mundus", "€1,400/month + tuition free", 580),
           C("Italy DSU scholarship", "income-based, non-EU bhi eligible", 800),
           C("Part-time kaam", "Italy: 20 ghante/hafta tak legal", 1020)],
          [("और ऊपर से...", [0], 1.15), ("इरैस्मस मुंडस, हर महीने चौदह सौ यूरो, और ट्यूशन फ़्री!", [1], 1.08),
           ("इटली की डीएसयू स्कॉलरशिप, नॉन-ईयू स्टूडेंट्स के लिए भी!", [2], 1.08),
           ("और पढ़ाई के साथ, हफ़्ते में बीस घंटे तक लीगल काम।", [3], 1.05)]))
S.append(([T("Sapna mehenga nahi,", F("Bold", 76), 560), T("Planning chahiye", F("Bold", 100), 660, YEL),
           T("Save karo · dost ko bhejo", F("Medium", 52), 880), P("Follow: Europe Ka Student", 1040)],
          [("तो यूरोप का सपना महंगा नहीं है, बस सही प्लानिंग चाहिए!", [0, 1], 1.1),
           ("सेव करो, और उस दोस्त को भेजो जो अब्रॉड जाना चाहता है।", [2], 1.08),
           ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

run(S, "europe-myth-buster")
