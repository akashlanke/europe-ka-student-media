// Config-driven version of cover3d.js (same look). Usage: node cover3d_make.js covers.json
// covers.json: [{out, title (html, <b> = orange), big, bigSize, e1, e2, card, pill}]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', 'assets', 'logo.png')).toString('base64');
let ext = ''; for (let i = 1; i <= 18; i++) { ext += `${i * 1.2}px ${i * 1.5}px 0 hsl(18,${80 - i}%,${48 - i * 1.6}%),`; } ext += '0 40px 60px rgba(0,0,0,.55)';
let wext = ''; for (let i = 1; i <= 8; i++) { wext += `${i * 0.8}px ${i}px 0 #0a1530,`; } wext += '0 18px 30px rgba(0,0,0,.5)';
const page = (c) => `<meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf);font-weight:500}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1920px;font-family:P,'Noto Color Emoji';color:#fff;overflow:hidden;position:relative;
 background:radial-gradient(ellipse at 50% 38%,#2C52B8 0%,#16306F 45%,#0A1636 100%)}
.grid{position:absolute;left:-50%;right:-50%;bottom:-200px;height:900px;transform:perspective(700px) rotateX(62deg);
 background-image:linear-gradient(rgba(255,122,61,.35) 2px,transparent 2px),linear-gradient(90deg,rgba(255,122,61,.35) 2px,transparent 2px);
 background-size:120px 120px;mask-image:linear-gradient(to top,#000 20%,transparent 90%);-webkit-mask-image:linear-gradient(to top,#000 20%,transparent 90%)}
.glow{position:absolute;width:900px;height:900px;left:90px;top:420px;border-radius:50%;background:radial-gradient(circle,rgba(255,122,61,.35),transparent 65%)}
.brand{position:absolute;top:110px;left:70px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:40px;letter-spacing:1px}
.brand img{width:84px;border-radius:50%}
.title{position:absolute;top:330px;width:100%;text-align:center;font-size:${c.titleSize || 96}px;line-height:1.08;font-weight:700;text-shadow:${wext};
 transform:perspective(900px) rotateX(12deg)}
.title b{color:#FF7A3D}
.big{position:absolute;top:${c.bigTop || 640}px;width:100%;text-align:center;font-size:${c.bigSize || 400}px;font-weight:700;line-height:1;color:#FF8A4D;
 white-space:nowrap;text-shadow:${ext};transform:perspective(1000px) rotateY(-14deg) rotateX(8deg)}
.e{position:absolute;font-size:190px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.5))}
.card{position:absolute;top:1230px;left:110px;right:110px;padding:34px;border-radius:40px;text-align:center;
 background:linear-gradient(145deg,rgba(255,255,255,.22),rgba(255,255,255,.06));border:3px solid rgba(255,255,255,.35);
 box-shadow:0 30px 60px rgba(0,0,0,.45), inset 0 2px 0 rgba(255,255,255,.4);font-size:${c.cardSize || 54}px;white-space:nowrap;font-weight:700;
 transform:perspective(900px) rotateX(18deg)}
.pill{position:absolute;top:1480px;left:0;right:0;margin:auto;width:${c.pillW || 780}px;white-space:nowrap;text-align:center;background:linear-gradient(180deg,#FF9A5E,#FF6A2A);
 color:#0C1A40;border-radius:999px;font-size:50px;font-weight:700;padding:24px 0;box-shadow:0 14px 0 #B8461A,0 30px 50px rgba(0,0,0,.5)}
</style><body><div class="glow"></div><div class="grid"></div>
<div class="brand"><img src="${logo}">EUROPE KA STUDENT</div>
<div class="title">${c.title}</div>
<div class="e" style="left:50px;top:${c.e1Top || 760}px;transform:rotate(-14deg)">${c.e1}</div>
<div class="e" style="right:40px;top:${c.e2Top || 930}px;transform:rotate(12deg)">${c.e2}</div>
<div class="big">${c.big}</div>
<div class="card">${c.card}</div>
<div class="pill">${c.pill}</div></body>`;
(async () => {
  const list = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const c of list) {
    const tmp = path.resolve(c.out + '.html'); fs.writeFileSync(tmp, page(c));
    await p.goto('file://' + tmp); await p.waitForTimeout(500); fs.unlinkSync(tmp);
    await p.screenshot({ path: c.out, type: 'jpeg', quality: 92 });
  }
  await b.close();
})();
