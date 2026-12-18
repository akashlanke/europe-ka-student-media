// node render.js spec.json -> writes step PNGs listed in spec
const { chromium } = require('playwright'); const fs = require('fs');
const spec = JSON.parse(fs.readFileSync(process.argv[2]));
const logo = 'data:image/png;base64,' + fs.readFileSync('/home/claude/europe-ka-student-media/assets/logo.png').toString('base64');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let k = 1; k <= spec.steps; k++) {
    let hide = ''; for (let j = k + 1; j <= spec.steps; j++) hide += `.s${j}{visibility:hidden}`;
    const html = spec.html.replace('/*HIDE*/', hide).replace(/LOGO/g, logo);
    fs.writeFileSync('t.html', html); await p.goto('file://' + process.cwd() + '/t.html'); await p.waitForTimeout(400);
    await p.screenshot({ path: `${spec.name}_${k}.png` });
  }
  await b.close();
})();
