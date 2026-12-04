// Affiche « Autel contre Autel » : fond de l'affiche d'origine (textes effacés) + textes recomposés.
// Usage : NODE_PATH=$(npm root -g) node build.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const f = (n) => 'file://' + path.join(__dirname, n);
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1600px;height:2000px;position:relative;overflow:hidden;font-family:M,sans-serif}
.bg{position:absolute;inset:0;width:1600px;height:2000px}
.t{position:absolute;left:0;width:1600px;text-align:center;color:#f8fafc;text-transform:uppercase;white-space:nowrap;line-height:1}
.l1{top:1400px;font-weight:900;font-size:168px;letter-spacing:.015em}
.l2{top:1556px;font-weight:900;font-size:82px;letter-spacing:.03em}
.l3{top:1633px;font-weight:800;font-size:50px;letter-spacing:.09em}
.bar{position:absolute;left:184px;width:1232px;top:1697px;height:97px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:600;font-size:31px;white-space:nowrap}
.bar b{font-weight:800}.bar i{font-style:normal;margin:0 16px;font-weight:400}
.dot{position:absolute;left:356.5px;top:1348.5px;width:33px;height:33px;border-radius:50%;background:#fff}
.big{position:absolute;color:#0b0705;font-weight:900;font-size:112px;line-height:1;transform:scaleX(.6);transform-origin:left top;white-space:nowrap;letter-spacing:-.01em}
.small{position:absolute;color:#0b0705;font-weight:800;line-height:1;transform:scaleX(.62);white-space:nowrap}
</style></head><body>
<img class="bg" src="${f('bg_patched.png')}">
<div class="t l1">Autel</div>
<div class="t l2">contre autel</div>
<div class="t l3">Soirée prophétique</div>
<div class="dot"></div>
<div class="big" style="left:168px;top:1208px">04 DEC</div>
<div class="small" style="right:1245px;top:1312px;font-size:64px;transform-origin:right top">2026</div>
<div class="big" style="left:1262px;top:1202px">19H45</div>
<div class="small" style="left:1262px;top:1318px;font-size:52px;transform-origin:left top">VENDREDI</div>
<div class="bar"><span>Ce <b>vendredi à 19h45</b> (en présentiel)</span><i>|</i><span>Jour 3 des 12 jours de jeûne</span></div>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1600, height: 2000 }, deviceScaleFactor: 1.84 });
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: path.join(__dirname, 'autel_contre_autel_HD.png') });
  const pg2 = await b.newPage({ viewport: { width: 1600, height: 2000 }, deviceScaleFactor: 0.675 });
  await pg2.goto('file://' + tmp); await pg2.evaluate(() => document.fonts.ready);
  await pg2.screenshot({ path: path.join(__dirname, 'autel_contre_autel_1080x1350.png') });
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
