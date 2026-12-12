"""DSU scholarship long video for YouTube, landscape 1920x1080 (about 3 minutes)."""
import os, sys
from PIL import Image, ImageDraw
import make
from make import F, WHITE, MUTED

# switch the renderer to landscape
make.W, make.H = 1920, 1080
W, H = make.W, make.H
bg = Image.new("RGB", (W, H)); bd = ImageDraw.Draw(bg)
for y in range(H):
    k = y / H
    bd.line([(0, y), (W, y)], fill=tuple(int(make.BG1[i] + (make.BG2[i] - make.BG1[i]) * k) for i in range(3)))
for r, a in [(520, 18), (360, 26), (220, 34)]:  # soft glow on the right
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([1480 - r, 520 - r, 1480 + r, 520 + r], fill=(255, 122, 61, a // 3))
    bg = Image.alpha_composite(bg.convert("RGBA"), glow).convert("RGB")
make.bg = bg
O = make.YEL
L = 120          # left margin
CW = 1180        # content right edge for left-column layouts

T = lambda text, font, y, color=WHITE, x=L: {"text": text, "font": font, "y": y, "color": color, "x": x}
C = lambda title, sub, y, x0=L, x1=CW: {"kind": "card", "title": title, "sub": sub, "y": y, "x0": x0, "x1": x1}
R = lambda title, y, value=None, check=False, hl=False, x0=L, x1=CW: {"kind": "row", "title": title, "value": value, "y": y, "check": check, "hl": hl, "x0": x0, "x1": x1}
E = lambda ch, x, y, size=300, phase=0: {"kind": "emoji", "char": ch, "x": x, "y": y, "size": size, "phase": phase}

S = []
# 1 hook
S.append(([T("Italy mein padhai + FREE paisa?", F("Bold", 64), 250), T("€7,000", F("Bold", 210), 330, O),
           T("tak har saal · DSU scholarship", F("Bold", 56), 590), T("Non-EU students bhi apply kar sakte hain", F("Medium", 40), 680, MUTED),
           E("💶", 1480, 300, 330), E("🎓", 1730, 150, 190, 1.3)],
          [("इटली में पढ़ाई... और ऊपर से हर साल हज़ारों यूरो की स्कॉलरशिप?", [0, 4], 1.1),
           ("हाँ भाई, ये सच है! कुछ रीजन्स में सात हज़ार यूरो तक!", [1, 2, 5], 1.15),
           ("इसका नाम है डीएसयू, और ये नॉन-ईयू स्टूडेंट्स को भी मिलती है।", [3], 1.08),
           ("आज के वीडियो में पूरी डिटेल: क्या है, कितना मिलता है, कौन अप्लाई कर सकता है, और कौन से डॉक्यूमेंट्स चाहिए।", [], 1.08)]))
# 2 what is it
S.append(([T("DSU kya hai?", F("Bold", 84), 215, O),
           C("Diritto allo Studio Universitario", "matlab: university mein padhne ka adhikaar", 340),
           C("Regional scholarship", "har region ki apni agency: ER.GO, DiSCo, EDISU...", 530),
           C("Income-based", "family ki income aur assets dekhe jaate hain", 720),
           E("🏛️", 1480, 330, 320)],
          [("तो सबसे पहले, डीएसयू है क्या?", [0, 4], 1.12),
           ("डीएसयू का मतलब है, दिरित्तो अल्लो स्तूदियो यूनिवर्सितारियो। यानी यूनिवर्सिटी में पढ़ने का अधिकार।", [1], 1.0),
           ("ये रीजनल स्कॉलरशिप है। हर रीजन की अपनी एजेंसी होती है, जैसे एमिलिया रोमान्या में एर्गो, और लात्सियो में डिस्को।", [2], 1.05),
           ("और ये पूरी तरह फ़ैमिली की इनकम और प्रॉपर्टी पर बेस्ड है। जितनी कम इनकम, उतना ज़्यादा सपोर्ट!", [3], 1.08)]))
# 3 who can apply
S.append(([T("Kaun apply kar sakta hai?", F("Bold", 76), 215, O),
           R("Italian university mein enrolled students", 345, check=True), R("Non-EU students bhi, same rules pe", 480, check=True),
           R("Family income region ki limit ke andar", 615, check=True), R("Agle saal: minimum credits zaroori", 750, check=True),
           E("🌍", 1480, 330, 320)],
          [("अब बड़ा सवाल: अप्लाई कौन कर सकता है?", [0, 5], 1.12),
           ("जो भी स्टूडेंट इटली की यूनिवर्सिटी में एनरोल है।", [1], 1.08),
           ("नॉन-ईयू स्टूडेंट्स भी, बिल्कुल उन्हीं रूल्स पर। इंडिया, पाकिस्तान, बांग्लादेश, नेपाल, सब!", [2], 1.1),
           ("शर्त ये है कि फ़ैमिली की इनकम उस रीजन की लिमिट के अंदर हो।", [3], 1.05),
           ("और अगले साल फिर से मिले, इसके लिए कुछ मिनिमम क्रेडिट्स पास करने होते हैं।", [4], 1.05)]))
# 4 how much
S.append(([T("Kitna milta hai?", F("Bold", 76), 215, O), T("Example: Lombardia, 2026/27 · Band 1 / Band 2 / Band 3", F("Medium", 38), 320, MUTED),
           R("Fuori sede (doosre shehar se)", 400, "€7,229 · €6,153 · €4,838", hl=True, x1=1800),
           R("Pendolare (roz aana-jaana)", 535, "€3,801 · €3,172 · €2,280", x1=1800),
           R("In sede (usi shehar ke)", 670, "€2,411 · €1,972 · €1,124", x1=1800),
           T("Band = family income level · har region ke amounts alag", F("Italic", 36), 820, MUTED)],
          [("अब असली सवाल: कितना मिलता है?", [0], 1.15),
           ("एग्ज़ाम्पल के लिए लोम्बार्डिया के, दो हज़ार छब्बीस-सत्ताईस के आंकड़े देखते हैं।", [1], 1.05),
           ("जो स्टूडेंट्स दूसरे शहर से आते हैं, उन्हें सबसे ज़्यादा, सात हज़ार दो सौ उनतीस यूरो तक।", [2], 1.05),
           ("रोज़ आने-जाने वालों को करीब तीन हज़ार आठ सौ तक,", [3], 1.08),
           ("और उसी शहर में रहने वालों को करीब दो हज़ार चार सौ तक।", [4], 1.08),
           ("ये तीन बैंड्स फ़ैमिली इनकम के हिसाब से हैं, और हर रीजन के अमाउंट्स थोड़े अलग होते हैं।", [5], 1.05)]))
# 5 benefits
S.append(([T("Sirf paisa nahi!", F("Bold", 80), 215, O),
           C("Fee waiver", "university ki fees maaf", 340, L, 1000), C("Mensa meals", "canteen mein free ya sasta khana", 530, L, 1000),
           C("Housing", "kuch regions mein student residence", 720, L, 1000),
           E("🍝", 1250, 360, 230), E("🏠", 1600, 520, 260, 1.1)],
          [("और ध्यान दो, सिर्फ़ पैसा नहीं मिलता!", [0], 1.15),
           ("यूनिवर्सिटी की फ़ीस माफ़,", [1], 1.12),
           ("मेन्सा में फ़्री या सस्ता खाना,", [2, 4], 1.12),
           ("और कुछ रीजन्स में तो स्टूडेंट रेज़िडेंस में रहने की जगह भी!", [3, 5], 1.08)]))
# 6 documents
S.append(([T("Documents (non-EU)", F("Bold", 76), 215, O), T("Example: ER.GO (Parma, Bologna...) 2026/27", F("Medium", 38), 315, MUTED),
           R("Family composition certificate", 380, check=True), R("Har member ki pichle saal ki income", 488, check=True),
           R("Property (m² mein) + loans", 596, check=True), R("Savings / bank balance (31 Dec)", 704, check=True),
           R("Sab translated + legalised (ya apostille)", 812, check=True, hl=True),
           E("📄", 1480, 330, 300)],
          [("अब सबसे ज़रूरी हिस्सा, डॉक्यूमेंट्स। ध्यान से सुनो!", [0, 7], 1.08),
           ("एग्ज़ाम्पल के लिए एर्गो, जो पार्मा और बोलोन्या जैसी यूनिवर्सिटीज़ के लिए है।", [1], 1.05),
           ("फ़ैमिली कंपोज़िशन सर्टिफ़िकेट,", [2], 1.1), ("हर मेंबर की पिछले साल की इनकम,", [3], 1.1),
           ("प्रॉपर्टी, स्क्वेयर मीटर में, और कोई लोन हो तो वो भी,", [4], 1.05), ("बैंक बैलेंस और सेविंग्स,", [5], 1.1),
           ("और सब कुछ ट्रांसलेटेड और लीगलाइज़्ड होना चाहिए, या फिर एपोस्टिल।", [6], 1.03)]))
# 7 timeline
S.append(([T("Timeline (ER.GO 2026/27)", F("Bold", 76), 215, O),
           R("23 June", 345, "Application open", x1=1560), R("4 November, 5 PM", 480, "Application + documents deadline", hl=True, x1=1560),
           R("Italy + abroad income ho to", 615, "documents 31 Dec tak", x1=1560),
           T("Har region ki dates alag · apni university ka bando padho", F("Italic", 38), 770, MUTED),
           E("⏰", 1760, 380, 200)],
          [("अब टाइमलाइन, एर्गो का एग्ज़ाम्पल।", [0, 5], 1.12),
           ("अप्लिकेशन तेईस जून को खुली थी,", [1], 1.1),
           ("और लास्ट डेट थी चार नवंबर, शाम पाँच बजे तक। डॉक्यूमेंट्स भी तब तक!", [2], 1.08),
           ("अगर इनकम इटली और बाहर दोनों जगह है, तो डॉक्यूमेंट्स इकतीस दिसंबर तक।", [3], 1.05),
           ("याद रखो, हर रीजन की डेट्स अलग होती हैं।", [4], 1.1)]))
# 8 mistakes
S.append(([T("3 galtiyan jo log karte hain", F("Bold", 76), 215, O),
           C("Last minute apply", "site slow + adhoore documents = invalid", 340),
           C("Legalisation late karna", "embassy mein hafte lagte hain, jaldi shuru karo", 530),
           C("Bando nahi padhna", "har region ke rules alag, wahi final hai", 720),
           E("⚠️", 1480, 360, 280)],
          [("और अब तीन गलतियाँ, जो बहुत लोग करते हैं।", [0, 4], 1.1),
           ("पहली: लास्ट मिनट पर अप्लाई करना। वेबसाइट स्लो होती है, और अधूरे डॉक्यूमेंट्स मतलब अप्लिकेशन इनवैलिड!", [1], 1.08),
           ("दूसरी: लीगलाइज़ेशन लेट शुरू करना। एम्बेसी में हफ़्ते लग जाते हैं।", [2], 1.08),
           ("और तीसरी: अपने रीजन का बांदो न पढ़ना। वही फ़ाइनल रूल्स हैं।", [3], 1.08)]))
# 9 CTA
S.append(([{"text": "Saare official links", "font": F("Bold", 76), "y": 300}, {"text": "website + description mein", "font": F("Bold", 76), "y": 395, "color": O},
           {"text": "Video helpful laga? Subscribe karo, aur dost ko bhejo!", "font": F("Medium", 44), "y": 540, "color": MUTED},
           {"kind": "pill", "text": "Subscribe: Europe Ka Student", "y": 650}, E("🔔", 1700, 250, 200)],
          [("तो दोस्तों, सारे ऑफ़िशियल लिंक्स, वेबसाइट और डिस्क्रिप्शन में हैं।", [0, 1, 4], 1.08),
           ("वीडियो काम का लगा? तो सब्सक्राइब करो, और उस दोस्त को भेजो जिसे इटली जाना है!", [2], 1.1),
           ("मिलते हैं अगले वीडियो में। यूरोप का स्टूडेंट!", [3], 1.1)]))

make.SCENES = [{"dur": 6.0, "els": els} for els, _ in S]
for sc in make.SCENES:
    for i, e in enumerate(sc["els"]): e["t"] = 0.3 + 0.5 * i

# pill: center it in the left column for landscape
_orig_frame = make.frame
if sys.argv[1:] == ["preview"]:
    make.TOTAL = 60
    for i, sc in enumerate(make.SCENES):
        make.frame(sc, 5.0, 6 * i + 5).save(os.path.join(make.OUT, f"w_{i}.jpg"), quality=85)
    sys.exit()

import make2_lib
make2_lib.build(make, [c for _, c in S], "DSU scholarship YouTube long.mp4")
