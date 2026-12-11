// Fonds 1920x1080 aux couleurs de l'affiche pour projeter des versets (texte blanc).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const page = (variant, logo, sample) => {
  const dark = variant === 'sombre';
  const c = dark
    ? { mid: '#8a0f18', edge: '#3a0409', base: '#5a0610', glowO: 'rgba(255,136,3,.55)', glowC: 'rgba(255,90,60,.30)' }
    : { mid: '#e0302c', edge: '#a60e18', base: '#c4141f', glowO: 'rgba(255,136,3,.75)', glowC: 'rgba(255,150,110,.30)' };
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:${c.base}}
.bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 1100px 700px at 50% 46%,${c.mid} 0%,${c.base} 60%,${c.edge} 100%),
 radial-gradient(ellipse 1000px 330px at 100% 108%,${c.glowO} 0%,rgba(255,136,3,0) 100%),
 radial-gradient(ellipse 900px 300px at 0% 108%,${c.glowO} 0%,rgba(255,136,3,0) 100%)}
.halo{position:absolute;inset:0;background:radial-gradient(circle 520px at 50% 40%,${c.glowC} 0%,rgba(255,80,60,0) 100%)}
svg.arc{position:absolute;left:0;top:0}
.grain{position:absolute;inset:0;width:1920px;height:1080px;opacity:.85;mix-blend-mode:overlay;pointer-events:none}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 80% 80% at 50% 45%,rgba(0,0,0,0) 60%,rgba(50,0,6,.4) 100%)}
.logo{position:absolute;left:84px;bottom:56px;width:150px;opacity:.9}
.v{position:absolute;left:210px;right:210px;top:300px;text-align:center;color:#fff;font-weight:800;font-size:68px;line-height:1.3;text-shadow:0 4px 18px rgba(60,0,8,.35)}
.r{position:absolute;left:0;right:0;top:700px;text-align:center;color:#fff;font-weight:900;font-size:40px;letter-spacing:.14em;text-transform:uppercase}
</style></head><body>
<div class="bg"></div><div class="halo"></div>
<svg class="arc" width="1920" height="1080"><defs><filter id="bl"><feGaussianBlur stdDeviation="16"/></filter></defs>
<path d="M -150 640 Q 960 -300 2070 640" fill="none" stroke="#fff1d6" stroke-width="40" opacity="${dark ? .12 : .2}" filter="url(#bl)"/></svg>
<svg class="grain" viewBox="0 0 1920 1080"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="6"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<div class="vig"></div>
${logo ? `<img class="logo" src="${A('zone242_wordmark_blanc.png')}">` : ''}
${sample ? `<div class="v">«&nbsp;Mettez en pratique la parole, et ne vous bornez pas à l’écouter, en vous trompant vous-mêmes par de faux raisonnements.&nbsp;»</div><div class="r">Jacques 1.22</div>` : ''}
</body></html>`;
};
(async () => {
  const b = await chromium.launch();
  const jobs = [
    ['fond_versets_rouge_1920x1080.png', 'rouge', false, false],
    ['fond_versets_rouge_logo_1920x1080.png', 'rouge', true, false],
    ['fond_versets_sombre_1920x1080.png', 'sombre', false, false],
    ['exemple_verset_rouge.png', 'rouge', true, true],
  ];
  for (const [file, v, logo, sample] of jobs) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, page(v, logo, sample));
    const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
    await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(__dirname, file) }); await pg.close();
  }
  await b.close(); fs.unlinkSync(path.join(__dirname, '_t.html')); console.log('OK');
})();
