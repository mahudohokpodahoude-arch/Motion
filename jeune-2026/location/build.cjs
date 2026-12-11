const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const fmt = (n) => n.toLocaleString('fr-FR').replace(/ | /g, ' ');
const JOURS = 3;
const items = [['Caméra pour live', 20000], ['Flash', 3000], ['Pile rechargeable', 2000]];
const rows = items.map(([n, p]) => `<tr><td>${n}</td><td class="r">${fmt(p)}</td><td class="c">${JOURS}</td><td class="r b">${fmt(p * JOURS)}</td></tr>`).join('');
const total = items.reduce((s, [, p]) => s + p * JOURS, 0);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
@page{size:A4;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{width:210mm;height:297mm;font-family:M,sans-serif;color:#111;padding:22mm 20mm;background:#fff}
h1{font-weight:900;font-size:22pt;margin-bottom:10mm}
table{width:100%;border-collapse:collapse;font-size:12pt}
th{font-weight:800;font-size:9pt;letter-spacing:.08em;text-transform:uppercase;padding:3.5mm 3mm;text-align:left;border-bottom:.5mm solid #111}
td{padding:5mm 3mm;border-bottom:.3mm solid #ccc;font-weight:700}
.r{text-align:right}.c{text-align:center}.b{font-weight:900}
.tot{margin-top:7mm;display:flex;justify-content:flex-end;gap:12mm;align-items:baseline;border-top:.5mm solid #111;padding-top:5mm}
.tot span{font-weight:800;font-size:10pt;letter-spacing:.08em;text-transform:uppercase}
.tot b{font-weight:900;font-size:18pt}
</style></head><body>
<h1>Point de la location</h1>
<table><thead><tr><th>Désignation</th><th class="r">Prix / jour</th><th class="c">Jours</th><th class="r">Total</th></tr></thead><tbody>${rows}</tbody></table>
<div class="tot"><span>Total</span><b>${fmt(total)} FCFA</b></div>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch(); const pg = await b.newPage();
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: path.join(__dirname, 'point_location_materiel_live.pdf'), format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close(); fs.unlinkSync(tmp); console.log('total', total);
})();
