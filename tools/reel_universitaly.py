# Universitaly: Italy admission + visa flow, step by step.
# Sources (checked 11 Dec 2026): unive.it/pag/40801 (pre-evaluation -> Universitaly -> validation -> embassy -> visa -> enrolment;
# Universitaly is the only channel to apply to Italian missions abroad), unipi.it pre-enrolment page (visa needed -> Universitaly,
# embassy contacts you, type D study visa), polimi.it residence permit page (permesso within 8 days of arrival).
from reel_common import *

S = []
S.append(([T("Italy admission ka", F("Bold", 76), 520), T("Universitaly", F("Bold", 150), 630, YEL),
           T("ye step miss kiya = no visa!", F("Bold", 62), 880), T("Non-EU students · step by step", F("Italic", 50), 1000, MUTED)],
          [("इटली में एडमिशन मिल गया? बहुत बढ़िया!", [0], 1.12), ("लेकिन यूनिवर्सिटाली का नाम सुना है?", [1], 1.08),
           ("ये स्टेप मिस किया, तो वीज़ा नहीं मिलेगा!", [2], 1.12), ("चलो, स्टेप बाय स्टेप समझते हैं।", [3], 1.1)]))
S.append(([T("Step 1-3", F("Bold", 90), 400), C("University me apply", "pre-evaluation, uni ke portal pe", 560, "1"),
           C("Admission letter", "uni se acceptance milega", 780, "2"),
           C("Universitaly", "pre-enrolment request karo", 1000, "3")],
          [("स्टेप वन, यूनिवर्सिटी के पोर्टल पर अप्लाई करो, यानी प्री-इवैल्युएशन।", [0, 1], 1.05),
           ("स्टेप टू, यूनिवर्सिटी से एडमिशन लेटर आएगा।", [2], 1.08),
           ("स्टेप थ्री, सबसे ज़रूरी! यूनिवर्सिटाली पोर्टल पर प्री-एनरोलमेंट करो।", [3], 1.05)]))
S.append(([T("Step 4-6", F("Bold", 90), 400), C("Uni validate karegi", "phir file embassy ko jaati hai", 560, "4"),
           C("Embassy se visa", "Type D study visa", 780, "5"),
           C("Italy aake enrolment", "+ 8 din me permesso apply", 1000, "6")],
          [("स्टेप फ़ोर, यूनिवर्सिटी तुम्हारी रिक्वेस्ट वैलिडेट करेगी, और फ़ाइल एम्बेसी को जाएगी।", [0, 1], 1.05),
           ("स्टेप फ़ाइव, इटैलियन एम्बेसी से, टाइप डी स्टडी वीज़ा।", [2], 1.05),
           ("और स्टेप सिक्स, इटली आकर एनरोलमेंट, और आठ दिन के अंदर परमेसो का अप्लाई!", [3], 1.05)]))
S.append(([T("PRO TIP", F("Bold", 64), 440, YEL), C("Visa? Universitaly must!", "embassy tak pahunchne ka yahi rasta", 580),
           C("Deadline har uni ki alag", "apni uni ka page check karo", 800),
           C("Late mat karo", "late request accept nahi hoti", 1020)],
          [("प्रो टिप! वीज़ा चाहिए, तो यूनिवर्सिटाली ज़रूरी है। एम्बेसी तक पहुँचने का यही रास्ता है।", [0, 1], 1.05),
           ("हर यूनिवर्सिटी की डेडलाइन अलग होती है, अपनी यूनिवर्सिटी का पेज चेक करो।", [2], 1.05),
           ("और लेट मत करना, लेट रिक्वेस्ट एक्सेप्ट नहीं होती!", [3], 1.1)]))
S.append(([T("Kaunsa step confusing hai?", F("Bold", 64), 560), T("Comment karo", F("Bold", 116), 660, YEL),
           T("Save karo, kaam aayega", F("Medium", 52), 880), P("Follow: Europe Ka Student", 1040)],
          [("बताओ, कौन सा स्टेप सबसे कन्फ़्यूज़िंग है?", [0], 1.1), ("कमेंट में लिखो!", [1], 1.2),
           ("ये वीडियो सेव करो, बाद में काम आएगा।", [2], 1.08), ("और फ़ॉलो करो, यूरोप का स्टूडेंट!", [3], 1.12)]))

run(S, "universitaly-steps")
