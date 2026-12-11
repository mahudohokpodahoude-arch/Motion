// Affiche « Ce soir » (appel entrant) — 1080x1350, rendu HD 2160x2700.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:M,sans-serif;position:relative;
 background:
  radial-gradient(ellipse 70% 40% at 50% 105%,rgba(255,138,60,.35),rgba(255,138,60,0) 70%),
  radial-gradient(ellipse 80% 60% at 50% 35%,#ffffff 0%,#fff6e6 60%,#ffe9c9 100%)}
.rip{position:absolute;inset:0;background:repeating-radial-gradient(ellipse 60% 45% at 30% 20%,rgba(255,136,3,.07) 0 2px,rgba(255,136,3,0) 2px 46px);}
.phone{position:absolute;left:290px;top:110px;width:500px;height:1300px;border-radius:78px;
 background:linear-gradient(160deg,#d9d9de,#6c6c73 40%,#bdbdc4);padding:13px;box-shadow:0 40px 80px rgba(110,20,10,.28)}
.screen{width:100%;height:100%;border-radius:66px;overflow:hidden;position:relative;
 background:
  radial-gradient(ellipse 90% 40% at 50% 62%,#ff8803 0%,#d4530c 38%,rgba(120,10,16,0) 78%),
  linear-gradient(180deg,#2a0306 0%,#7a0a12 45%,#a3140c 100%)}
.logo{position:absolute;top:44px;left:0;width:100%;text-align:center}
.logo img{width:168px}
.pill{position:absolute;left:50%;top:282px;transform:translateX(-50%);background:#ff8803;color:#150400;font-weight:800;font-size:34px;padding:16px 46px;border-radius:60px;box-shadow:0 10px 22px rgba(0,0,0,.25);white-space:nowrap;z-index:3}
.card{position:absolute;left:222px;top:392px;width:636px;height:300px;border-radius:40px;background:#fffafa;box-shadow:0 24px 50px rgba(90,10,10,.28);text-align:center;z-index:2}
.card h1{position:absolute;left:0;right:0;top:48px;font-weight:900;font-size:112px;letter-spacing:-.05em;line-height:1;
 background:linear-gradient(90deg,#ff7a1a 0%,#c4180f 55%,#5a0508 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.card p{position:absolute;left:0;right:0;top:206px;font-weight:700;font-size:30px;color:#150400}
.slide{position:absolute;left:50%;top:870px;transform:translateX(-50%);width:440px;height:92px;border-radius:50px;background:rgba(255,241,214,.32);backdrop-filter:blur(6px);display:flex;align-items:center;padding:0 12px;gap:22px;z-index:3;border:1px solid rgba(255,241,214,.35)}
.call{width:68px;height:68px;border-radius:50%;background:#33e58a;display:flex;align-items:center;justify-content:center}
.slide span{white-space:nowrap;font-weight:700;font-size:25px;color:#fff1d6}
.info{position:absolute;left:0;right:0;top:600px;text-align:center;color:#fff;z-index:3}
.info b{display:block;font-weight:900;font-size:40px;letter-spacing:.03em}
.info i{display:block;font-style:normal;font-weight:700;font-size:25px;margin-top:10px;color:#ffd7a3}
.fade{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,rgba(255,246,230,0),#fff6e6 70%)}
.url{position:absolute;left:84px;right:84px;top:1160px;height:104px;border-radius:60px;background:#ff8803;display:flex;align-items:center;justify-content:center;gap:20px;box-shadow:0 0 0 14px rgba(255,255,255,.55);color:#150400;font-weight:800;font-size:31px;z-index:5}
.url em{display:flex;width:56px;height:56px;border-radius:50%;background:#fff;align-items:center;justify-content:center;flex:0 0 56px}
</style></head><body>
<div class="rip"></div>
<div class="phone"><div class="screen">
 <div class="logo"><img src="${A('zone242_wordmark_blanc.png')}"></div>
 <div class="slide"><div class="call"><svg width="34" height="34" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></div><span>Glisse pour répondre</span></div>
 <div class="info"><b>11 DÉCEMBRE 2026</b><i>ZONE 242 · Sikècodji, rue de Golf FM</i></div>
</div></div>
<div class="pill">Ce soir à 19h45</div>
<div class="card"><h1>Vendredi</h1><p>viens-tu à la soirée prophétique ?</p></div>
<div class="fade"></div>
<div class="url"><em><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#ff8803" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg></em>zone-242.com/zone-prophetique</div>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: path.join(__dirname, 'ce_soir_vendredi_2160x2700.png') });
  await pg.setViewportSize({ width: 1080, height: 1350 });
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
