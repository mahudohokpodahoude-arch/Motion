// Carrousel « 3 choses avec lesquelles tu repartiras » — 5 slides 1080x1350 (panorama continu 5400x1350).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const P = (n) => 'file://' + path.join(__dirname, '..', 'video-invitation', 'assets', n);
const W = 1080, H = 1350, N = 5;
const S = (k, x) => k * W + x; // x dans la slide k
const slides = [
 { k: 1, num: '01', title: 'Tu sauras reconnaître la voix de Dieu', body: 'Sa Parole, la paix intérieure, les songes, les conseils, les circonstances : comment Dieu parle, et comment la distinguer de tes pensées et des fausses voix.', who: 'Apôtre Achille Mantanvi', when: 'Sam. 12 · 10h30', img: 'achille' },
 { k: 2, num: '02', title: 'Tu sauras quoi faire quand Dieu parle', body: 'Passer de l’écoute à l’obéissance : vérifier la parole reçue, attendre le bon moment, demander conseil et rendre compte à tes responsables.', who: 'Prophétesse Pélagie Mantanvi', when: 'Sam. 12 · 11h15', img: 'pelagie' },
 { k: 3, num: '03', title: 'Tu découvriras tes dons et tu recevras une prière', body: 'Découvrir les dons spirituels, grandir dans leur exercice pour édifier les autres, puis vivre un temps de prière et de rencontres individuelles.', who: 'Prophète Herman Mensah', when: 'Sam. 12 · 13h', img: 'herman' },
];
const slideHtml = slides.map((s) => `
<div class="num" style="left:${S(s.k, -70)}px">${s.num}</div>
<div class="cnt" style="left:${S(s.k, 0)}px;top:60px">${s.k + 1} / 5</div>
<div class="ttl" style="left:${S(s.k, 70)}px">${s.title}</div>
<div class="bdy" style="left:${S(s.k, 70)}px">${s.body}</div>
<div class="who" style="left:${S(s.k, 70)}px"><img src="${P(s.img + '.png')}"><div><b>${s.who}</b><i>${s.when}</i></div></div>
`).join('');
const logo = (k) => `<img class="logo" style="left:${S(k, 70)}px" src="${A('zone242_wordmark_blanc.png')}">`;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W * N}px;height:${H}px;overflow:hidden;font-family:M,sans-serif;color:#fff;position:relative;background:#f4202a}
#bg{position:absolute;inset:0;background:
 ${[0, 1, 2, 3, 4].map((k) => `radial-gradient(ellipse 420px 380px at ${S(k, 540)}px ${k == 0 ? 520 : 400}px,#ffe6c0 0%,#ffb877 38%,rgba(255,120,70,0) 100%)`).join(',')},
 radial-gradient(ellipse 60% 28% at 50% 108%,#ff9a1a 0%,#ff4a2a 45%,rgba(255,40,44,0) 80%),
 linear-gradient(180deg,#ff2530 0%,#ff2c2c 55%,#f21a24 100%)}
#arc{position:absolute;left:0;top:0}
#grain{position:absolute;left:0;top:0;width:${W * N}px;height:${H}px;opacity:.9;mix-blend-mode:overlay;pointer-events:none}
.logo{position:absolute;top:64px;width:168px}
.cnt{position:absolute;width:1010px;text-align:right;font-weight:800;font-size:26px;letter-spacing:.2em;top:70px}
.num{position:absolute;top:150px;font-weight:900;font-size:540px;line-height:.9;letter-spacing:-.07em;color:#ff8803;-webkit-text-stroke:5px #fff1d6;paint-order:stroke fill;text-shadow:0 16px 0 #a3140c,0 30px 50px rgba(110,0,10,.4)}
.ttl{position:absolute;top:690px;width:940px;font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-.025em;text-shadow:0 6px 0 rgba(120,0,10,.3)}
.bdy{position:absolute;top:960px;width:900px;font-weight:700;font-size:31px;line-height:1.38;color:#fff1d6}
.who{position:absolute;top:1148px;display:flex;align-items:center;gap:20px;background:#150400;padding:12px 40px 12px 12px;border-radius:70px}
.who img{width:84px;height:84px;border-radius:50%;object-fit:cover;border:4px solid #ff8803}
.who b{display:block;font-weight:900;font-size:27px}
.who i{display:block;font-style:normal;font-weight:700;font-size:23px;color:#ffb877;margin-top:3px}
.tag{position:absolute;font-weight:800;font-size:27px;letter-spacing:.2em;text-transform:uppercase}
.big{position:absolute;font-weight:900;text-transform:uppercase;line-height:.88;letter-spacing:-.04em;white-space:nowrap}
.or{color:#ff8803;-webkit-text-stroke:5px #fff1d6;paint-order:stroke fill;text-shadow:0 14px 0 #a3140c,0 26px 40px rgba(110,0,10,.4)}
.pill{position:absolute;background:#150400;color:#fff;font-weight:900;border-radius:60px;white-space:nowrap}
.box{position:absolute;background:#ff8803;color:#150400;text-align:center;font-weight:900;text-transform:uppercase}
</style></head><body>
<div id="bg"></div>
<svg id="arc" width="${W * N}" height="${H}">
 <defs><filter id="bl"><feGaussianBlur stdDeviation="14"/></filter></defs>
 <path d="M -150 640 Q ${W * N / 2} -360 ${W * N + 150} 640" fill="none" stroke="#fff1d6" stroke-width="46" opacity=".5" filter="url(#bl)"/>
 <path id="rib" d="${(() => { let d = 'M -20 1310'; for (let i = 0; i < N * 2; i++) { const x = i * W / 2; d += ` Q ${x + W / 4} ${i % 2 ? 1350 : 1255} ${x + W / 2} 1305`; } return d; })()}" fill="none" stroke="#ff8803" stroke-width="12" stroke-linecap="round"/>
 ${[1, 2, 3, 4].map((k) => `<circle cx="${k * W}" cy="1305" r="17" fill="#fff"/><circle cx="${k * W}" cy="1305" r="26" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/>`).join('')}
</svg>
${slideHtml}
${[0, 1, 2, 3, 4].map(logo).join('')}

<!-- Slide 0 : couverture -->
<div class="tag" style="left:70px;top:170px;font-size:26px">Weekend prophétique · 11 → 13 déc. 2026</div>
<div class="big or" id="c1" style="left:60px;top:250px;font-size:470px">3</div>
<div class="big or" id="c2" style="left:420px;top:300px;font-size:215px">CHOSES</div>
<div class="big" id="c3" style="left:70px;top:760px;font-size:96px;text-shadow:0 7px 0 rgba(120,0,10,.3)">AVEC LESQUELLES</div>
<div class="big" id="c4" style="left:70px;top:870px;font-size:152px;text-shadow:0 9px 0 rgba(120,0,10,.3)">TU REPARTIRAS.</div>
<div class="pill" style="left:70px;top:1100px;font-size:34px;padding:22px 48px;background:#ff8803;color:#150400">Glisse pour découvrir  →</div>

<!-- Slide 4 : appel -->
<div class="tag" style="left:${S(4, 70)}px;top:170px">Ce weekend à ZONE 242</div>
<div class="big or" id="v1" style="left:${S(4, 70)}px;top:240px;font-size:330px">VIENS.</div>
${[['VEN.', '11', '19H45', 'Soirée prophétique'], ['SAM.', '12', '9H30', 'École des prophètes'], ['DIM.', '13', '8H45', 'Culte de dimanche']].map(([d, n, h, t], i) => `
<div class="box" style="left:${S(4, 70 + i * 322)}px;top:590px;width:290px;height:300px;padding-top:26px"><div style="font-size:44px">${d}</div><div style="font-size:130px;line-height:.95;letter-spacing:-.05em">${n}</div><div style="font-size:42px;line-height:1.1">DÉC</div></div>
<div class="pill" style="left:${S(4, 70 + i * 322 + 40)}px;top:860px;font-size:36px;padding:14px 34px;background:#150400">${h}</div>
<div class="tag" style="left:${S(4, 70 + i * 322)}px;top:950px;width:290px;text-align:center;font-size:20px;letter-spacing:.08em;line-height:1.3">${t}</div>`).join('')}
<div class="pill" style="left:${S(4, 70)}px;top:1060px;width:940px;text-align:center;font-size:34px;padding:30px 0;background:#ff8803;color:#150400;box-shadow:0 0 0 12px rgba(255,255,255,.5)">zone-242.com/zone-prophetique</div>
<div class="tag" style="left:${S(4, 70)}px;top:1190px;width:940px;text-align:center;font-size:21px;letter-spacing:.08em">ZONE 242 · Sikècodji, rue de Golf FM · 01 41 62 77 77</div>

<svg id="grain" viewBox="0 0 ${W * N} ${H}"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<script>
document.fonts.ready.then(()=>{
 const fit=(id,w)=>{const e=document.getElementById(id);let s=parseFloat(e.style.fontSize);while(e.scrollWidth>w&&s>20){s-=4;e.style.fontSize=s+'px'}};
 fit('c2',520);fit('c3',940);fit('c4',940);fit('v1',940);
 document.body.dataset.ready=1});
</script>
</body></html>`;
(async () => {
  const tmp = path.join(__dirname, '_t.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: W * N, height: H }, deviceScaleFactor: 2 });
  await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ready]');
  await pg.screenshot({ path: path.join(__dirname, '_pano.png') });
  await b.close(); fs.unlinkSync(tmp); console.log('OK');
})();
