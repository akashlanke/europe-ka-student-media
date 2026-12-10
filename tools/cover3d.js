const { chromium } = require('playwright'); const fs=require('fs');
const logo='data:image/png;base64,'+fs.readFileSync('logo.png').toString('base64');
let ext=''; for(let i=1;i<=18;i++){ext+=`${i*1.2}px ${i*1.5}px 0 hsl(18,${80-i}%,${48-i*1.6}%),`;} ext+='0 40px 60px rgba(0,0,0,.55)';
let wext=''; for(let i=1;i<=8;i++){wext+=`${i*0.8}px ${i}px 0 #0a1530,`;} wext+='0 18px 30px rgba(0,0,0,.5)';
const html=`<meta charset="utf-8"><style>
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
.title{position:absolute;top:330px;width:100%;text-align:center;font-size:96px;line-height:1.08;font-weight:700;text-shadow:${wext};
 transform:perspective(900px) rotateX(12deg)}
.title b{color:#FF7A3D}
.big{position:absolute;top:640px;width:100%;text-align:center;font-size:400px;font-weight:700;line-height:1;color:#FF8A4D;
 text-shadow:${ext};transform:perspective(1000px) rotateY(-14deg) rotateX(8deg)}
.e{position:absolute;font-size:190px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.5))}
.card{position:absolute;top:1230px;left:140px;right:140px;padding:34px;border-radius:40px;text-align:center;
 background:linear-gradient(145deg,rgba(255,255,255,.22),rgba(255,255,255,.06));border:3px solid rgba(255,255,255,.35);
 box-shadow:0 30px 60px rgba(0,0,0,.45), inset 0 2px 0 rgba(255,255,255,.4);font-size:54px;white-space:nowrap;font-weight:700;
 transform:perspective(900px) rotateX(18deg)}
.pill{position:absolute;top:1480px;left:0;right:0;margin:auto;width:780px;white-space:nowrap;text-align:center;background:linear-gradient(180deg,#FF9A5E,#FF6A2A);
 color:#0C1A40;border-radius:999px;font-size:50px;font-weight:700;padding:24px 0;box-shadow:0 14px 0 #B8461A,0 30px 50px rgba(0,0,0,.5)}
</style><body><div class="glow"></div><div class="grid"></div>
<div class="brand"><img src="${logo}">EUROPE KA STUDENT</div>
<div class="title">Padhai ke saath<br><b>KAAM?</b></div>
<div class="e" style="left:60px;top:760px;transform:rotate(-14deg)">💼</div>
<div class="e" style="right:50px;top:930px;transform:rotate(12deg)">⏰</div>
<div class="big">20h</div>
<div class="card">har hafte · 100% LEGAL ✅</div>
<div class="pill">🇮🇹 Italy vs Germany 🇩🇪</div></body>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});fs.writeFileSync('t3.html',html);
await p.goto('file://'+process.cwd()+'/t3.html');await p.waitForTimeout(500);await p.screenshot({path:'cover-work-hours-reel-3d.jpg',type:'jpeg',quality:92});await b.close();})();
