// Miniature v2 : rendu cinématographique sobre. Usage : NODE_PATH=$(npm root -g) node build2.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const f = (n) => 'file://' + path.join(__dirname, n);
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1280px;height:720px;position:relative;overflow:hidden;font-family:M,sans-serif;color:#fff;background:#0d0206}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 46% 78% at 76% 46%, rgba(255,150,50,.62) 0%, rgba(214,70,28,.40) 38%, rgba(120,20,20,0) 74%),
 radial-gradient(ellipse 70% 90% at 0% 100%, rgba(150,18,34,.55) 0%, rgba(150,18,34,0) 70%),
 linear-gradient(115deg,#1b0409 0%,#2b0710 48%,#14030a 100%)}
.rays{position:absolute;inset:-20%;background:conic-gradient(from 200deg at 76% 44%,rgba(255,190,110,0) 0deg,rgba(255,190,110,.20) 9deg,rgba(255,190,110,0) 20deg,rgba(255,190,110,.14) 33deg,rgba(255,190,110,0) 46deg,rgba(255,190,110,.18) 60deg,rgba(255,190,110,0) 76deg);filter:blur(10px);mix-blend-mode:screen}
.bk{position:absolute;border-radius:50%;filter:blur(6px);mix-blend-mode:screen}
.rim{position:absolute;right:-10px;bottom:-84px;width:742px;filter:blur(16px) brightness(2.2) sepia(1) saturate(7) hue-rotate(-18deg);opacity:.7;transform:scale(1.015)}
.photo{position:absolute;right:-10px;bottom:-84px;width:742px;filter:sepia(.28) saturate(1.1) contrast(1.05) brightness(.97)}
.fadeb{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,rgba(13,2,6,0),rgba(13,2,6,.88))}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 85% 95% at 55% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%)}
.grain{position:absolute;inset:0;width:1280px;height:720px;opacity:.5;mix-blend-mode:overlay;pointer-events:none}
.logo{position:absolute;left:56px;top:40px;height:74px}
.line{position:absolute;left:56px;white-space:nowrap;line-height:1}
.kick{top:160px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:19px;letter-spacing:.34em;color:#ffb347}
.kick:before{content:"";width:46px;height:3px;background:#ffb347}
.t1{top:206px;font-weight:700;font-size:44px;letter-spacing:.02em;text-transform:uppercase}
.t2{top:252px;font-weight:900;font-size:112px;letter-spacing:-.005em;text-transform:uppercase;text-shadow:0 8px 30px rgba(0,0,0,.45)}
.t3{top:372px;font-weight:600;font-size:27px;letter-spacing:.16em;text-transform:uppercase;color:#f0dcc4}
.yr{top:408px;font-weight:900;color:transparent;background:linear-gradient(180deg,#fff3cf 0%,#ffc552 36%,#ec8a10 68%,#a44a06 100%);-webkit-background-clip:text;background-clip:text;transform-origin:left top;letter-spacing:-.02em;filter:drop-shadow(0 10px 22px rgba(0,0,0,.5))}
.date{bottom:34px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:23px;letter-spacing:.14em;text-transform:uppercase}
.date i{display:block;width:2px;height:24px;background:#ffb347}
.date b{color:#ffb347;font-weight:800}
</style></head><body>
<div class="bg"></div><div class="rays"></div>
<div class="bk" style="left:700px;top:90px;width:70px;height:70px;background:rgba(255,170,80,.28)"></div>
<div class="bk" style="left:1130px;top:60px;width:44px;height:44px;background:rgba(255,190,110,.30)"></div>
<div class="bk" style="left:1010px;top:560px;width:90px;height:90px;background:rgba(255,120,50,.22)"></div>
<div class="bk" style="left:620px;top:470px;width:36px;height:36px;background:rgba(255,200,120,.25)"></div>
<img class="rim" src="${f('amos_photo_soft.png')}">
<img class="photo" src="${f('amos_photo_soft.png')}">
<div class="fadeb"></div><div class="vig"></div>
<img class="logo" src="${A('zone242_wordmark_blanc.png')}">
<div class="line kick">SÉMINAIRE PROPHÉTIQUE &amp; SAINTE CÈNE</div>
<div class="line t1">S'apprêter à</div>
<div class="line t2">entendre</div>
<div class="line t3">ce que Dieu dit pour</div>
<div class="line yr" id="y">2027</div>
<div class="line date"><span>Dimanche 6 décembre</span><i></i><b>8H45</b><i></i><span>Zone 242</span></div>
<svg class="grain" viewBox="0 0 1280 720"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.8 -.5"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
<script>
document.fonts.ready.then(()=>{
  const e=document.getElementById('y'); e.style.fontSize='100px'; const w=e.scrollWidth;
  const fs=100*560/w; e.style.fontSize=fs+'px'; e.style.transform='scaleY(1.18)'; document.body.dataset.ok=1;
});
</script>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  for (const [dsf, name] of [[2, 'miniature_v2_2560x1440.png'], [1, 'miniature_v2_1280x720.png']]) {
    const pg = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: dsf });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]');
    await pg.screenshot({ path: path.join(__dirname, name) });
  }
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
