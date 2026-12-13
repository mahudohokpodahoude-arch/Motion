// Carte "pensée forte" 1080x1080 (rendu 2x = 2160x2160), d'après le modèle fourni, aux couleurs du weekend prophétique.
// Usage : NODE_PATH=$(npm root -g) node build.cjs   (PENSEE=0 par défaut ; voir tableau P)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const L = (n) => 'file://' + path.join(__dirname, n);
const P = [
  { id: '02_achille_difficultes', auto: 1, fs: 42, quote: 'Dieu s’appuie sur nos difficultés pour nous propulser ailleurs et transformer le mal en bien.', who: 'Apôtre Achille Mantanvi', photo: 'achille_orateur.jpg', img: { x: 160, y: 125, w: 832, h: 555 } },
  { id: '03_achille_foi_tempetes', auto: 1, fs: 42, quote: 'Il faut garder une attitude et un langage de foi au milieu des tempêtes, plutôt que de céder à l’incrédulité.', who: 'Apôtre Achille Mantanvi', photo: 'achille_orateur.jpg', img: { x: 160, y: 125, w: 832, h: 555 } },
  { id: '04_achille_gloire', auto: 1, fs: 42, quote: 'Lorsque Dieu restaure et élève une personne, sa gloire devient telle que ceux qui la connaissaient ont du mal à la reconnaître.', who: 'Apôtre Achille Mantanvi', photo: 'achille_orateur.jpg', img: { x: 160, y: 125, w: 832, h: 555 } },
  { id: '01_achille_limites', quote: 'Dieu intervient<br>précisément là où<br>les hommes<br>atteignent leurs<br>limites.', who: 'Apôtre Achille Mantanvi', photo: 'achille_orateur.jpg', img: { x: 160, y: 125, w: 832, h: 555 } },
];
const k = 1080 / 736;
const SHAPE = 'M 480 132 L 675 132 L 675 392 C 675 458 618 506 548 514 C 520 518 506 534 503 560 L 500 600 C 498 640 470 668 424 678 L 392 680 C 372 680 364 664 364 640 L 364 270 C 364 196 414 140 480 132 Z';
const html = (p) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:#c8141f}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 520px 620px at 790px 560px,rgba(255,226,180,.55) 0%,rgba(255,150,100,.28) 45%,rgba(255,60,50,0) 100%),
 radial-gradient(ellipse 600px 160px at 0% 92%,rgba(255,136,3,.35) 0%,rgba(255,136,3,0) 100%),
 linear-gradient(180deg,#e32230 0%,#c5121e 45%,#8f0914 100%)}
.lines{position:absolute;inset:0;opacity:.07;background:repeating-linear-gradient(90deg,#fff 0 1px,transparent 1px 38px);-webkit-mask-image:linear-gradient(180deg,#000,transparent 70%)}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 900px 900px at 50% 45%,rgba(0,0,0,0) 55%,rgba(60,0,6,.38) 100%)}
.grain{position:absolute;inset:0;width:1080px;height:1080px;opacity:.9;mix-blend-mode:overlay;pointer-events:none}
.logo{position:absolute;left:62px;top:52px;width:150px}
.rule{position:absolute;left:54px;width:5px;background:#ff8803;border-radius:2px}
.q{position:absolute;left:104px;color:#fff;font-weight:800;font-style:italic;font-size:42px;line-height:1.22;text-shadow:0 3px 18px rgba(90,0,8,.35);white-space:nowrap}
.who{position:absolute;left:104px;font-weight:700;font-size:21px;letter-spacing:.16em;text-transform:uppercase;color:#ffd9a8;white-space:nowrap}
.foot{position:absolute;left:0;right:0;bottom:0;height:74px;background:linear-gradient(180deg,#6a0510,#4c030c);display:flex;align-items:center;justify-content:space-between;padding:0 62px;color:#fff;font-weight:700;font-size:21px;letter-spacing:.04em}
.foot span{display:flex;align-items:center;gap:14px}
.foot svg{width:30px;height:30px;stroke:#fff;fill:none;stroke-width:1.8}
.edge{position:absolute;left:0;right:0;bottom:74px;height:3px;background:#ff8803;opacity:.9}
svg.ph{position:absolute;left:0;top:0}
</style></head><body>
<div class="bg"></div><div class="lines"></div>
<svg class="ph" width="1080" height="1080" viewBox="0 0 736 736">
 <defs><clipPath id="c"><path d="${SHAPE}"/></clipPath>
 <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="6" dy="10" stdDeviation="14" flood-color="#3a0006" flood-opacity=".5"/></filter></defs>
 <path d="${SHAPE}" fill="#fff1d6" filter="url(#sh)" transform="translate(-2 -2)"/>
 <g clip-path="url(#c)"><image href="${L(p.photo)}" x="${p.img.x}" y="${p.img.y}" width="${p.img.w}" height="${p.img.h}" preserveAspectRatio="xMidYMid slice" style="filter:contrast(1.06) brightness(1)"/>
 <rect x="340" y="120" width="360" height="580" fill="url(#g)" opacity="0"/></g>
 <path d="${SHAPE}" fill="none" stroke="#fff1d6" stroke-width="2.2" opacity=".85"/>
</svg>
<img class="logo" src="${A('logos_milmo_zone242_blanc.png')}">
<div class="rule" id="r"></div>
<div class="q" id="q" style="${p.auto?`white-space:normal;width:408px;font-size:${p.fs}px`:``}">${p.quote}</div>
<div class="who" id="w">${p.who}</div>
<div class="edge"></div>
<div class="foot"><span>ZONE 242 · WEEKEND PROPHÉTIQUE</span><span><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c3 3 3 16 0 19M12 2.5c-3 3-3 16 0 19"/></svg>zone-242.com</span></div>
<svg class="grain" viewBox="0 0 1080 1080"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<script>document.fonts.ready.then(()=>{
 const q=document.getElementById('q'),w=document.getElementById('w'),r=document.getElementById('r');
 if(q.style.whiteSpace==='normal'){let f=parseInt(q.style.fontSize);while(q.offsetHeight>470&&f>30){f--;q.style.fontSize=f+'px';}}
 const h=q.offsetHeight, top=470-h/2; q.style.top=top+'px'; r.style.top=(top+8)+'px'; r.style.height=(h+84)+'px'; w.style.top=(top+h+34)+'px';
 document.body.dataset.ok=1;});</script>
</body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const p of P) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html(p));
    const pg = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]'); await pg.waitForTimeout(400);
    await pg.screenshot({ path: path.join(__dirname, `pensee_${p.id}_2160x2160.png`) });
    await pg.close(); fs.unlinkSync(tmp);
  }
  await b.close(); console.log('OK');
})();
