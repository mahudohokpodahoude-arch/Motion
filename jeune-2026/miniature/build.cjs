// Miniature 16:9 du culte du dimanche 6 décembre (séminaire prophétique + Sainte Cène).
// Usage : NODE_PATH=$(npm root -g) node build.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const f = (n) => 'file://' + path.join(__dirname, n);
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const V = (n) => 'file://' + path.join(__dirname, '..', 'vendredi', n);
const flame = fs.readFileSync(path.join(__dirname, '..', '..', 'zone242-vision', 'assets', 'icons', 'flame.svg'), 'utf8').replace(/<!--.*?-->/s, '');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1280px;height:720px;position:relative;overflow:hidden;font-family:M,sans-serif;background:#f4202a}
.bg{position:absolute;left:0;top:-48px;width:1280px}
.scrim{position:absolute;inset:0;background:linear-gradient(90deg,rgba(140,6,16,.82) 0%,rgba(150,10,20,.6) 34%,rgba(150,10,20,.18) 58%,rgba(150,10,20,0) 72%);-webkit-mask-image:linear-gradient(180deg,transparent 0,transparent 120px,#000 175px);mask-image:linear-gradient(180deg,transparent 0,transparent 120px,#000 175px)}
.num{position:absolute;left:52px;white-space:nowrap;font-weight:900;color:#ff8803;line-height:1;transform-origin:left top;
 -webkit-text-stroke:5px #fff1d6;paint-order:stroke fill;letter-spacing:-.03em;
 filter:drop-shadow(0 0 22px rgba(255,241,214,.6)) drop-shadow(0 8px 0 rgba(150,50,0,.16))}
.photo{position:absolute;right:-24px;bottom:-96px;width:700px}
.kick{position:absolute;left:56px;top:166px;display:flex;align-items:center;gap:12px;color:#fff1d6;font-weight:800;font-size:21px;letter-spacing:.16em;white-space:nowrap;background:#0c0806;padding:8px 18px 8px 14px}
.kick svg{width:28px;height:28px;stroke:#ffb347;fill:#ff8803;fill-opacity:.55;stroke-width:2.2}
.w{position:absolute;left:56px;color:#fff;font-weight:900;text-transform:uppercase;white-space:nowrap;line-height:1;text-shadow:0 5px 0 rgba(120,0,10,.3)}
.l1{top:218px;font-size:62px;letter-spacing:.01em}
.l2{top:278px;font-size:104px;letter-spacing:.005em}
.l3{top:390px;font-size:34px;font-weight:800;letter-spacing:.06em}
.date{position:absolute;left:56px;bottom:30px;background:#ff8803;color:#150400;font-weight:900;font-size:31px;padding:12px 24px;white-space:nowrap;letter-spacing:.01em}
.date b{font-weight:900}
</style></head><body>
<img class="bg" src="${V('bg_clean.png')}">
<div class="scrim"></div>
<div class="num" id="n">2027</div>
<img class="photo" src="${f('amos_photo_crop.png')}">
<div class="kick">${flame}<span>SÉMINAIRE PROPHÉTIQUE · SAINTE CÈNE</span></div>
<div class="w l1">S'apprêter à</div>
<div class="w l2">entendre</div>
<div class="w l3">ce que Dieu dit pour</div>
<div class="date">DIM. 6 DÉCEMBRE · 8H45</div>
<script>
document.fonts.ready.then(()=>{
  const e=document.getElementById('n'); e.style.fontSize='100px'; const w=e.scrollWidth;
  const fs=100*600/w; e.style.fontSize=fs+'px';
  const h=170, cap=fs*.7; e.style.transform='scaleY('+(h/cap)+')';
  e.style.top=(446-fs*.15*(h/cap))+'px'; document.body.dataset.ok=1;
});
</script>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  for (const [dsf, name] of [[2, 'miniature_culte_6dec_2560x1440.png'], [1, 'miniature_culte_6dec_1280x720.png']]) {
    const pg = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: dsf });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]');
    await pg.screenshot({ path: path.join(__dirname, name) });
  }
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
