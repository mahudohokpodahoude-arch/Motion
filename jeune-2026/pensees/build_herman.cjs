// Carte "pensée forte" du Prophète Herman Mensah — d'après le modèle fourni (carte papier froissé + photo détourée),
// aux couleurs et textures de l'affiche du weekend prophétique. 1080x1080 rendu 2x = 2160x2160.
// Usage : NODE_PATH=$(npm root -g) node build_herman.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const L = (n) => 'file://' + path.join(__dirname, n);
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
body{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:#e8212b}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 620px 520px at 540px 380px,rgba(255,200,150,.55) 0%,rgba(255,120,90,.25) 50%,rgba(255,60,50,0) 100%),
 radial-gradient(ellipse 700px 190px at 0% 100%,rgba(255,136,3,.6) 0%,rgba(255,136,3,0) 100%),
 linear-gradient(180deg,#ff2d37 0%,#f0222c 50%,#d3151f 100%)}
.tex{position:absolute;inset:0;width:1080px;height:1080px;mix-blend-mode:overlay;opacity:.75}
.grain{position:absolute;inset:0;width:1080px;height:1080px;opacity:.9;mix-blend-mode:overlay;pointer-events:none}
.logo{position:absolute;left:62px;top:52px;width:150px}
.tr{position:absolute;right:62px;top:62px;text-align:right;color:#fff;font-weight:800;font-size:19px;letter-spacing:.06em;line-height:1.7;text-shadow:0 2px 10px rgba(90,0,8,.35)}
.tr small{display:block;font-weight:700;font-size:17px;letter-spacing:.04em;color:#ffe2bf}
.back{position:absolute;left:268px;top:312px;width:582px;height:492px;background:#ff8803;transform:rotate(1.4deg);box-shadow:0 20px 40px rgba(90,0,8,.4)}
.card{position:absolute;left:232px;top:264px;width:582px;height:492px;background:#fff1d6;box-shadow:0 18px 44px rgba(90,0,8,.45);overflow:hidden}
.card svg{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:multiply}
.mark{position:absolute;left:0;width:1080px;top:176px;text-align:center;font-weight:900;font-size:250px;line-height:1;height:110px;color:#8f0914;text-shadow:0 5px 18px rgba(60,0,6,.35);z-index:3}
.q{position:absolute;left:262px;width:522px;text-align:center;color:#b0121c;font-weight:800;font-size:37px;line-height:1.22;z-index:2}
.tag{position:absolute;left:232px;width:582px;text-align:center;top:568px;color:#e8570a;font-weight:800;font-size:19px;letter-spacing:.02em;z-index:2}
.ph{position:absolute;left:160px;top:578px;width:759px;filter:drop-shadow(0 14px 22px rgba(60,0,6,.45));z-index:2}
.name{position:absolute;left:300px;top:968px;background:#0a0101;color:#fff;padding:13px 30px;font-weight:800;font-size:29px;letter-spacing:.01em;white-space:nowrap;z-index:5;box-shadow:0 8px 18px rgba(60,0,6,.4)}
.name i{color:#ffb877;font-style:normal;margin-right:.3em}
</style></head><body>
<div class="bg"></div>
<svg class="tex" viewBox="0 0 1080 1080"><filter id="cr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .011" numOctaves="4" seed="11" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="9" diffuseConstant="1.05"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting></filter><rect width="100%" height="100%" filter="url(#cr)"/></svg>
<img class="logo" src="${A('logos_milmo_zone242_blanc.png')}">
<div class="tr">ZONE 242 · WEEKEND PROPHÉTIQUE<small>zone-242.com</small></div>
<div class="back"></div>
<div class="card"><svg viewBox="0 0 582 492"><filter id="pp" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".02 .03" numOctaves="4" seed="4" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="3.2" diffuseConstant="1.1"><feDistantLight azimuth="225" elevation="62"/></feDiffuseLighting></filter><rect width="100%" height="100%" filter="url(#pp)" opacity=".55"/></svg></div>
<div class="mark">“</div>
<div class="q" id="q">${q}</div>
<div class="tag">#WeekendProphétique</div>
<img class="ph" src="${L('herman_cut.png')}">
<div class="name"><i>Prophète</i>Herman Mensah</div>
<svg class="grain" viewBox="0 0 1080 1080"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<script>document.fonts.ready.then(()=>{
 const q=document.getElementById('q'); let f=37; q.style.fontSize=f+'px';
 while(q.offsetHeight>225&&f>26){f--;q.style.fontSize=f+'px';}
 q.style.top=(442-q.offsetHeight/2)+'px'; document.body.dataset.ok=1;});</script>
</body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const [id, q] of P) {
    const tmp = path.join(__dirname, '_h.html'); fs.writeFileSync(tmp, html(q));
    const pg = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]'); await pg.waitForTimeout(500);
    await pg.screenshot({ path: path.join(__dirname, `pensee_${id}_2160x2160.png`) });
    await pg.close(); fs.unlinkSync(tmp);
  }
  await b.close(); console.log('OK');
})();
