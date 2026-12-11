const { chromium } = require('playwright'); const fs=require('fs');
const logo='data:image/png;base64,'+fs.readFileSync(__dirname+'/../assets/logo.png').toString('base64');
const base=`<meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf);font-weight:400}
*{box-sizing:border-box}body{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';word-spacing:normal;text-align-last:auto;position:relative;overflow:hidden}
.wm{position:absolute;bottom:40px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:30px;letter-spacing:1px}
.wm img{width:56px;height:56px;border-radius:50%}
</style>`;
const wm=(c)=>`<div class="wm" style="color:${c}"><img src="${logo}">@europe_ka_student</div>`;
const memes={
"Meme 1 mom chat":`${base}<body style="background:#ECE5DD">
<div style="background:#0C1A40;color:#fff;padding:70px 60px 40px;font-size:44px;font-weight:700">Mummy 💛 <span style="font-weight:400;font-size:30px;opacity:.7">online</span></div>
<div style="padding:50px 50px 0;display:flex;flex-direction:column;gap:30px;font-size:46px">
<div style="align-self:flex-start;background:#fff;padding:26px 34px;border-radius:30px 30px 30px 6px;max-width:80%">Beta khana khaya? 🥺</div>
<div style="align-self:flex-end;background:#FFE3D3;padding:26px 34px;border-radius:30px 30px 6px 30px;max-width:80%">Haan mummy, healthy khana kha raha hoon 😇</div>
<div style="align-self:center;margin-top:40px;background:#0C1A40;color:#FF7A3D;font-weight:700;padding:20px 40px;border-radius:20px;font-size:40px">Meanwhile, reality:</div>
<div style="align-self:center;text-align:center;font-size:150px;line-height:1.1">🍝🍝🍝<br>🍝🍝🍝</div>
<div style="align-self:center;font-weight:700;color:#0C1A40;font-size:44px">Pasta. 6th day in a row.</div></div>${wm('#0C1A40')}</body>`,
"Meme 2 euro to rupee":`${base}<body style="background:linear-gradient(160deg,#0C1A40,#22409A);color:#fff;text-align:center">
<div style="padding:130px 70px 0;font-size:56px;font-weight:700;line-height:1.25">Every international student in their first month:</div>
<div style="margin:70px auto 0;width:860px;background:rgba(255,255,255,.08);border:3px solid #FF7A3D;border-radius:40px;padding:50px">
<div style="font-size:60px;font-weight:500">Coffee: <b style="color:#FF7A3D">€3</b></div>
<div style="font-size:44px;opacity:.85;margin-top:24px">= lagbhag ₹300?! ☕😳</div>
<div style="font-size:60px;font-weight:500;margin-top:50px">Bus ticket: <b style="color:#FF7A3D">€2</b></div>
<div style="font-size:44px;opacity:.85;margin-top:24px">= lagbhag ₹200! 🚌😭</div></div>
<div style="margin-top:70px;font-size:50px;font-weight:700">"Main paidal hi chala jaata hoon" 🚶‍♂️</div>${wm('#fff')}</body>`,
"Meme 3 expectation reality":`${base}<body style="background:#fff;color:#0C1A40">
<div style="display:flex;height:1150px">
<div style="flex:1;background:#E9EEFB;display:flex;flex-direction:column;align-items:center;padding:110px 30px 0;text-align:center">
<div style="font-weight:700;font-size:52px">Expectation</div><div style="font-size:200px;margin:60px 0 40px">🗼✨</div>
<div style="font-size:42px;font-weight:500;line-height:1.35">Weekends in Paris,<br>cafés in Rome,<br>Europe trips</div></div>
<div style="flex:1;background:#0C1A40;color:#fff;display:flex;flex-direction:column;align-items:center;padding:110px 30px 0;text-align:center">
<div style="font-weight:700;font-size:52px;color:#FF7A3D">Reality</div><div style="font-size:200px;margin:60px 0 40px">📄⏳</div>
<div style="font-size:42px;font-weight:500;line-height:1.35">Permesso di soggiorno<br>queue at 7 AM,<br>3rd time this month</div></div></div>${wm('#0C1A40')}</body>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [n,h] of Object.entries(memes)){fs.writeFileSync('t.html',h);await p.goto('file://'+process.cwd()+'/t.html');await p.waitForTimeout(400);await p.screenshot({path:n+'.png'});}
await b.close();})();
