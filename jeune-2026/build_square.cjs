// Affiche carrée + vidéo carrée du jeûne ZONE 242 (gabarit 1080x1080).
// Usage : node build_square.cjs 1 image   -> affiches/J01_carre_2160.png (HD 2160x2160)
//         node build_square.cjs 1 video   -> videos/J01_carre.mp4 (1080x1080, 30 fps, 7 s)
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const DAYS = {
  1: { n: 1, dow: 'MER.', d: 2, theme: 'Purification', who: 'Apôtre Amos', whoFull: 'Apôtre|AMOS ELITE', photo: 'assets/apotre_amos_cutout.png', mode: 'online' },
};

const rel = (p) => 'file://' + path.join(__dirname, p);
const DUR = 7;

function bar(day) {
  if (day.mode === 'online') return { a: 'EN LIGNE', b: '22H', c: 'Groupe WhatsApp de l’Église' };
  if (day.mode === 'home') return { a: 'CHEZ SOI', b: '', c: 'Prière personnelle' };
  return { a: 'ZONE 242', b: day.time, c: 'Sikècodji · rue de Golf FM' };
}

function html(day) {
  const b = bar(day);
  const dots = Array.from({ length: 12 }, (_, i) =>
    `<i class="${i + 1 < day.n ? 'done' : i + 1 === day.n ? 'now' : ''}"></i>`).join('');
  const [role, name] = (day.whoFull || '|').split('|');
  const long = day.theme.length > 14;
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${rel('assets/montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${rel('assets/montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${rel('assets/montserrat-latin-700-normal.woff2')})}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1080px;overflow:hidden;font-family:M,sans-serif;color:#fff;position:relative;background:#f4202a}
.bg{position:absolute;inset:-260px;
 background:
  radial-gradient(ellipse 36% 32% at 50% 50%, #fff4dc 0%, #ffd49c 24%, #ff8c66 50%, rgba(255,60,50,0) 80%),
  radial-gradient(ellipse 80% 38% at 50% 92%, #ff9a1a 0%, #ff4a2a 40%, rgba(255,40,44,0) 74%),
  linear-gradient(180deg,#ff2530 0%,#ff2c2c 55%,#f21a24 100%);
 animation:glow ${DUR}s ease-out both}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 80% 80% at 50% 50%,rgba(0,0,0,0) 55%,rgba(90,0,8,.38) 100%)}
.grain{position:absolute;inset:-20px;width:1120px;height:1120px;opacity:.9;mix-blend-mode:overlay;pointer-events:none;animation:jit .12s steps(1) infinite}
.grain2{position:absolute;inset:0;opacity:.18;mix-blend-mode:soft-light;pointer-events:none}
.streak{position:absolute;left:-10%;top:780px;width:120%;height:200px;transform:rotate(-8deg);
 background:linear-gradient(90deg,rgba(255,160,40,0),rgba(255,170,50,.5),rgba(255,160,40,0));filter:blur(34px);animation:streak ${DUR}s ease-in-out both}
.stage{position:absolute;inset:0;animation:drift ${DUR}s linear both}
.logo{position:absolute;left:48px;top:40px;width:178px;animation:fade 1s .1s both}
.tag{position:absolute;right:48px;top:54px;font-weight:800;font-size:19px;letter-spacing:.18em;text-align:right;line-height:1.5;animation:fade 1s .2s both}
.tag b{display:block;font-weight:900;color:#ffd097}
.num{position:absolute;left:34px;top:104px;font-weight:900;font-size:760px;line-height:.8;letter-spacing:-.06em;color:#ff8803;
 text-shadow:0 0 34px rgba(255,241,214,.6),0 12px 0 rgba(160,50,0,.2);-webkit-text-stroke:4px #fff1d6;paint-order:stroke fill;
 animation:numin 1.1s .15s cubic-bezier(.2,.8,.2,1) both}
.photo{position:absolute;right:-6px;top:214px;width:720px;-webkit-mask-image:linear-gradient(#000 74%,transparent 99%);mask-image:linear-gradient(#000 74%,transparent 99%);filter:contrast(1.06) drop-shadow(0 24px 36px rgba(110,0,10,.35));
 animation:rise 1.2s .55s cubic-bezier(.2,.8,.2,1) both}
.who{position:absolute;left:56px;top:640px;animation:fade .8s 1.3s both}
.who small{display:block;font-weight:800;font-size:26px;color:#150400;letter-spacing:.04em}
.who b{display:block;font-weight:900;font-size:50px;line-height:.95;color:#150400;letter-spacing:-.01em}
.kick{position:absolute;left:0;right:0;top:774px;text-align:center;font-weight:800;font-size:22px;letter-spacing:.42em;animation:fade .7s 1.5s both}
.theme{position:absolute;left:40px;right:40px;top:806px;text-align:center;font-weight:900;text-transform:uppercase;
 font-size:${long ? 78 : 112}px;line-height:1;letter-spacing:-.01em;text-shadow:0 5px 0 rgba(120,0,10,.28);animation:reveal 1s 1.55s cubic-bezier(.2,.8,.2,1) both}
.row{position:absolute;left:48px;right:48px;top:932px;height:98px;display:flex;gap:16px;animation:up .9s 2.2s cubic-bezier(.2,.8,.2,1) both}
.date{width:214px;background:#ff8803;color:#150400;text-align:center;display:flex;flex-direction:column;justify-content:center}
.date b{font-weight:900;font-size:46px;line-height:.95;letter-spacing:-.03em;white-space:nowrap}
.date span{font-weight:800;font-size:20px;letter-spacing:.12em;margin-top:6px}
.info{flex:1;background:#0c0c0c;padding:0 28px;display:flex;flex-direction:column;justify-content:center}
.info .a{font-weight:900;font-size:40px;letter-spacing:.02em;line-height:1}
.info .a em{font-style:normal;color:#ff8803;margin-left:16px}
.info .c{font-weight:700;font-size:21px;color:#ddd;margin-top:9px}
.dots{position:absolute;left:48px;right:48px;top:1044px;display:flex;gap:9px;animation:fade .8s 2.6s both}
.dots i{flex:1;height:6px;background:rgba(255,255,255,.3)}
.dots i.done{background:#fff}.dots i.now{background:#ff8803;animation:pulse 1.2s 3s ease-in-out infinite}
@keyframes glow{0%{transform:scale(.82);opacity:.2}35%{opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes streak{0%{transform:rotate(-8deg) translateX(-30%);opacity:0}40%{opacity:1}100%{transform:rotate(-8deg) translateX(14%);opacity:.8}}
@keyframes drift{0%{transform:scale(1)}100%{transform:scale(1.035)}}
@keyframes jit{0%{transform:translate(0,0)}25%{transform:translate(-14px,9px)}50%{transform:translate(11px,-12px)}75%{transform:translate(-7px,-15px)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes numin{from{opacity:0;transform:translateX(-90px) scale(.96)}to{opacity:1;transform:none}}
@keyframes rise{from{opacity:0;transform:translateY(120px)}to{opacity:1;transform:none}}
@keyframes reveal{from{clip-path:inset(0 100% 0 0);opacity:.2}to{clip-path:inset(0 0 0 0);opacity:1}}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
</style></head><body>
<div class="bg"></div><div class="streak"></div>
<div class="stage">
<img class="logo" src="${rel('assets/zone242_wordmark_blanc.png')}">
<div class="tag">12 JOURS DE JEÛNE<br>ET DE CONSÉCRATION<b>JOUR ${day.n} SUR 12</b></div>
<div class="num">${day.n}</div>
${day.photo ? `<img class="photo" src="${rel(day.photo)}">` : ''}
${day.photo ? `<div class="who"><small>${role}</small><b>${name.replace(' ', '<br>')}</b></div>` : ''}
<div class="theme">${day.theme}</div>
<div class="row"><div class="date"><b>${String(day.d).padStart(2, '0')} DÉC</b><span>${day.dow} 2026</span></div>
<div class="info"><div class="a">${b.a}${b.b ? `<em>${b.b}</em>` : ''}</div><div class="c">${b.c}</div></div></div>
<div class="dots">${dots}</div>
</div>
<div class="vig"></div>
<svg class="grain" viewBox="0 0 1120 1120"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="${day.n}"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
</body></html>`;
}

async function seek(page, ms) {
  await page.evaluate((t) => {
    document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t; });
  }, ms);
}

(async () => {
  const n = Number(process.argv[2] || 1);
  const mode = process.argv[3] || 'image';
  const day = DAYS[n];
  const tag = `J${String(n).padStart(2, '0')}`;
  const tmp = path.join(__dirname, `_${tag}_sq.html`);
  fs.writeFileSync(tmp, html(day));
  const browser = await chromium.launch();
  if (mode === 'image') {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
    await page.goto('file://' + tmp);
    await page.evaluate(() => document.fonts.ready);
    await seek(page, DUR * 1000);
    fs.mkdirSync(path.join(__dirname, 'affiches'), { recursive: true });
    const out = path.join(__dirname, `affiches/${tag}_carre_2160.png`);
    await page.screenshot({ path: out });
    console.log('OK', out);
  } else {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
    await page.goto('file://' + tmp);
    await page.evaluate(() => document.fonts.ready);
    const frames = path.join(__dirname, `_frames_${tag}`);
    fs.rmSync(frames, { recursive: true, force: true });
    fs.mkdirSync(frames);
    const FPS = 30, N = DUR * FPS;
    for (let i = 0; i < N; i++) {
      await seek(page, (i / FPS) * 1000);
      await page.screenshot({ path: path.join(frames, `f${String(i).padStart(4, '0')}.png`) });
    }
    fs.mkdirSync(path.join(__dirname, 'videos'), { recursive: true });
    const out = path.join(__dirname, `videos/${tag}_carre.mp4`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(frames, 'f%04d.png'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'slow', '-movflags', '+faststart', out]);
    fs.rmSync(frames, { recursive: true, force: true });
    console.log('OK', out);
  }
  await browser.close();
  fs.unlinkSync(tmp);
})();
