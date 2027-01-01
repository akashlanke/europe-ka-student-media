"""Builds the Europe Ka Student website pages. Run from the repo root: python3 tools/build_site.py"""
import os

YT = "https://www.youtube.com/channel/UC1thGdVQ9_O_EsKG-ZmISYg"
IG = "https://www.instagram.com/europe_ka_student/"

VIDEOS = [  # newest first
    ("5GlpUQgIx_k", "Italy job search permit after graduation (12 months)", "Job centre, timing, fees and converting to a work permit."),
    ("zQnH_XlSNpg", "Germany vs Italy: study cost compared (2026)", "Tuition, blocked account, scholarships and part-time work side by side."),
    ("btylpbaNPKM", "Invest Your Talent in Italy: €10,800 government scholarship", "Who can apply, which courses, the internship and when the call opens."),
    ("BwJcy4bOK7s", "Erasmus Mundus 2027: free Master's in Europe + €1,400 a month", "Who can apply, how to apply, documents and mistakes to avoid."),
    ("ifPX5IcmVdw", "Politecnico di Milano 2027: Design & Architecture MSc deadline", "Application window, fee, documents, fees and the steps after admission."),
    ("bPZ52iNwzPQ", "Arriving in Italy: the first 8 days checklist", "Permesso di soggiorno, codice fiscale, SIM, bank, enrolment and SSN health registration."),
    ("a9p9_R9sq2A", "Germany blocked account 2026: how much for a student visa?", "How the blocked account works, the amount, monthly payout and mistakes to avoid."),
    ("vrsLFZXsYhI", "Universitaly pre-enrolment: the step you cannot skip for an Italian visa", "The 6 steps from admission to Type D visa, documents and mistakes to avoid."),
    ("7eucqFyGc5M", "Study in Europe cost: myth vs reality (Germany & Italy)", "Tuition, living costs, scholarships and the hidden costs to budget for."),
    ("y4itEweadao", "Part-time work while studying: Italy vs Germany rules", "Weekly limits, the jobs students get, how to find one and 3 mistakes to avoid."),
    ("DCsJC0PjZpA", "DSU scholarship in Italy: the full guide for non-EU students", "Who can apply, how much you get, documents and deadlines."),
    ("AAIPyT9IUFE", "DSU scholarship in Italy: up to €7,000 a year", "Regional, income-based support that non-EU students can get too."),
    ("JzQ7V8I-cus", "Working while studying: Italy vs Germany", "How many hours a week students can legally work."),
    ("alqccrcB40c", "Erasmus Mundus: €1,400 a month + no tuition", "The EU's fully funded joint Master's, explained."),
]

NAV = [("index.html", "home", "Home"), ("scholarships.html", "scholarships", "Scholarships"),
       ("admissions.html", "admissions", "Admissions"), ("deadlines.html", "deadlines", "Deadlines"),
       ("videos.html", "videos", "Videos"), ("about.html", "about", "About")]


def page(name, key, title, desc, body):
    nav = "".join(f'<a href="{h}" data-page="{k}">{t}</a>' for h, k, t in NAV)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/logo.png">
<link rel="icon" href="assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script src="assets/main.js" defer></script>
</head>
<body data-page="{key}">
<div class="bg"></div><div class="blob a"></div><div class="blob b"></div>
<header><div class="wrap nav">
  <a class="brand" href="index.html"><img src="assets/logo.png" alt="">Europe Ka Student</a>
  <button class="burger" aria-label="Menu">☰</button>
  <nav class="links">{nav}</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap foot">
  <div>© <span id="y"></span> Europe Ka Student · An independent student channel, not affiliated with any university or government.<br>Always confirm deadlines and amounts on the official website.</div>
  <div><a href="{IG}">Instagram</a><a href="{YT}">YouTube</a><a href="links.html">All links</a></div>
</div></footer>
</body>
</html>
'''
    open(name, "w").write(html)


THUMBS = {"5GlpUQgIx_k": "covers/thumb-jobsearch-long.jpg", "zQnH_XlSNpg": "covers/thumb-cost-compare-long.jpg", "btylpbaNPKM": "covers/thumb-invest-talent-long.jpg", "BwJcy4bOK7s": "covers/thumb-erasmus-long.jpg", "ifPX5IcmVdw": "covers/thumb-polimi-alert-long.jpg", "bPZ52iNwzPQ": "covers/thumb-italy-first-week-long.jpg", "a9p9_R9sq2A": "covers/thumb-blocked-account-long.jpg", "vrsLFZXsYhI": "covers/thumb-universitaly-long.jpg", "7eucqFyGc5M": "covers/thumb-myth-buster-long.jpg", "y4itEweadao": "covers/thumb-work-hours-youtube.jpg", "DCsJC0PjZpA": "covers/thumb-dsu-long.jpg", "AAIPyT9IUFE": "covers/cover-dsu-reel-3d.jpg", "JzQ7V8I-cus": "covers/thumb-work-hours-youtube.jpg", "alqccrcB40c": "thumbnails/erasmus-mundus.png"}


def thumb(vid):
    return THUMBS.get(vid, f"https://img.youtube.com/vi/{vid}/hqdefault.jpg")


latest = VIDEOS[0]

# ---------- Home ----------
page("index.html", "home", "Europe Ka Student | Study, scholarships and life in Europe",
     "Practical guides for South Asian students who want to study in Europe: scholarships, admissions, deadlines and student life.",
     f'''
<section class="hero">
  <div>
    <span class="eyebrow reveal"><span class="dot"></span> New video every day</span>
    <h1 class="reveal d1">Study in Europe,<br><span class="grad">explained simply.</span></h1>
    <p class="lead reveal d2">Scholarships, admissions, deadlines and real student life, for students from India, Pakistan, Bangladesh and Nepal. From a Master's student in Italy.</p>
    <div class="btns reveal d3">
      <a class="btn primary" href="https://www.youtube.com/watch?v={latest[0]}">▶ Watch the latest video</a>
      <a class="btn ghost" href="scholarships.html">Explore scholarships</a>
    </div>
  </div>
  <div class="hero-art reveal d2" aria-hidden="true"><div class="scene">
    <div class="ring"></div><div class="orb"></div>
    <div class="float-card fc1"><b>€1,400</b><span>a month · Erasmus Mundus</span></div>
    <div class="float-card fc2"><b>20 h</b><span>a week · student work</span></div>
    <div class="float-card fc3"><b>€7,000</b><span>a year · DSU (up to)</span></div>
  </div></div>
  <div class="floor" aria-hidden="true"></div>
</section>
<div class="marquee reveal" aria-hidden="true"><div><span><b>🎓</b> Erasmus Mundus</span><span><b>💶</b> DSU scholarships</span><span><b>🇮🇹</b> Universitaly</span><span><b>🛂</b> Student visa</span><span><b>💼</b> Student jobs</span><span><b>🏠</b> Housing</span><span><b>📄</b> ISEE parificato</span><span><b>⏰</b> Deadlines</span><span><b>🎓</b> Erasmus Mundus</span><span><b>💶</b> DSU scholarships</span><span><b>🇮🇹</b> Universitaly</span><span><b>🛂</b> Student visa</span><span><b>💼</b> Student jobs</span><span><b>🏠</b> Housing</span><span><b>📄</b> ISEE parificato</span><span><b>⏰</b> Deadlines</span></div></div>

<section>
  <div class="video reveal">
    <a class="thumb" href="https://www.youtube.com/watch?v={latest[0]}"><img src="{thumb(latest[0])}" alt="{latest[1]}" loading="lazy"><span class="play"></span></a>
    <div>
      <span class="kicker">Latest video</span>
      <h2 style="margin:8px 0 10px;font-size:28px;line-height:1.2">{latest[1]}</h2>
      <p style="color:var(--muted);margin:0 0 18px">{latest[2]}</p>
      <div class="btns"><a class="btn primary" href="https://www.youtube.com/watch?v={latest[0]}">Watch on YouTube</a><a class="btn ghost" href="videos.html">All videos</a></div>
    </div>
  </div>
</section>

<section>
  <div class="sec-head reveal"><span class="kicker">What you'll find</span><h2>Everything you need, in one place</h2><p>Short, verified guides with links to the official sources.</p></div>
  <div class="grid g4">
    <a class="card reveal d1" href="scholarships.html"><span class="ico">🎓</span><h3>Scholarships</h3><p>Erasmus Mundus, DSU, Italian Government and more: who can apply and how much you get.</p><span class="more">Explore →</span></a>
    <a class="card reveal d2" href="admissions.html"><span class="ico">🧭</span><h3>Admissions</h3><p>The full Italy process, step by step: application, Universitaly, visa and arrival.</p><span class="more">See the steps →</span></a>
    <a class="card reveal d3" href="deadlines.html"><span class="ico">⏰</span><h3>Deadlines</h3><p>What is open now and what is coming next, checked twice a week.</p><span class="more">View deadlines →</span></a>
    <a class="card reveal d4" href="videos.html"><span class="ico">🎬</span><h3>Videos</h3><p>Daily Reels and Shorts in simple Hinglish, with every fact checked.</p><span class="more">Watch →</span></a>
  </div>
</section>

<section>
  <div class="sec-head reveal"><span class="kicker">Open right now</span><h2>Don't miss these</h2></div>
  <div class="grid g2">
    <a class="card reveal d1" href="https://www.eacea.ec.europa.eu/scholarships/erasmus-mundus-catalogue_en"><h3>Erasmus Mundus Joint Masters <span class="badge b-open">OPEN</span></h3><p>Most programmes close between October and January.</p><span class="more">Programme catalogue →</span></a>
    <a class="card reveal d2" href="https://www.polimi.it/en/prospective-students/how-to-apply/admission-to-laurea-magistrale/foreign-qualification/deadlines"><h3>Politecnico di Milano, Design MSc <span class="badge b-open">OPEN</span></h3><p>Applications until 28 January 2027. Engineering 2nd call from 12 January.</p><span class="more">Official deadlines →</span></a>
  </div>
</section>

<section><div class="cta reveal"><h2>New guide every day</h2><p>Follow on Instagram and YouTube so you never miss a deadline.</p><div class="btns"><a class="btn primary" href="{IG}">Follow on Instagram</a><a class="btn ghost" href="{YT}">Subscribe on YouTube</a></div></div></section>
''')

# ---------- Scholarships ----------
def sch(title, badge, facts, link, linktext, d):
    lis = "".join(f"<li>{f}</li>" for f in facts)
    return f'<a class="card reveal {d}" href="{link}"><h3>{title} {badge}</h3><ul>{lis}</ul><span class="more">{linktext} →</span></a>'

page("scholarships.html", "scholarships", "Scholarships | Europe Ka Student",
     "Scholarships for South Asian students in Europe: Erasmus Mundus, DSU regional scholarships, Invest Your Talent and Italian Government scholarships.",
     '''
<section class="page-hero"><span class="kicker reveal">Scholarships</span><h1 class="reveal d1">Study in Europe <span class="grad">without the big bill</span></h1><p class="lead reveal d2">The main scholarships open to students from South Asia, with the key facts and the official link for each.</p></section>
<section style="padding-top:10px"><div class="grid g2">
''' + sch("Erasmus Mundus Joint Masters", '<span class="badge b-open">OPEN</span>',
          ["€1,400 a month for the whole programme (12–24 months)", "No tuition fees; insurance provided", "Study in at least two European countries", "Any nationality; final-year Bachelor's students can apply", "Most deadlines: October to January"],
          "https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters", "Official EU page", "d1")
     + sch("DSU regional scholarships (Italy)", '<span class="badge b-exp">USUALLY JUL–SEP</span>',
          ["Income-based, run by each region (ER.GO, DiSCo, EDISU…)", "Open to non-EU students on the same terms", "Cash (up to about €7,000 a year for students living away from home in the top band, 2026/27 Lombardia), fee waiver, canteen meals", "Non-EU students submit translated and legalised family income documents"],
          "https://www.er-go.it", "ER.GO (Emilia-Romagna)", "d2")
     + sch("Invest Your Talent in Italy", '<span class="badge b-exp">USUALLY APR–MAY</span>',
          ["Italian Government programme for selected Master's courses", "India and Bangladesh are among the eligible countries", "Last call: €10,800 a year plus tuition exemption"],
          "https://investyourtalent.esteri.it/SitoIYT/EN/current-call", "Current call", "d1")
     + sch("Italian Government (MAECI) scholarships", '<span class="badge b-exp">USUALLY MARCH</span>',
          ["For foreign students at Italian universities", "The call is usually published in March", "Check eligibility by country in the call"],
          "https://esteri.it/en/servizi-opportunita/opportunita/borse-di-studio/per-cittadini-stranieri/borsestudio_stranieri", "Official page", "d2")
     + sch("Politecnico di Milano merit scholarships", '<span class="badge b-check">CHECK CALL</span>',
          ["Merit-based awards for international students", "The 2027/28 call has been published by the university"],
          "https://www.polimi.it/fileadmin/user_upload/futuri_studenti/borse-di-studio/Merit_Based_Call_For_Applications_a.y._2027-2028.pdf", "Read the call (PDF)", "d1")
     + '''
</div><p class="note reveal">Amounts and dates change every year. Always read the official call before you apply.</p></section>
''')

# ---------- Admissions ----------
steps = [("Choose your course", "Pick Master's programmes taught in English and check the entry requirements and language rules on each course page."),
         ("Apply to the university", "Submit the online application or pre-evaluation with your transcripts, degree, CV, motivation letter and English proof."),
         ("Get your admission letter", "Once you are accepted, the university sends an admission or pre-acceptance letter."),
         ("Pre-enrol on Universitaly", "Fill in the pre-enrolment on universitaly.it. The university checks and validates it. Each university sets its own deadline."),
         ("Apply for the student visa", "Book your appointment at the Italian embassy or its visa centre with your validated summary, funds proof, accommodation and insurance."),
         ("Arrive and enrol", "Complete enrolment, get your codice fiscale and apply for the permesso di soggiorno (the residence permit) within 8 working days of arrival.")]
tl = "".join(f'<div class="step reveal" data-n="{i+1}"><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(steps))
page("admissions.html", "admissions", "Admissions in Italy, step by step | Europe Ka Student",
     "How international students get admitted to an Italian university: application, admission letter, Universitaly pre-enrolment, visa and arrival.",
     f'''
<section class="page-hero"><span class="kicker reveal">Admissions</span><h1 class="reveal d1">Getting into an Italian university, <span class="grad">step by step</span></h1><p class="lead reveal d2">The usual path for non-EU students applying to a Master's in Italy.</p></section>
<section style="padding-top:10px"><div class="timeline">{tl}</div>
<p class="note reveal">The exact order and documents differ between universities and embassies. Follow your university's and embassy's official instructions.</p></section>
<section><div class="sec-head reveal"><span class="kicker">Useful links</span><h2>Official places to start</h2></div>
<div class="grid g3">
<a class="card reveal d1" href="https://www.universitaly.it"><span class="ico">🇮🇹</span><h3>Universitaly</h3><p>Course search and visa pre-enrolment.</p><span class="more">Open →</span></a>
<a class="card reveal d2" href="https://www.polimi.it/en/prospective-students/how-to-apply/admission-to-laurea-magistrale/foreign-qualification/deadlines"><span class="ico">🏛️</span><h3>Politecnico di Milano</h3><p>Deadlines for international applicants.</p><span class="more">Open →</span></a>
<a class="card reveal d3" href="https://unige.it/en/international-enrolment"><span class="ico">🌊</span><h3>Università di Genova</h3><p>UniGeApply pre-selection.</p><span class="more">Open →</span></a>
</div></section>
''')

# ---------- Deadlines ----------
rows = [
    ("Erasmus Mundus Joint Masters (2027 intake)", "b-open", "Open now", "Oct 2026 – Jan 2027 (varies)", "https://www.eacea.ec.europa.eu/scholarships/erasmus-mundus-catalogue_en"),
    ("Politecnico di Milano – Architecture & Design MSc", "b-open", "Open now", "Until 28 Jan 2027", "https://www.polimi.it/en/prospective-students/how-to-apply/admission-to-laurea-magistrale/foreign-qualification/deadlines"),
    ("Politecnico di Milano – Engineering MSc, 2nd call", "b-soon", "Opening soon", "From 12 Jan 2027", "https://www.polimi.it/en/prospective-students/how-to-apply/admission-to-laurea-magistrale/foreign-qualification/deadlines"),
    ("Università di Genova – UniGeApply", "b-soon", "Opening soon", "Mid-Dec 2026 – Mar 2027 (expected)", "https://unige.it/en/international-enrolment"),
    ("Italian Government (MAECI) scholarships", "b-exp", "Expected", "Call usually in March", "https://esteri.it/en/servizi-opportunita/opportunita/borse-di-studio/per-cittadini-stranieri/borsestudio_stranieri"),
    ("Invest Your Talent in Italy", "b-exp", "Expected", "Usually April – May", "https://investyourtalent.esteri.it/SitoIYT/EN/current-call"),
    ("Universitaly pre-enrolment", "b-exp", "Expected", "Spring – summer (each university sets its deadline)", "https://www.universitaly.it"),
    ("DSU regional scholarships", "b-exp", "Expected", "Usually July – September", "https://www.er-go.it"),
]
tr = "".join(f'<tr class="row reveal"><td><b>{n}</b></td><td><span class="badge {c}" style="margin:0">{s}</span></td><td>{w}</td><td><a href="{l}">Official site →</a></td></tr>' for n, c, s, w, l in rows)
page("deadlines.html", "deadlines", "Deadlines | Europe Ka Student",
     "Open and upcoming admission and scholarship deadlines for international students in Italy and Europe.",
     f'''
<section class="page-hero"><span class="kicker reveal">Deadlines</span><h1 class="reveal d1">What's <span class="grad">open now</span> and what's next</h1><p class="lead reveal d2">Checked on official websites twice a week. Last updated December 2026.</p></section>
<section style="padding-top:0"><table class="table"><thead><tr><th>Opportunity</th><th>Status</th><th>When</th><th>Link</th></tr></thead><tbody>{tr}</tbody></table>
<p class="note reveal">"Expected" dates are based on last year. Confirm on the official site before you plan around them.</p></section>
''')

# ---------- Videos ----------
vc = "".join(f'<a class="card reveal" href="https://www.youtube.com/watch?v={v}" style="padding:0"><div class="thumb" style="border-radius:20px 20px 0 0"><img src="{thumb(v)}" alt="{t}" loading="lazy"><span class="play" style="width:56px;height:56px"></span></div><div style="padding:20px"><h3>{t}</h3><p>{d}</p></div></a>' for v, t, d in VIDEOS)
page("videos.html", "videos", "Videos | Europe Ka Student",
     "Short videos about studying in Europe: scholarships, admissions, student jobs and life as an international student.",
     f'''
<section class="page-hero"><span class="kicker reveal">Videos</span><h1 class="reveal d1">Short guides, <span class="grad">every day</span></h1><p class="lead reveal d2">Reels and Shorts in simple Hinglish. Each one links to the official sources.</p></section>
<section style="padding-top:10px"><div class="grid g3">{vc}</div></section>
<section><div class="cta reveal"><h2>Want a topic covered?</h2><p>Send a message on Instagram and it may become the next video.</p><div class="btns"><a class="btn primary" href="{IG}">Message on Instagram</a><a class="btn ghost" href="{YT}">YouTube channel</a></div></div></section>
''')

# ---------- About ----------
page("about.html", "about", "About | Europe Ka Student",
     "Europe Ka Student is an independent channel by a Master's student in Italy, sharing clear, checked information about studying in Europe.",
     f'''
<section class="page-hero"><span class="kicker reveal">About</span><h1 class="reveal d1">By a student, <span class="grad">for students</span></h1><p class="lead reveal d2">I'm Akash, from Maharashtra, India. I did my engineering degree in Pune and I'm now doing a Master's in Data Science in Parma, Italy.</p></section>
<section style="padding-top:10px"><div class="grid g2">
<div class="card reveal d1"><span class="ico">💡</span><h3>Why this channel</h3><p>When I applied, the right information was scattered, outdated or hidden behind paid agents. Europe Ka Student puts it in one place, in simple language, for free.</p></div>
<div class="card reveal d2"><span class="ico">✅</span><h3>How we check facts</h3><p>Every amount, date and rule comes from an official university, government or EU website, linked next to it. If something can't be confirmed, it isn't published.</p></div>
<div class="card reveal d1"><span class="ico">🤝</span><h3>Independent</h3><p>This is not an agency and not affiliated with any university or government. Nothing here is paid advice; always follow the official instructions.</p></div>
<div class="card reveal d2"><span class="ico">💬</span><h3>Get in touch</h3><p>Questions or topic ideas? Send a message on <a href="{IG}" style="color:var(--orange)">Instagram</a>.</p></div>
</div></section>
''')
print("built")
