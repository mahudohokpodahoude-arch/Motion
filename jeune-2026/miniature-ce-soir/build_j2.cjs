// Miniature 1920x1080 fidèle à l'affiche d'origine. Usage : NODE_PATH=$(npm root -g) node build3.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const f = (n) => 'file://' + path.join(__dirname, n);
const VID = (n) => 'file://' + path.join(__dirname, '..', 'video-invitation', 'assets', n);
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:#f4202a}
.bg{position:absolute;inset:0;background:
 radial-gradient(circle 600px at 1360px 560px,#fff1d6 0%,#ffe0b0 28%,#ffc08a 48%,#ff8a66 72%,rgba(255,50,46,0) 100%),
 radial-gradient(circle 1000px at 1360px 560px,rgba(255,170,120,.38) 0%,rgba(255,80,60,0) 100%),
 radial-gradient(ellipse 700px 170px at 0% 100%,rgba(255,154,26,.85) 0%,rgba(255,154,26,0) 100%),
 linear-gradient(180deg,#ff2733 0%,#ff2c2c 55%,#f21a24 100%)}
.grain{position:absolute;inset:0;width:1920px;height:1080px;opacity:.85;mix-blend-mode:overlay;pointer-events:none}
.logos{position:absolute;left:84px;top:40px;width:230px}
.num{position:absolute;white-space:nowrap;font-weight:900;color:#ff8803;line-height:1;transform-origin:left top;letter-spacing:-.005em;
 -webkit-text-stroke:5px #fff1d6;paint-order:stroke fill;filter:drop-shadow(0 0 40px rgba(255,241,214,.55))}
.cw{position:absolute;width:380px;height:380px}
.cw .or2{position:absolute;inset:0;border-radius:50%;background:#ff8803;transform:translate(20px,20px)}
.cw .ci{position:absolute;inset:0;border-radius:50%;overflow:hidden;border:9px solid #fff1d6;box-shadow:0 26px 54px rgba(110,0,10,.45)}
.cw .ci img{width:100%;height:100%;object-fit:cover}
.cw .nm2{position:absolute;left:50%;bottom:-34px;transform:translateX(-50%);background:#0a0101;color:#fff;padding:10px 30px;white-space:nowrap;text-align:center;z-index:2}
.cw .nm2 i{display:block;font-style:normal;font-weight:800;font-size:16px;letter-spacing:.28em;text-transform:uppercase;color:#ffb877}
.cw .nm2 b{display:block;font-weight:900;font-size:30px;letter-spacing:.02em;margin-top:2px}
.who{position:absolute;left:1010px;top:640px;color:#0b0705}
.who .role{position:absolute;left:0;top:132px;transform:rotate(-90deg);transform-origin:left top;font-weight:700;font-size:30px;white-space:nowrap;line-height:1}
.who .role:before{content:"";position:absolute;left:-32px;top:15px;width:10px;height:10px;border-radius:50%;background:#0b0705}
.who .nm{position:absolute;left:52px;top:0;font-weight:900;font-size:96px;line-height:.9;transform:scaleX(.6);transform-origin:left top;white-space:nowrap}
.w{position:absolute;left:350px;color:#fff;font-weight:900;text-transform:uppercase;white-space:nowrap;line-height:1}
.w1{top:72px;font-size:56px;letter-spacing:.012em;text-shadow:0 3px 14px rgba(120,0,10,.4)}
.w2{top:142px;font-size:38px;font-weight:800;letter-spacing:.14em;text-shadow:0 3px 14px rgba(120,0,10,.4)}
.box{position:absolute;width:262px;height:176px;background:#ff8803;color:#0b0705}
.big{position:absolute;left:30px;top:20px;font-weight:900;font-size:96px;line-height:1;transform:scaleX(.6);transform-origin:left top;white-space:nowrap;letter-spacing:-.01em}
.sm{position:absolute;right:30px;top:118px;font-weight:800;font-size:46px;line-height:1;transform:scaleX(.62);transform-origin:right top;white-space:nowrap}
.sm.l{left:30px;right:auto;transform-origin:left top;font-size:38px;top:124px}
.bar{position:absolute;left:92px;top:930px;width:1160px;height:62px;background:#0a0101;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:29px;white-space:nowrap}
.bar b{font-weight:800}
.foot{position:absolute;left:92px;top:1016px;text-shadow:0 2px 10px rgba(120,0,10,.45);color:#fff;font-weight:700;font-size:24px;letter-spacing:.03em;white-space:nowrap;display:flex;gap:18px;align-items:center}
.foot svg{width:30px;height:30px;stroke:#fff;fill:none;stroke-width:2}
svg.curve{position:absolute;left:0;top:0}
</style></head><body>
<div class="bg"></div>
<svg class="grain" viewBox="0 0 1920 1080"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="5"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<img class="logos" src="${A('logos_milmo_zone242_blanc.png')}">
<div class="num" id="n">J2</div>
<div class="cw" style="left:960px;top:250px"><div class="or2"></div><div class="ci"><img src="${VID('achille.png')}"></div><div class="nm2"><i>Apôtre</i><b>ACHILLE</b></div></div>
<div class="cw" style="left:1390px;top:250px"><div class="or2"></div><div class="ci"><img src="${VID('pelagie.png')}"></div><div class="nm2"><i>Prophétesse</i><b>PÉLAGIE</b></div></div>
<div class="cw" style="left:1180px;top:570px"><div class="or2"></div><div class="ci"><img src="${VID('herman.png')}"></div><div class="nm2"><i>Prophète</i><b>HERMAN</b></div></div>
<div class="w w1">École des prophètes · Jour 2</div>
<div class="w w2">Dossiers, justice et territoire</div>
<svg class="curve" width="1920" height="1080"><path d="M354 902 C446 890 492 818 464 810 C432 800 438 874 520 852 C594 832 614 760 690 758" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
<circle cx="354" cy="902" r="15" fill="#fff"/><circle cx="690" cy="758" r="15" fill="#fff"/></svg>
<div class="box" style="left:92px;top:742px"><div class="big">12 DEC</div><div class="sm l">2026</div></div>
<div class="box" style="left:690px;top:736px"><div class="big">9H30</div><div class="sm l">SAMEDI</div></div>
<div class="bar"><span>Avec <b>Achille Mantanvi</b> &nbsp;+&nbsp; <b>Pélagie Mantanvi</b> &nbsp;+&nbsp; <b>Herman Mensah</b></span></div>
<div class="foot"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg><span>ZONE 242 · SIKÈCODJI, RUE DE GOLF FM</span></div>
<script>
document.fonts.ready.then(()=>{
  const e=document.getElementById('n'); e.style.fontSize='100px'; const w=e.scrollWidth;
  const fs=500; e.style.fontSize=fs+'px'; const h=430, cap=fs*.7;
  e.style.transform='scaleY('+(h/cap)+')'; e.style.left='330px'; e.style.top=(230-fs*.15*(h/cap))+'px'; document.body.dataset.ok=1;
});
</script>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]');
  await pg.screenshot({ path: path.join(__dirname, 'miniature_j2_samedi_1920x1080.png') });
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
