const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const fmt = (n) => n.toLocaleString('fr-FR').replace(/ | /g, ' ');
const JOURS = 3;
const items = [['Caméra pour live', 20000], ['Flash', 3000], ['Pile rechargeable', 1000]];
const rows = items.map(([n, p]) => `<tr><td>${n}</td><td class="r">${fmt(p)}</td><td class="c">${JOURS}</td><td class="r b">${fmt(p * JOURS)}</td></tr>`).join('');
const total = items.reduce((s, [, p]) => s + p * JOURS, 0);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
@page{size:A4;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{width:210mm;height:297mm;font-family:M,sans-serif;color:#150400;position:relative;background:#fff}
.top{background:#a3140c;color:#fff;padding:14mm 18mm 12mm;position:relative}
.top img{width:34mm}
.top h1{font-weight:900;font-size:25pt;margin-top:8mm;letter-spacing:-.01em}
.top p{font-weight:700;font-size:11pt;margin-top:2mm;color:#ffd7a3}
.bar{height:3mm;background:#ff8803}
.in{padding:14mm 18mm}
.meta{display:flex;gap:10mm;margin-bottom:10mm;font-size:10.5pt}
.meta div b{display:block;font-weight:800;font-size:8.5pt;letter-spacing:.12em;text-transform:uppercase;color:#a3140c;margin-bottom:1mm}
table{width:100%;border-collapse:collapse;font-size:11.5pt}
th{background:#150400;color:#fff;font-weight:800;font-size:9pt;letter-spacing:.1em;text-transform:uppercase;padding:4mm 4mm;text-align:left}
td{padding:5mm 4mm;border-bottom:.3mm solid #e8d9c0;font-weight:700}
.r{text-align:right}.c{text-align:center}.b{font-weight:900}
.tot{margin-top:6mm;display:flex;justify-content:flex-end}
.tot div{background:#ff8803;padding:5mm 8mm;display:flex;gap:12mm;align-items:center}
.tot span{font-weight:800;font-size:10pt;letter-spacing:.12em;text-transform:uppercase}
.tot b{font-weight:900;font-size:19pt}
.note{margin-top:12mm;font-size:9.5pt;color:#6b4a3a;font-weight:700;line-height:1.6}
.foot{position:absolute;left:0;right:0;bottom:0;background:#150400;color:#fff;padding:6mm 18mm;font-weight:700;font-size:8.5pt;letter-spacing:.04em;display:flex;justify-content:space-between}
</style></head><body>
<div class="top"><img src="${A('zone242_wordmark_blanc.png')}"><h1>Point de la location</h1><p>Matériel pour le live · location sur ${JOURS} jours</p></div>
<div class="bar"></div>
<div class="in">
<div class="meta"><div><b>Durée</b>${JOURS} jours</div><div><b>Quantité</b>1 de chaque</div><div><b>Devise</b>Francs CFA (FCFA)</div></div>
<table><thead><tr><th>Désignation</th><th class="r">Prix / jour</th><th class="c">Jours</th><th class="r">Total</th></tr></thead><tbody>${rows}</tbody></table>
<div class="tot"><div><span>Total location</span><b>${fmt(total)} FCFA</b></div></div>
<p class="note">Prix par jour × ${JOURS} jours pour chaque article.<br>Caméra pour live : ${fmt(20000)} × ${JOURS} = ${fmt(60000)} · Flash : ${fmt(3000)} × ${JOURS} = ${fmt(9000)} · Pile rechargeable : ${fmt(1000)} × ${JOURS} = ${fmt(3000)}</p>
</div>
<div class="foot"><span>ZONE 242 · Sikècodji, rue de Golf FM, Cotonou</span><span>01 41 62 77 77</span></div>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch(); const pg = await b.newPage();
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: path.join(__dirname, 'point_location_materiel_live.pdf'), format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close(); fs.unlinkSync(tmp); console.log('total', total);
})();
