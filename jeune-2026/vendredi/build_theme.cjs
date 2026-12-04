// Affiche « Autel contre Autel » v2 : le thème en grandes lettres orange derrière l'Apôtre.
// Usage : NODE_PATH=$(npm root -g) node build_theme.cjs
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
.layer{position:absolute;inset:0;width:1600px;height:2000px}
.theme{position:absolute;left:340px;width:920px;font-weight:900;text-transform:uppercase;white-space:nowrap;line-height:1;color:#ff8803;
 -webkit-text-stroke:7px #fff1d6;paint-order:stroke fill;transform-origin:left top;
 filter:drop-shadow(0 0 26px rgba(255,241,214,.55)) drop-shadow(0 10px 0 rgba(150,50,0,.14))}
.t{position:absolute;left:0;width:1600px;text-align:center;color:#f8fafc;text-transform:uppercase;white-space:nowrap;line-height:1}
.l1{top:1398px;font-weight:900;font-size:150px;letter-spacing:.03em}
.l2{top:1548px;font-weight:900;font-size:96px;letter-spacing:.02em}
.l3{top:1646px;font-weight:800;font-size:44px;letter-spacing:.09em}
.bar{position:absolute;left:184px;width:1232px;top:1697px;height:97px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:600;font-size:31px;white-space:nowrap}
.bar b{font-weight:800}.bar i{font-style:normal;margin:0 16px;font-weight:400}
.dot{position:absolute;left:356.5px;top:1348.5px;width:33px;height:33px;border-radius:50%;background:#fff}
.big{position:absolute;color:#0b0705;font-weight:900;font-size:112px;line-height:1;transform:scaleX(.6);transform-origin:left top;white-space:nowrap;letter-spacing:-.01em}
.small{position:absolute;color:#0b0705;font-weight:800;line-height:1;transform:scaleX(.62);white-space:nowrap}
.who{position:absolute;left:358px;top:772px;color:#0b0705}
.who .role{position:absolute;left:0;top:176px;transform:rotate(-90deg);transform-origin:left top;font-weight:700;font-size:34px;white-space:nowrap;line-height:1}
.who .role:before{content:"";position:absolute;left:-34px;top:20px;width:11px;height:11px;border-radius:50%;background:#0b0705}
.who .nm{position:absolute;left:62px;top:0;font-weight:900;font-size:112px;line-height:.9;transform:scaleX(.6);transform-origin:left top;white-space:nowrap}
</style></head><body>
<img class="layer" src="${f('bg_clean.png')}">
<div class="theme" id="a1">Autel</div>
<div class="theme" id="a2">Contre Autel</div>
<img class="layer" src="${f('photo_layer.png')}">
<div class="who"><div class="role">Apôtre</div><div class="nm">AMOS<br>ELITE</div></div>
<div class="t l1">Soirée</div>
<div class="t l2">prophétique</div>
<div class="t l3">Liens générationnels</div>
<div class="dot"></div>
<div class="big" style="left:168px;top:1208px">04 DEC</div>
<div class="small" style="right:1245px;top:1312px;font-size:64px;transform-origin:right top">2026</div>
<div class="big" style="left:1262px;top:1202px">19H45</div>
<div class="small" style="left:1262px;top:1318px;font-size:52px;transform-origin:left top">VENDREDI</div>
<div class="bar"><span>Ce <b>vendredi à 19h45</b> (en présentiel)</span><i>|</i><span>Jour 3 des 12 jours de jeûne</span></div>
<script>
function fit(id, w, h, top){
  const e=document.getElementById(id); e.style.width='max-content'; e.style.fontSize='100px'; e.style.top='0px';
  const bw=e.scrollWidth, fs=100*w/bw; e.style.fontSize=fs+'px';
  const cap=fs*0.70; e.style.transform='scale(1,'+(h/cap)+')';
  // la capitale démarre ~0.15em sous le haut de la boîte : on aligne le haut visuel sur 'top'
  e.style.top=(top - fs*0.15*(h/cap))+'px';
}
document.fonts.ready.then(()=>{ fit('a1',920,272,122); fit('a2',920,80,404); document.body.dataset.ok=1; });
</script>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  for (const [dsf, name] of [[1.84, 'autel_contre_autel_v2_HD.png'], [0.675, 'autel_contre_autel_v2_1080x1350.png']]) {
    const pg = await b.newPage({ viewport: { width: 1600, height: 2000 }, deviceScaleFactor: dsf });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]');
    await pg.screenshot({ path: path.join(__dirname, name) });
  }
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
