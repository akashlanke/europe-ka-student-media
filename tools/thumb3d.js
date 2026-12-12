// Usage: node thumb3d.js out.jpg "Kicker" "Title line" "Orange word" "BIG" "small under big" "emoji1" "emoji2"
const { chromium } = require('playwright'); const fs=require('fs');
const [out,kick,t1,t2,big,small,e1,e2]=process.argv.slice(2);
const logo='data:image/png;base64,'+fs.readFileSync(__dirname+'/logo.png').toString('base64');
let ext=''; for(let i=1;i<=14;i++){ext+=`${i*1.1}px ${i*1.3}px 0 hsl(18,${80-i}%,${48-i*1.8}%),`;} ext+='0 30px 50px rgba(0,0,0,.55)';
const html=`<meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}
body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:P,'Noto Color Emoji';color:#fff;position:relative;background:radial-gradient(ellipse at 72% 45%,#2C52B8,#16306F 45%,#0A1636)}
.grid{position:absolute;left:-40%;right:-40%;bottom:-160px;height:520px;transform:perspective(600px) rotateX(64deg);background-image:linear-gradient(rgba(255,122,61,.35) 2px,transparent 2px),linear-gradient(90deg,rgba(255,122,61,.35) 2px,transparent 2px);background-size:90px 90px;-webkit-mask-image:linear-gradient(to top,#000 20%,transparent 90%)}
.l{position:absolute;left:60px;top:70px;width:640px}
.pill{display:inline-block;background:linear-gradient(180deg,#FF9A5E,#FF6A2A);color:#0C1A40;border-radius:999px;padding:8px 26px;font-size:34px;box-shadow:0 8px 0 #B8461A}
h1{font-size:74px;line-height:1.04;margin:26px 0 0;text-shadow:0 6px 0 #0a1530,0 18px 30px rgba(0,0,0,.5)}h1 b{color:#FF7A3D}
.big{position:absolute;right:50px;top:170px;font-size:150px;line-height:1;color:#FF8A4D;text-shadow:${ext};transform:perspective(900px) rotateY(-16deg) rotateX(6deg)}
.small{position:absolute;right:70px;top:350px;font-size:48px;text-shadow:0 4px 0 #0a1530}
.e{position:absolute;font-size:130px;filter:drop-shadow(0 20px 20px rgba(0,0,0,.5))}
img{position:absolute;left:60px;bottom:40px;width:90px;border-radius:50%}
</style><body><div class="grid"></div>
<div class="l"><span class="pill">${kick}</span><h1>${t1}<br><b>${t2}</b></h1></div>
<div class="big">${big}</div><div class="small">${small}</div>
<div class="e" style="right:420px;top:420px;transform:rotate(-12deg)">${e1}</div><div class="e" style="right:80px;top:470px;transform:rotate(10deg)">${e2}</div>
<img src="${logo}"></body>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});fs.writeFileSync(__dirname+'/t.html',html);
await p.goto('file://'+__dirname+'/t.html');await p.waitForTimeout(500);await p.screenshot({path:out,type:'jpeg',quality:90});await b.close();})();
