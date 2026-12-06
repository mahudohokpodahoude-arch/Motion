// Habillage de scène 1920x1080 (2 fenêtres) aux couleurs de l'affiche ZONE 242.
// Sorties : habillage_transparent.png (fenêtres transparentes, pour OBS) et habillage_apercu.png (fenêtres blanches).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const flame = fs.readFileSync(path.join(__dirname, '..', '..', 'zone242-vision', 'assets', 'icons', 'flame.svg'), 'utf8').replace(/<!--.*?-->/s, '');
const FR = [ // x, y (face), w, h(face)
  { x: 66, y: 116, w: 478, h: 800 },
  { x: 566, y: 116, w: 1288, h: 800 },
];
const holes = FR.map((f) => ({ x: f.x + 24, y: f.y + 24, w: f.w - 48, h: f.h - 36, r: 34 }));
const rr = (x, y, w, h, r) => `M${x + r} ${y}H${x + w - r}A${r} ${r} 0 0 1 ${x + w} ${y + r}V${y + h - r}A${r} ${r} 0 0 1 ${x + w - r} ${y + h}H${x + r}A${r} ${r} 0 0 1 ${x} ${y + h - r}V${y + r}A${r} ${r} 0 0 1 ${x + r} ${y}Z`;
const maskSvg = `<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080'><path fill='black' fill-rule='evenodd' d='M0 0H1920V1080H0Z ${holes.map((h) => rr(h.x, h.y, h.w, h.h, h.r)).join(' ')}'/></svg>`;
const maskUrl = 'data:image/svg+xml;utf8,' + encodeURIComponent(maskSvg);
const frames = FR.map((f, i) => { const h = holes[i]; return `
<div class="sh" style="left:${f.x + 20}px;top:${f.y + 34}px;width:${f.w}px;height:${f.h}px"></div>
<div class="lip" style="left:${f.x}px;top:${f.y + 22}px;width:${f.w}px;height:${f.h}px"></div>
<div class="face" style="left:${f.x}px;top:${f.y}px;width:${f.w}px;height:${f.h}px"></div>
<div class="hole" style="left:${h.x}px;top:${h.y}px;width:${h.w}px;height:${h.h}px"></div>`; }).join('');
const html = (preview) => `<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;background:transparent;overflow:hidden}
#scene{position:absolute;inset:0;${preview ? '' : `-webkit-mask-image:url("${maskUrl}");mask-image:url("${maskUrl}");`}}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 760px 520px at 20% 6%,rgba(255,110,40,.55) 0%,rgba(255,110,40,0) 100%),
 radial-gradient(ellipse 900px 240px at 0% 100%,rgba(255,154,26,.7) 0%,rgba(255,154,26,0) 100%),
 linear-gradient(180deg,#f2310c 0%,#ee2a0a 38%,#c41a06 76%,#8a1002 100%)}
.band{position:absolute;background:rgba(255,235,210,.10);transform:skewX(-8deg)}
.grain{position:absolute;inset:0;width:1920px;height:1080px;opacity:.8;mix-blend-mode:overlay}
.sh{position:absolute;border-radius:50px;background:#4a0900}
.lip{position:absolute;border-radius:50px;background:#b5340a}
.face{position:absolute;border-radius:50px;overflow:hidden;background:linear-gradient(135deg,#fff5ec 0%,#ffdcc2 55%,#f3ad88 100%)}
.hole{position:absolute;border-radius:34px;background:${preview ? '#fff' : 'transparent'};box-shadow:0 0 16px rgba(60,6,0,.55)}
.badge{position:absolute;left:1176px;top:90px;width:74px;height:58px;background:#0c0806;border:3px solid #fff1d6;box-shadow:6px 6px 0 #1a0300;display:flex;align-items:center;justify-content:center}
.badge svg{width:34px;height:34px;stroke:#ff8803;fill:#ff8803;fill-opacity:.55;stroke-width:2.2}
.logos{position:absolute;left:70px;top:962px;height:96px}
.zone{position:absolute;right:80px;top:990px;color:#fff1d6;font-family:Montserrat,sans-serif;font-weight:800;font-size:24px;letter-spacing:.2em;white-space:nowrap}
@font-face{font-family:Montserrat;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
</style></head><body><div id="scene">
<div class="bg"></div>
<div class="band" style="left:1130px;top:0;width:190px;height:116px"></div>
<div class="band" style="left:1410px;top:0;width:150px;height:116px;background:rgba(255,235,210,.14)"></div>
<div class="band" style="left:1600px;top:0;width:320px;height:116px"></div>
<div class="band" style="left:90px;top:944px;width:190px;height:136px;background:rgba(255,235,210,.08)"></div>
<div class="band" style="left:350px;top:944px;width:200px;height:136px;background:rgba(255,235,210,.07)"></div>
<div class="band" style="left:640px;top:944px;width:260px;height:136px;background:rgba(255,235,210,.08)"></div>
<svg class="grain" viewBox="0 0 1920 1080"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
${frames}
<div class="badge">${flame}</div>
<img class="logos" src="${A('logos_milmo_zone242_blanc.png')}">
<div class="zone">ZONE 242 · SIKÈCODJI</div>
</div></body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const [prev, name] of [[false, 'habillage_transparent.png'], [true, 'habillage_apercu.png']]) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html(prev));
    const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
    await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(__dirname, name), omitBackground: !prev });
    fs.unlinkSync(tmp);
  }
  await b.close(); console.log('OK');
})();
