// Nom de l'apôtre en PNG transparent (style de l'affiche : « • Apôtre » vertical + AMOS ELITE condensé).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const html = (c) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:transparent}
#l{position:absolute;left:20px;top:20px;width:420px;height:200px;color:${c}}
.role{position:absolute;left:34px;top:178px;transform:rotate(-90deg);transform-origin:left top;font-weight:700;font-size:40px;white-space:nowrap;line-height:1;font-family:M}
.dot{position:absolute;left:46px;top:192px;width:14px;height:14px;border-radius:50%;background:${c}}
.nm{position:absolute;left:92px;top:0;font-weight:900;font-size:124px;line-height:.9;transform:scaleX(.6);transform-origin:left top;white-space:nowrap;font-family:M}
</style></head><body><div id="l"><div class="dot"></div><div class="role">Apôtre</div><div class="nm">AMOS<br>ELITE</div></div></body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const [c, name] of [['#0b0705', 'nom_apotre_amos_elite_noir.png'], ['#ffffff', 'nom_apotre_amos_elite_blanc.png']]) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html(c));
    const pg = await b.newPage({ viewport: { width: 600, height: 300 }, deviceScaleFactor: 4 });
    await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
    // rogner au contenu réel
    const box = await pg.evaluate(() => { const r = [...document.querySelectorAll('#l > *')].map(e => e.getBoundingClientRect());
      return { x: Math.min(...r.map(a => a.left)), y: Math.min(...r.map(a => a.top)), x2: Math.max(...r.map(a => a.right)), y2: Math.max(...r.map(a => a.bottom)) }; });
    await pg.screenshot({ path: path.join(__dirname, name), omitBackground: true, clip: { x: box.x - 6, y: box.y - 6, width: box.x2 - box.x + 12, height: box.y2 - box.y + 12 } });
    fs.unlinkSync(tmp);
  }
  await b.close(); console.log('OK');
})();
