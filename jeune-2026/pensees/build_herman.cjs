// Cartes "pensées fortes" du Prophète Herman Mensah — style typographique sobre (guillemets orange, phrase centrée, portrait rond). 1080x1080 rendu 2x.
// Usage : NODE_PATH=$(npm root -g) node build_herman.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const L = (n) => 'file://' + path.join(__dirname, n);
const W = 'Prophète Herman Mensah';
const P = [
  ['01_herman_connaissance', 'La connaissance intellectuelle ou religieuse ne suffit pas : seul le Père révèle véritablement qui est Jésus-Christ.'],
  ['02_herman_eau', 'À l’image de l’eau, une même essence sous trois états (solide, liquide, gazeux), le Père, le Fils et le Saint-Esprit partagent la même essence divine.'],
  ['03_herman_parole', 'Jésus n’est pas un fils biologique de Dieu, mais la Parole émanant de Dieu faite chair pour nous révéler le Père.'],
  ['04_herman_plenitude', 'En Christ habite toute la plénitude de la divinité, et le croyant porte cette même plénitude en lui.'],
  ['05_herman_ciel', 'Sur terre, le chrétien représente le ciel : ce qui ne peut pas exister au ciel ne doit pas être accepté dans sa vie.'],
  ['06_herman_coeur', 'Il faut garder son cœur, éviter les conflits inutiles et refuser les distractions pour rester concentré sur sa mission.'],
];
const html = (q) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:#f4202a}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 620px 360px at 540px 330px,rgba(255,226,180,.30) 0%,rgba(255,120,90,.12) 50%,rgba(255,60,50,0) 100%),
 radial-gradient(ellipse 620px 170px at 0% 88%,rgba(255,136,3,.32) 0%,rgba(255,136,3,0) 100%),
 linear-gradient(180deg,#e32230 0%,#c5121e 48%,#8f0914 100%)}
.lines{position:absolute;inset:0;opacity:.07;background:repeating-linear-gradient(90deg,#fff 0 1px,transparent 1px 38px);-webkit-mask-image:linear-gradient(180deg,#000,transparent 70%)}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 900px 900px at 50% 45%,rgba(0,0,0,0) 55%,rgba(60,0,6,.4) 100%)}
.grain{position:absolute;inset:0;width:1080px;height:1080px;opacity:.9;mix-blend-mode:overlay;pointer-events:none}
.logo{position:absolute;left:62px;top:52px;width:150px}
.mark{position:absolute;left:0;right:0;top:118px;text-align:center;font-weight:900;font-size:240px;line-height:1;height:130px;overflow:visible;color:#ff8803;text-shadow:0 6px 30px rgba(90,0,8,.35)}
.q{position:absolute;left:130px;width:820px;text-align:center;color:#fff;font-weight:800;font-size:46px;line-height:1.24;text-shadow:0 3px 18px rgba(90,0,8,.35)}
.who{position:absolute;left:0;right:0;top:812px;display:flex;justify-content:center;align-items:center;gap:30px}
.rd{position:relative;width:150px;height:150px}
.rd .o{position:absolute;inset:0;border-radius:50%;background:#ff8803;transform:translate(7px,7px)}
.rd .i{position:absolute;inset:0;border-radius:50%;overflow:hidden;border:5px solid #fff1d6;box-shadow:0 10px 24px rgba(60,0,6,.45)}
.rd .i img{width:100%;height:100%;object-fit:cover}
.nm i{display:block;font-style:normal;font-weight:800;font-size:20px;letter-spacing:.3em;text-transform:uppercase;color:#ffb877}
.nm b{display:block;font-weight:900;font-size:40px;letter-spacing:.02em;color:#fff;text-transform:uppercase;margin-top:4px}
.nm em{display:block;width:70px;height:4px;background:#ff8803;margin-top:12px;border-radius:2px}
.edge{position:absolute;left:0;right:0;bottom:74px;height:3px;background:#ff8803}
.foot{position:absolute;left:0;right:0;bottom:0;height:74px;background:linear-gradient(180deg,#6a0510,#4c030c);display:flex;align-items:center;justify-content:space-between;padding:0 62px;color:#fff;font-weight:700;font-size:21px;letter-spacing:.04em;z-index:4}
.foot span{display:flex;align-items:center;gap:14px}
.foot svg{width:30px;height:30px;stroke:#fff;fill:none;stroke-width:1.8}
</style></head><body>
<div class="bg"></div><div class="lines"></div><div class="vig"></div>
<img class="logo" src="${A('logos_milmo_zone242_blanc.png')}">
<div class="mark">“</div>
<div class="q" id="q">${q}</div>
<div class="who"><div class="rd"><div class="o"></div><div class="i"><img src="${L('herman_rond.png')}"></div></div><div class="nm"><i>Prophète</i><b>Herman Mensah</b><em></em></div></div>
<div class="edge"></div>
<div class="foot"><span>ZONE 242 · WEEKEND PROPHÉTIQUE</span><span><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c3 3 3 16 0 19M12 2.5c-3 3-3 16 0 19"/></svg>zone-242.com</span></div>
<svg class="grain" viewBox="0 0 1080 1080"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<script>document.fonts.ready.then(()=>{
 const q=document.getElementById('q'); let f=46; q.style.fontSize=f+'px';
 while(q.offsetHeight>400&&f>30){f--;q.style.fontSize=f+'px';}
 q.style.top=(520-q.offsetHeight/2)+'px'; document.body.dataset.ok=1;});
</script>
</body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const [id, q] of P) {
    const tmp = path.join(__dirname, '_h.html'); fs.writeFileSync(tmp, html(q));
    const pg = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]'); await pg.waitForTimeout(400);
    await pg.screenshot({ path: path.join(__dirname, `pensee_${id}_2160x2160.png`) });
    await pg.close(); fs.unlinkSync(tmp);
  }
  await b.close(); console.log('OK');
})();
