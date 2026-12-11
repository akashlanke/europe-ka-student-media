# Germany blocked account for the student visa.
# Source (checked 11 Dec 2026): German Missions in India, india.diplo.de/in-en/service/2756350 (page dated 16.02.2026):
# EUR 11,904 for the first year, max EUR 992 per month. EUR/INR ~98.4 (wise.com mid-market, 11 Dec 2026).
from reel_common import *

S = []
S.append(([T("Germany student visa?", F("Bold", 76), 520), T("€11,904", F("Bold", 180), 630, YEL),
           T("bank me dikhana padega", F("Bold", 70), 880), T("Blocked account · 2026", F("Italic", 52), 1000, MUTED)],
          [("जर्मनी में पढ़ना है? तो ये नंबर याद कर लो!", [0], 1.12),
           ("ग्यारह हज़ार नौ सौ चार यूरो!", [1], 1.1), ("ये तुम्हें बैंक में दिखाने पड़ेंगे, वीज़ा के लिए।", [2], 1.05),
           ("इसे कहते हैं, ब्लॉक्ड अकाउंट।", [3], 1.08)]))
S.append(([T("Blocked account kya?", F("Bold", 84), 400), C("Paisa block hota hai", "pehle saal ka kharcha, ek saath", 560),
           C("Har mahine release", "max €992 per month nikal sakte ho", 780),
           C("Visa file ka proof", "ki tum khud ka kharcha utha sakte ho", 1000)],
          [("ब्लॉक्ड अकाउंट है क्या?", [0], 1.15), ("पहले साल का पूरा ख़र्चा, एक साथ अकाउंट में ब्लॉक होता है।", [1], 1.05),
           ("फिर जर्मनी में, हर महीने, ज़्यादा से ज़्यादा नौ सौ बानवे यूरो निकाल सकते हो।", [2], 1.05),
           ("ये वीज़ा फ़ाइल में प्रूफ़ है, कि तुम अपना ख़र्चा ख़ुद उठा सकते हो।", [3], 1.05)]))
S.append(([T("Hisaab simple hai", F("Bold", 84), 400), R("Har mahine", 560, "€992"),
           R("x 12 mahine", 690, "x 12"), R("Total", 820, "€11,904", hl=True),
           T("≈ ₹11.7 lakh (aaj ke rate pe)", F("Italic", 46), 980, MUTED)],
          [("हिसाब सिंपल है!", [0], 1.15), ("नौ सौ बानवे यूरो हर महीने,", [1], 1.08), ("बारह महीने,", [2], 1.1),
           ("टोटल, ग्यारह हज़ार नौ सौ चार यूरो।", [3], 1.05), ("आज के रेट पर, लगभग ग्यारह दशमलव सात लाख रुपये!", [4], 1.05)]))
S.append(([T("PRO TIP", F("Bold", 64), 440, YEL), C("Amount badal sakta hai", "apply se pehle official page check", 580),
           C("Pehle se plan karo", "family ke saath paise ka plan", 800),
           C("Rupee rate pe nazar", "euro mehenga = zyada rupees", 1020)],
          [("प्रो टिप! ये अमाउंट बदल सकता है, अप्लाई करने से पहले ऑफ़िशियल पेज ज़रूर चेक करो।", [0, 1], 1.05),
           ("फ़ैमिली के साथ पहले से प्लान बनाओ।", [2], 1.08),
           ("और रुपये के रेट पर नज़र रखो, यूरो महंगा हुआ, तो ज़्यादा रुपये लगेंगे!", [3], 1.05)]))
S.append(([T("Germany ya Italy?", F("Bold", 80), 560), T("Comment karo", F("Bold", 116), 660, YEL),
           T("Save + share karo", F("Medium", 52), 880), P("Follow: Europe Ka Student", 1040)],
          [("तो तुम्हारा प्लान क्या है, जर्मनी या इटली?", [0], 1.12), ("कमेंट करो!", [1], 1.2),
           ("सेव करो, और शेयर करो।", [2], 1.1), ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

run(S, "germany-blocked-account")
