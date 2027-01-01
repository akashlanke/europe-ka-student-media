from wide_lib import *
# Sources: polimi.it (residence permit while awaiting employment: one-year, register at Centro per l'Impiego first),
# unibocconi.it (max 12 months, start 2 months before permit expires), polito.it (convert study permit to work/self-employment/job-seeking),
# unipd.it (post office fees EUR 30 + EUR 70.46 + EUR 16 marca da bollo), polimi.it (20 h/week, 1,040 h/year while studying).
S = []
S.append(([T("Degree ke baad India wapas?", F("Bold", 64), 250), T("RUKO!", F("Bold", 180), 330, O),
           T("Italy mein job dhoondhne ke liye 12 mahine", F("Bold", 50), 570), T("Job search permit · poori guide", F("Medium", 40), 660, MUTED),
           E("🧳", 1480, 300, 300), E("✋", 1740, 150, 180, 1.3)],
          [("डिग्री ख़त्म, बैग पैक, इंडिया वापस? रुको!", [0, 1, 4], 1.08),
           ("इटली में जॉब ढूँढने के लिए, पूरा एक साल मिल सकता है।", [2, 5], 1.03), ("आज पूरी गाइड।", [3], 1.05)]))
S.append(([T("Ye permit kya hai?", F("Bold", 76), 215, O),
           C("Permesso attesa occupazione", "job search / awaiting employment permit", 340),
           C("Maximum 12 mahine", "ek baar, renew nahi hota", 530),
           C("Italy ki degree chahiye", "Laurea, Laurea Magistrale, PhD, master", 720), E("🪪", 1480, 360, 280)],
          [("इसका नाम है, पर्मेसो अत्तेज़ा ओक्कुपात्सियोने। यानी जॉब सर्च परमिट।", [0, 1, 4], 1.0),
           ("ये ज़्यादा से ज़्यादा बारह महीने का होता है।", [2], 1.02),
           ("और इसके लिए इटली की डिग्री चाहिए। बैचलर्स, मास्टर्स, या पीएचडी।", [3], 1.0)]))
S.append(([T("Step 1: Job Centre", F("Bold", 76), 215, O),
           C("Centro per l'Impiego", "apne shehar ka job centre", 340),
           C("Jobseeker list mein naam", "ye pehle karna zaroori", 530),
           C("Phir permit ka application", "", 720), E("🏢", 1480, 360, 280)],
          [("पहला स्टेप: अपने शहर के चेंत्रो पेर लिम्पिएगो, यानी जॉब सेंटर जाओ।", [0, 1, 4], 1.0),
           ("वहाँ जॉबसीकर लिस्ट में अपना नाम रजिस्टर करो। ये पहले करना ज़रूरी है।", [2], 1.0),
           ("उसके बाद परमिट का एप्लीकेशन।", [3], 1.03)]))
S.append(([T("Step 2: Timing", F("Bold", 76), 215, O),
           C("Study permit expire hone se", "2 mahine pehle process shuru", 340),
           C("Post office kit", "Sportello Amico wale post office", 530),
           C("Fees approx.", "€30 + €70.46 + €16 marca da bollo", 720), E("⏳", 1480, 360, 280)],
          [("दूसरा स्टेप: टाइमिंग। स्टडी परमिट ख़त्म होने से दो महीने पहले प्रोसेस शुरू करो।", [0, 1, 4], 1.0),
           ("किट पोस्ट ऑफ़िस से मिलती है।", [2], 1.03),
           ("फ़ीस लगभग: तीस यूरो, सत्तर यूरो छियालीस सेंट, और सोलह यूरो का मार्का दा बोल्लो।", [3], 1.0)]))
S.append(([T("Job mil gayi?", F("Bold", 84), 215, O),
           C("Work permit mein convert", "lavoro subordinato (employee)", 340),
           C("Ya apna kaam", "self-employment / freelancer", 530),
           C("Italy ki degree = faayda", "conversion ka rasta khula", 720), E("💼", 1480, 360, 280)],
          [("जॉब मिल गई? तो परमिट को वर्क परमिट में कन्वर्ट करो।", [0, 1, 4], 1.02),
           ("या अपना काम शुरू करना है, तो सेल्फ़ एम्प्लॉयमेंट।", [2], 1.02),
           ("इटली की डिग्री होने से ये रास्ता खुलता है।", [3], 1.02)]))
S.append(([T("Padhai ke time bhi", F("Bold", 80), 215, O),
           R("Hafte mein", 345, "20 ghante"), R("Saal mein", 475, "1,040 ghante"),
           R("Shart", 605, "exams pass karo", hl=True), E("📚", 1480, 330, 300)],
          [("और पढ़ाई के दौरान भी काम कर सकते हो। हफ़्ते में बीस घंटे।", [0, 1, 4], 1.02),
           ("साल में एक हज़ार चालीस घंटे तक।", [2], 1.02),
           ("बस परमिट रिन्यू के लिए एग्ज़ाम पास करते रहो!", [3], 1.03)]))
S.append(([{"text": "Aap degree ke baad kya karoge?", "font": F("Bold", 70), "y": 300}, {"text": "Comment karo!", "font": F("Bold", 76), "y": 395, "color": O},
           {"text": "Rules badal sakte hain: Questura / university se confirm karo", "font": F("Medium", 38), "y": 540, "color": MUTED},
           {"kind": "pill", "text": "Subscribe: Europe Ka Student", "y": 650}, E("🔔", 1700, 250, 200)],
          [("आप डिग्री के बाद क्या करोगे? कमेंट करो!", [0, 1, 4], 1.05),
           ("रूल्स बदल सकते हैं, तो अपनी क्वेस्तूरा और यूनिवर्सिटी से कन्फ़र्म करो।", [2], 1.02),
           ("वीडियो सेव करो, और सब्सक्राइब करो!", [3], 1.05)]))
run_wide(S, "jobsearch-youtube-long.mp4", "c_jobsearch.jpg")
