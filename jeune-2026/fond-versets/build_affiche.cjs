// Fonds 1920x1080 fidèles à l'affiche officielle du jeûne (rouge grainé, lueur crème, traînées orange) — centre sombre pour texte blanc.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const page = (logos, sample) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:#f4202a}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 980px 560px at 50% 50%,rgba(190,14,26,.55) 0%,rgba(190,14,26,.28) 55%,rgba(190,14,26,0) 100%),
 radial-gradient(ellipse 1500px 980px at 50% 46%,rgba(255,200,150,0) 52%,rgba(255,196,140,.50) 80%,rgba(255,236,205,.85) 100%),
 radial-gradient(ellipse 900px 230px at 0% 100%,rgba(255,154,26,.9) 0%,rgba(255,154,26,0) 100%),
 radial-gradient(ellipse 700px 200px at 100% 100%,rgba(255,120,30,.65) 0%,rgba(255,120,30,0) 100%),
 linear-gradient(180deg,#ff2733 0%,#f5222b 55%,#e8161f 100%)}
svg.fx{position:absolute;left:0;top:0}
.streak{position:absolute;left:-120px;top:760px;width:1000px;height:130px;transform:rotate(-8deg);background:linear-gradient(90deg,rgba(255,170,60,0),rgba(255,176,70,.85),rgba(255,170,60,0));filter:blur(26px)}
.v1,.v2{position:absolute;top:640px;height:420px;width:8px;background:linear-gradient(180deg,rgba(255,140,40,0),rgba(255,160,60,.55),rgba(255,140,40,0));filter:blur(3px)}
.grain{position:absolute;inset:0;width:1920px;height:1080px;mix-blend-mode:overlay;pointer-events:none}
.logos{position:absolute;left:84px;top:40px;width:230px}
.v{position:absolute;left:210px;right:210px;top:300px;text-align:center;color:#fff;font-weight:800;font-size:68px;line-height:1.3;text-shadow:0 4px 18px rgba(80,0,10,.35)}
.r{position:absolute;left:0;right:0;top:700px;text-align:center;color:#fff;font-weight:900;font-size:40px;letter-spacing:.14em;text-transform:uppercase}
</style></head><body>
<div class="bg"></div><div class="streak"></div>
<div class="v1" style="left:1420px"></div><div class="v2" style="left:1500px;opacity:.7"></div>
<svg class="fx" width="1920" height="1080"><defs><filter id="bl"><feGaussianBlur stdDeviation="14"/></filter></defs>
 <path d="M -100 520 Q 960 -330 2020 560" fill="none" stroke="#fff1d6" stroke-width="44" opacity=".42" filter="url(#bl)"/>
 <path d="M 120 330 Q 860 40 1520 210" fill="none" stroke="#ffd7a3" stroke-width="22" opacity=".28" filter="url(#bl)"/></svg>
<svg class="grain" viewBox="0 0 1920 1080" style="opacity:.95"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="5"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.4 -.6"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
${logos ? `<img class="logos" src="${A('logos_milmo_zone242_blanc.png')}">` : ''}
${sample ? `<div class="v">«&nbsp;Mettez en pratique la parole, et ne vous bornez pas à l’écouter, en vous trompant vous-mêmes par de faux raisonnements.&nbsp;»</div><div class="r">Jacques 1.22</div>` : ''}
</body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const [file, logos, sample] of [
    ['fond_versets_affiche_1920x1080.png', false, false],
    ['fond_versets_affiche_logos_1920x1080.png', true, false],
    ['exemple_verset_affiche.png', true, true]]) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, page(logos, sample));
    const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(__dirname, file) }); await pg.close();
  }
  await b.close(); fs.unlinkSync(path.join(__dirname, '_t.html')); console.log('OK');
})();
