// Génère les affiches quotidiennes (1080x1920) du jeûne ZONE 242.
// Usage : node build.cjs 1        -> affiches/J01.png
//         node build.cjs all      -> toutes les affiches
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const DAYS = [
  { n: 1, dow: 'MER.', d: 2, theme: 'Purification', who: "Apôtre Amos", mode: 'online' },
  { n: 2, dow: 'JEU.', d: 3, theme: 'La cour céleste', who: 'Pasteur Alban', mode: 'online' },
  { n: 3, dow: 'VEN.', d: 4, theme: 'Liens générationnels', sub: 'Autel contre Autel · Soirée de percée prophétique', mode: 'onsite', time: '19H45' },
  { n: 4, dow: 'SAM.', d: 5, theme: "Liens d'âme et divorce spirituel", sub: 'Prière personnelle', mode: 'home' },
  { n: 5, dow: 'DIM.', d: 6, theme: 'Reprendre sa place', sub: 'Séminaire prophétique + Sainte Cène', mode: 'onsite', time: '8H45' },
  { n: 6, dow: 'LUN.', d: 7, theme: 'Santé', who: 'Pasteur Alban', mode: 'online' },
  { n: 7, dow: 'MAR.', d: 8, theme: 'Famille', who: 'Pasteure Anne-Laure', mode: 'online' },
  { n: 8, dow: 'MER.', d: 9, theme: 'Destinée et intelligence', who: 'Évangéliste Jessie Vaness', mode: 'online' },
  { n: 9, dow: 'JEU.', d: 10, theme: 'Travail et finances', who: 'Leader Huldah', mode: 'online' },
  { n: 10, dow: 'VEN.', d: 11, theme: 'Relations, faveur et réputation', sub: 'Soirée prophétique', mode: 'onsite', time: '19H45' },
  { n: 11, dow: 'SAM.', d: 12, theme: 'Dossiers, justice et territoire', sub: 'École prophétique', mode: 'onsite', time: 'À CONFIRMER' },
  { n: 12, dow: 'DIM.', d: 13, theme: 'Mariage et scellement', sub: 'Percée prophétique · Clôture du jeûne', mode: 'onsite', time: '8H45' },
];

const rel = (p) => 'file://' + path.join(__dirname, p);

function bar(day) {
  if (day.mode === 'online') return { a: 'EN LIGNE', b: '22H', c: 'Groupe WhatsApp de l’Église' };
  if (day.mode === 'home') return { a: 'CHEZ SOI', b: '', c: 'Prière personnelle' };
  return { a: 'ZONE 242', b: day.time, c: 'Sikècodji · rue de Golf FM' };
}

function html(day) {
  const b = bar(day);
  const dots = Array.from({ length: 12 }, (_, i) =>
    `<i class="${i + 1 < day.n ? 'done' : i + 1 === day.n ? 'now' : ''}"></i>`).join('');
  const sub = day.who ? `Avec ${day.who.replace(/^(Apôtre|Pasteure?|Évangéliste|Leader)/, (m) => 'l’' + m).replace('l’Pasteur', 'le Pasteur').replace('l’Leader', 'la Leader').replace('l’Pasteure', 'la Pasteure')}` : day.sub;
  const long = day.theme.length > 20;
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${rel('assets/montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${rel('assets/montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${rel('assets/montserrat-latin-700-normal.woff2')})}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;color:#fff;position:relative;
 background:
  radial-gradient(ellipse 62% 36% at 50% 40%, #fff1d6 0%, #ffd097 22%, #ff8a66 48%, rgba(255,60,50,0) 78%),
  radial-gradient(ellipse 120% 70% at 50% 108%, #ff9a1a 0%, #ff4a2a 38%, rgba(255,40,44,0) 72%),
  linear-gradient(180deg,#ff2530 0%,#ff2c2c 55%,#f21a24 100%);}
.grain{position:absolute;inset:0;opacity:.95;mix-blend-mode:overlay;pointer-events:none}
.streak{position:absolute;left:-10%;top:1480px;width:120%;height:260px;transform:rotate(-8deg);
 background:linear-gradient(90deg,rgba(255,160,40,0),rgba(255,170,50,.55),rgba(255,160,40,0));filter:blur(40px)}
.logo{position:absolute;left:64px;top:60px;width:230px}
.tag{position:absolute;right:64px;top:84px;font-weight:800;font-size:26px;letter-spacing:.18em;text-align:right;line-height:1.5}
.tag b{display:block;font-weight:900;color:#ffd097}
.num{position:absolute;left:0;right:0;top:200px;text-align:center;font-weight:900;font-size:900px;line-height:.82;letter-spacing:-.06em;color:#ff8803;
 text-shadow:0 0 0 #fff1d6, 0 0 38px rgba(255,241,214,.65), 0 14px 0 rgba(160,50,0,.18);-webkit-text-stroke:5px #fff1d6;paint-order:stroke fill}
.num small{font-size:170px;letter-spacing:-.02em;-webkit-text-stroke:3px #fff1d6;margin-left:6px}
.kick{position:absolute;left:0;right:0;top:1090px;text-align:center;font-weight:800;font-size:34px;letter-spacing:.42em;color:#fff}
.theme{position:absolute;left:60px;right:60px;top:1110px;text-align:center;font-weight:900;text-transform:uppercase;
 font-size:${long ? 92 : 124}px;line-height:1.0;letter-spacing:-.01em;text-shadow:0 6px 0 rgba(120,0,10,.25)}
.sub{position:absolute;left:0;right:0;top:${long ? 1400 : 1300}px;text-align:center}
.sub span{display:inline-block;background:#ff8803;color:#150400;font-weight:800;font-size:40px;padding:16px 34px}
.date{position:absolute;left:64px;top:1560px;width:240px;background:#ff8803;color:#150400;padding:20px 0 16px;text-align:center}
.date b{display:block;font-weight:900;font-size:56px;line-height:.95;letter-spacing:-.03em;white-space:nowrap}
.date span{display:block;font-weight:800;font-size:30px;letter-spacing:.12em;margin-top:10px}
.info{position:absolute;left:324px;right:64px;top:1560px;height:218px;background:#0c0c0c;padding:24px 34px;display:flex;flex-direction:column;justify-content:center}
.info .a{font-weight:900;font-size:60px;letter-spacing:.02em;line-height:1}
.info .a em{font-style:normal;color:#ff8803;margin-left:20px}
.info .c{font-weight:700;font-size:30px;color:#ddd;margin-top:14px}
.dots{position:absolute;left:64px;right:64px;top:1806px;display:flex;gap:12px}
.dots i{flex:1;height:10px;background:rgba(255,255,255,.28)}
.dots i.done{background:#fff}.dots i.now{background:#ff8803}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-weight:700;font-size:24px;letter-spacing:.04em;opacity:.95}
</style></head><body>
<svg class="grain" width="1080" height="1920"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="${day.n}"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
<div class="streak"></div>
<img class="logo" src="${rel('assets/zone242_wordmark_blanc.png')}">
<div class="tag">12 JOURS DE JEÛNE<br>ET DE CONSÉCRATION<b>2 → 13 DÉC. 2026</b></div>
<div class="num">${day.n}<small>/12</small></div>
<div class="theme">${day.theme}</div>
<div class="sub"><span>${sub}</span></div>
<div class="date"><b>${String(day.d).padStart(2,"0")} DÉC</b><span>${day.dow} 2026</span></div>
<div class="info"><div class="a">${b.a}${b.b ? `<em>${b.b}</em>` : ''}</div><div class="c">${b.c}</div></div>
<div class="dots">${dots}</div>
<div class="foot"><span>ZONE 242 — SIKÈCODJI, RUE DE GOLF FM</span><span>01 41 62 77 77</span></div>
</body></html>`;
}

(async () => {
  const arg = process.argv[2] || '1';
  const list = arg === 'all' ? DAYS : DAYS.filter((d) => String(d.n) === arg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  fs.mkdirSync(path.join(__dirname, 'affiches'), { recursive: true });
  for (const day of list) {
    const f = path.join(__dirname, `affiches/_J${String(day.n).padStart(2, '0')}.html`);
    fs.writeFileSync(f, html(day));
    await page.goto('file://' + f);
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(__dirname, `affiches/J${String(day.n).padStart(2, '0')}.png`);
    await page.screenshot({ path: out });
    fs.unlinkSync(f);
    console.log('OK', out);
  }
  await browser.close();
})();
