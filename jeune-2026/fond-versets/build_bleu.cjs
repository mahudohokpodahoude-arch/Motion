// Fonds 1920x1080 aux couleurs de l'affiche officielle ZONE 242 (bleu #1900ce, marine #0d0670, orange #fe5a34).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const page = (variant, logo, sample) => {
  const dark = variant === 'marine';
  const c = dark ? { mid: '#1a0fb0', base: '#0d0670', edge: '#06033a' } : { mid: '#2a18e6', base: '#1900ce', edge: '#0d0670' };
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:M,sans-serif;background:${c.base}}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 1200px 760px at 50% 44%,${c.mid} 0%,${c.base} 58%,${c.edge} 100%)}
svg.map{position:absolute;left:0;top:0}
.acc{position:absolute;left:0;right:0;bottom:0;height:14px;background:#fe5a34}
.glow{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(0deg,rgba(254,90,52,.28),rgba(254,90,52,0))}
.logo{position:absolute;left:84px;bottom:64px;width:150px}
.v{position:absolute;left:210px;right:210px;top:300px;text-align:center;color:#fff;font-weight:800;font-size:68px;line-height:1.3}
.r{position:absolute;left:0;right:0;top:700px;text-align:center;color:#fe5a34;font-weight:900;font-size:40px;letter-spacing:.14em;text-transform:uppercase}
</style></head><body>
<div class="bg"></div>
<svg class="map" width="1920" height="1080" fill="none" stroke="#fff" stroke-linecap="round">
 <path d="M -50 880 L 1250 620 L 1980 760" stroke-width="26" opacity=".05"/>
 <path d="M 300 -50 L 760 1130" stroke-width="20" opacity=".04"/>
 <path d="M 1500 -50 L 1180 1130" stroke-width="20" opacity=".04"/>
 <path d="M -50 300 L 1980 150" stroke-width="16" opacity=".035"/></svg>
<div class="glow"></div><div class="acc"></div>
${logo ? `<img class="logo" src="${A('zone242_wordmark_blanc.png')}">` : ''}
${sample ? `<div class="v">«&nbsp;Mettez en pratique la parole, et ne vous bornez pas à l’écouter, en vous trompant vous-mêmes par de faux raisonnements.&nbsp;»</div><div class="r">Jacques 1.22</div>` : ''}
</body></html>`;
};
(async () => {
  const b = await chromium.launch();
  for (const [file, v, logo, sample] of [
    ['fond_versets_bleu_1920x1080.png', 'bleu', false, false],
    ['fond_versets_bleu_logo_1920x1080.png', 'bleu', true, false],
    ['fond_versets_marine_1920x1080.png', 'marine', false, false],
    ['exemple_verset_bleu.png', 'bleu', true, true]]) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, page(v, logo, sample));
    const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(__dirname, file) }); await pg.close();
  }
  await b.close(); fs.unlinkSync(path.join(__dirname, '_t.html')); console.log('OK');
})();
