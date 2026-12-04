// Affiche « Autel contre Autel » v2 : le thème en grandes lettres orange derrière l'Apôtre.
// Usage : NODE_PATH=$(npm root -g) node build_theme.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const f = (n) => 'file://' + path.join(__dirname, n);
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const flame = fs.readFileSync(path.join(__dirname,'..','..','zone242-vision','assets','icons','flame.svg'),'utf8').replace(/<!--.*?-->/s,'');
let html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1600px;height:2000px;position:relative;overflow:hidden;font-family:M,sans-serif}
.layer{position:absolute;inset:0;width:1600px;height:2000px}
.theme{position:absolute;left:340px;width:920px;font-weight:900;text-transform:uppercase;white-space:nowrap;line-height:1;color:#ff8803;
 -webkit-text-stroke:7px #fff1d6;paint-order:stroke fill;transform-origin:left top;
 filter:drop-shadow(0 0 26px rgba(255,241,214,.55)) drop-shadow(0 10px 0 rgba(150,50,0,.14))}
.theme.out{color:#ff8803;-webkit-text-stroke:15px #ff8803;paint-order:stroke fill;
 filter:drop-shadow(0 0 22px rgba(255,241,214,.8)) drop-shadow(0 0 4px rgba(255,255,255,.6))}
.theme.in{color:#ffe9c2;-webkit-text-stroke:0;filter:none}
.tag{position:absolute;left:570px;top:286px;width:440px;height:58px;background:#0c0806;transform:rotate(-4deg) skewX(-8deg);
 display:flex;align-items:center;justify-content:center;gap:22px;box-shadow:0 10px 0 rgba(150,50,0,.25),0 0 30px rgba(255,200,120,.5)}
.tag span{color:#fff1d6;font-weight:900;font-size:40px;letter-spacing:.3em;margin-right:-.3em;line-height:1}
.tag svg{width:36px;height:36px;stroke:#ff8803;fill:#ff8803;fill-opacity:.35;stroke-width:2.2}
.sp{position:absolute;border-radius:50%;background:#ffb347;filter:blur(1.5px);box-shadow:0 0 14px 4px rgba(255,150,40,.7)}
.kick{position:absolute;left:0;width:1600px;top:1440px;display:flex;align-items:center;justify-content:center;gap:26px;color:#fff;transform:rotate(-2deg)}
.kick span{font-weight:800;font-size:60px;letter-spacing:.5em;margin-right:-.5em;text-transform:uppercase;line-height:1;text-shadow:0 4px 0 rgba(120,0,10,.35)}
.kick i{display:block;width:150px;height:6px;background:linear-gradient(90deg,rgba(255,255,255,0),#fff1d6)}
.kick i:last-child{background:linear-gradient(90deg,#fff1d6,rgba(255,255,255,0))}
.kick svg{width:52px;height:52px;stroke:#ffb347;fill:#ff8803;fill-opacity:.55;stroke-width:2.2;filter:drop-shadow(0 0 10px rgba(255,160,40,.8))}
.theme.pro{color:#fff;-webkit-text-stroke:0;paint-order:normal;filter:drop-shadow(0 8px 0 rgba(110,0,12,.45));
 text-shadow:1px 1px 0 #ff8803,2px 2px 0 #ff8803,3px 3px 0 #ff8803,4px 4px 0 #ff8803,5px 5px 0 #ff8803,6px 6px 0 #ff8803,7px 7px 0 #ff8803,8px 8px 0 #ff8803,9px 9px 0 #ff8803,10px 10px 0 #ff8803,11px 11px 0 #ff7a00,12px 12px 0 #ff7a00}
.t{position:absolute;left:0;width:1600px;text-align:center;color:#f8fafc;text-transform:uppercase;white-space:nowrap;line-height:1}
.l1{top:1448px;font-weight:900;font-size:184px;letter-spacing:.03em}
.l2{top:1640px;font-weight:900;font-size:112px;letter-spacing:.02em}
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
<div class="theme out" id="a2">Autel</div>
<div class="theme in" id="a3">Autel</div>
<div class="sp" style="left:312px;top:236px;width:10px;height:10px"></div>
<div class="sp" style="left:1236px;top:204px;width:7px;height:7px"></div>
<div class="sp" style="left:1290px;top:318px;width:12px;height:12px"></div>
<div class="sp" style="left:286px;top:420px;width:8px;height:8px"></div>
<div class="sp" style="left:1120px;top:112px;width:6px;height:6px"></div>
<div class="sp" style="left:536px;top:148px;width:5px;height:5px"></div>
<div class="tag">__FLAME__<span>CONTRE</span>__FLAME__</div>
<img class="layer" src="${f('photo_layer.png')}">
<div class="who"><div class="role">Apôtre</div><div class="nm">AMOS<br>ELITE</div></div>
<div class="kick"><i></i>__FLAME__<span>Soirée</span>__FLAME__<i></i></div>
<div class="theme pro" id="pro">Prophétique</div>
<div class="dot"></div>
<div class="big" style="left:168px;top:1208px">04 DEC</div>
<div class="small" style="right:1245px;top:1312px;font-size:64px;transform-origin:right top">2026</div>
<div class="big" style="left:1262px;top:1202px">19H45</div>
<div class="small" style="left:1262px;top:1318px;font-size:52px;transform-origin:left top">VENDREDI</div>
<script>
function fit(id, w, h, top, left, rot){
  const e=document.getElementById(id); e.style.width='max-content'; e.style.fontSize='100px'; e.style.top='0px';
  const bw=e.scrollWidth, fs=100*w/bw; e.style.fontSize=fs+'px';
  const cap=fs*0.70; e.style.left=left+'px'; e.style.transform='rotate('+rot+'deg) scale(1,'+(h/cap)+')';
  // la capitale démarre ~0.15em sous le haut de la boîte : on aligne le haut visuel sur 'top'
  e.style.top=(top - fs*0.15*(h/cap))+'px';
}
document.fonts.ready.then(()=>{ fit('a1',700,172,108,318,-3); fit('a2',700,138,346,578,-3); fit('a3',700,138,346,578,-3); fit('pro',1100,150,1590,250,-2); document.body.dataset.ok=1; });
</script>
</body></html>`;
html = html.split('__FLAME__').join(flame);
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  for (const [dsf, name] of [[1.84, 'autel_contre_autel_v3_HD.png'], [0.675, 'autel_contre_autel_v3_1080x1350.png']]) {
    const pg = await b.newPage({ viewport: { width: 1600, height: 2000 }, deviceScaleFactor: dsf });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]');
    await pg.screenshot({ path: path.join(__dirname, name) });
  }
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
