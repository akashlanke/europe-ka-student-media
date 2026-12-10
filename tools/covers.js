const { chromium } = require('playwright'); const fs=require('fs');
const logo='data:image/png;base64,'+fs.readFileSync('logo.png').toString('base64');
const css=`<meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf);font-weight:500}
*{box-sizing:border-box}body{margin:0;font-family:P;color:#fff;background:linear-gradient(160deg,#0C1A40,#22409A);overflow:hidden;position:relative}
.brand{position:absolute;display:flex;align-items:center;gap:16px;font-weight:700;letter-spacing:1px}
.brand img{border-radius:50%}
.o{color:#FF7A3D}.pill{display:inline-block;background:#FF7A3D;color:#0C1A40;border-radius:999px;font-weight:700}
</style>`;
const covers={
"cover-work-hours-reel":{w:1080,h:1920,html:`${css}<body style="width:1080px;height:1920px">
<div class="brand" style="top:110px;left:70px;font-size:40px"><img src="${logo}" width="84">EUROPE KA STUDENT</div>
<div style="position:absolute;top:520px;left:0;right:0;text-align:center">
<div style="font-size:92px;font-weight:700;line-height:1.1">Padhai ke saath<br><span class="o">KAAM?</span></div>
<div style="font-size:240px;font-weight:700;line-height:1;margin-top:60px" class="o">20h</div>
<div style="font-size:70px;font-weight:700">har hafte, LEGAL ✅</div>
<div class="pill" style="font-size:52px;padding:22px 54px;margin-top:70px">Italy vs Germany</div></div></body>`},
"thumb-work-hours-youtube":{w:1280,h:720,html:`${css}<body style="width:1280px;height:720px">
<div style="position:absolute;top:70px;left:70px;width:700px">
<div class="pill" style="font-size:40px;padding:10px 32px">STUDENT JOBS</div>
<div style="font-size:80px;font-weight:700;line-height:1.05;margin-top:30px">Padhai ke saath <span class="o">kaam?</span></div>
<div style="font-size:50px;font-weight:500;color:#B2C0E4;margin-top:24px">Italy vs Germany rules</div></div>
<div style="position:absolute;right:70px;top:150px;text-align:center"><div class="o" style="font-size:220px;font-weight:700;line-height:1">20h</div>
<div style="font-size:48px;font-weight:700">per week</div></div>
<img src="${logo}" width="120" style="position:absolute;right:60px;bottom:40px;border-radius:50%"></body>`}};
(async()=>{const b=await chromium.launch();for(const [n,c] of Object.entries(covers)){const p=await b.newPage({viewport:{width:c.w,height:c.h}});fs.writeFileSync('t.html',c.html);await p.goto('file://'+process.cwd()+'/t.html');await p.waitForTimeout(400);await p.screenshot({path:n+'.jpg',type:'jpeg',quality:92});await p.close();}await b.close();})();
