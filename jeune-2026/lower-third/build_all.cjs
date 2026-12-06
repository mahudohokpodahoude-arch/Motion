// Lower thirds de tous les orateurs : PNG transparents 1920x1080 + versions rognées HD.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const flame = fs.readFileSync(path.join(__dirname, '..', '..', 'zone242-vision', 'assets', 'icons', 'flame.svg'), 'utf8').replace(/<!--.*?-->/s, '');
const S = [
  ['amos_elite', 'AMOS ELITE', 'Apôtre'],
  ['alban', 'ALBAN', 'Pasteur'],
  ['anne_laure', 'ANNE-LAURE', 'Pasteure'],
  ['jessie_vaness', 'JESSIE VANESS', 'Évangéliste'],
  ['huldah', 'HULDAH', 'Leader'],
  ['herman_mensah', 'HERMAN MENSAH', 'Prophète'],
  ['pelagie', 'PÉLAGIE', 'Prophétesse'],
  ['achille', 'ACHILLE', 'Apôtre'],
  ['mary_favor_tongsi', 'MARY FAVOR TONGSI', 'Prophétesse'],
];
const html = (name, role) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;background:transparent;overflow:hidden;font-family:M,sans-serif}
#lt{position:absolute;left:100px;top:790px;height:210px}
.acc{position:absolute;left:0;top:0;width:14px;height:116px;background:#fff1d6}
.name{position:absolute;left:14px;top:0;height:116px;background:#ff8803;box-shadow:0 10px 26px rgba(0,0,0,.35);overflow:hidden}
.name span{position:absolute;left:34px;top:10px;font-weight:900;font-size:118px;line-height:1;color:#fff;text-shadow:0 3px 0 rgba(150,50,0,.35);white-space:nowrap;transform:scaleX(.62);transform-origin:left top;letter-spacing:-.005em}
.role{position:absolute;left:14px;top:116px;height:58px;padding:0 30px 0 26px;background:#0a0101;display:flex;align-items:center;gap:14px;box-shadow:0 10px 26px rgba(0,0,0,.35)}
.role span{color:#fff;font-weight:800;font-size:29px;letter-spacing:.34em;margin-right:-.34em;text-transform:uppercase;line-height:1}
.role svg{width:28px;height:28px;stroke:#ff8803;fill:#ff8803;fill-opacity:.55;stroke-width:2.2}
</style></head><body>
<div id="lt"><div class="acc"></div><div class="name"><span id="s">${name}</span></div><div class="role">${flame}<span>${role}</span></div></div>
<script>document.fonts.ready.then(()=>{const s=document.getElementById('s');const w=s.scrollWidth*.62+34+60;document.querySelector('.name').style.width=w+'px';document.getElementById('lt').style.width=(w+14)+'px';document.body.dataset.w=w+14;document.body.dataset.ok=1})</script>
</body></html>`;
(async () => {
  const b = await chromium.launch();
  const out = path.join(__dirname, 'orateurs'); fs.mkdirSync(out, { recursive: true });
  for (const [id, name, role] of S) {
    const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html(name, role));
    const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
    await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ok]');
    const w = Number(await pg.evaluate(() => document.body.dataset.w));
    await pg.screenshot({ path: path.join(out, `lower_third_${id}_1920x1080.png`), omitBackground: true });
    const pg2 = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 3 });
    await pg2.goto('file://' + tmp); await pg2.waitForSelector('body[data-ok]');
    await pg2.screenshot({ path: path.join(out, `lower_third_${id}_rogne_HD.png`), omitBackground: true, clip: { x: 80, y: 770, width: w + 40, height: 250 } });
    await pg.close(); await pg2.close(); console.log(id, w);
  }
  await b.close(); fs.unlinkSync(path.join(__dirname, '_t.html'));
})();
