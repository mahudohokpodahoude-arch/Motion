// Vidéo d'invitation 30 s (9:16, 1080x1920, 30 fps) — École des Prophètes, ZONE 242.
// Usage : node build.cjs [preview t1 t2 ...]  |  node build.cjs video
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const R = (p) => 'file://' + path.join(__dirname, p);
const FA = (n) => R('../assets/' + n);

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${FA('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${FA('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${FA('montserrat-latin-700-normal.woff2')})}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;color:#fff;position:relative;background:#f4202a}
#bg{position:absolute;inset:-300px;background:
 radial-gradient(ellipse 40% 30% at 50% 50%, #ffe0b4 0%, #ffb072 26%, #ff7048 54%, rgba(255,60,50,0) 82%),
 radial-gradient(ellipse 90% 40% at 50% 100%, #ff9a1a 0%, #ff4a2a 40%, rgba(255,40,44,0) 74%),
 linear-gradient(180deg,#ff2530 0%,#ff2c2c 55%,#f21a24 100%)}
#streak{position:absolute;left:-10%;top:1400px;width:120%;height:260px;transform:rotate(-8deg);background:linear-gradient(90deg,rgba(255,160,40,0),rgba(255,170,50,.55),rgba(255,160,40,0));filter:blur(40px)}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse 85% 75% at 50% 50%,rgba(0,0,0,0) 55%,rgba(90,0,8,.42) 100%)}
#flash{position:absolute;inset:0;background:#fff1d6;opacity:0;mix-blend-mode:soft-light}
#grain{position:absolute;inset:-20px;width:1120px;height:1960px;opacity:.9;mix-blend-mode:overlay;pointer-events:none}
.it{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap;opacity:0}
.big{font-weight:900;text-transform:uppercase;line-height:.9;letter-spacing:-.03em}
.or{color:#ff8803;-webkit-text-stroke:3px #fff1d6;paint-order:stroke fill;text-shadow:0 12px 0 #a3140c,0 22px 40px rgba(110,0,10,.45)}
.wh{color:#fff;text-shadow:0 8px 0 rgba(120,0,10,.28)}
.dk{color:#150400}
.fit{display:inline-block;width:max-content}
.tag{font-weight:800;font-size:27px;letter-spacing:.2em;text-transform:uppercase}
.box{position:absolute;background:#ff8803;color:#150400;font-weight:900;text-align:center;text-transform:uppercase}
.circ{position:absolute;border-radius:50%;overflow:hidden;border:12px solid #fff1d6;box-shadow:0 30px 60px rgba(110,0,10,.45)}
.circ img{width:100%;height:100%;object-fit:cover;filter:contrast(1.04)}
#bar{position:absolute;left:0;bottom:0;height:12px;background:#ff8803;width:0}
</style></head><body>
<div id="bg"></div><div id="streak"></div><div id="flash"></div>
<div id="stage"></div>
<div id="vig"></div>
<svg id="grain" viewBox="0 0 1120 1960"><filter id="gn"><feTurbulence id="tb" type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="1"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<div id="bar"></div>
<script>
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eob=(p)=>{const c=1.9;p=clamp(p)-1;return 1+(c+1)*p*p*p+c*p*p};
const eox=(p)=>p>=1?1:1-Math.pow(2,-10*clamp(p));
const IT=[]; const stage=document.getElementById('stage');
function add(o){const d=document.createElement('div');d.className='it '+(o.cls||'');d.style.top=o.top+'px';
 if(o.left!=null)d.style.left=o.left+'px'; if(o.w)d.style.width=o.w+'px';
 d.innerHTML=o.h; if(o.css)d.style.cssText+=';'+o.css; stage.appendChild(d); o.el=d; o.d=o.d||.38; IT.push(o); return d;}
const fit=(el,max,wmax)=>{el.style.fontSize=max+'px';const f=el.querySelector('.fit')||el;let s=max;while(f.scrollWidth>wmax&&s>20){s-=4;el.style.fontSize=s+'px'}};

// ---- SCÈNE A : accroche (0-4 s)
add({s:0,e:1,top:640,cls:'big or',h:'<span class="fit">DIEU</span>',a:'slam',fs:440,fw:980});
add({s:1,e:2,top:640,cls:'big wh',h:'<span class="fit">PARLE.</span>',a:'slam',fs:340,fw:980});
add({s:2,e:3,top:700,cls:'big wh',h:'<span class="fit">L’ENTENDS-</span>',a:'slam',fs:270,fw:980});
add({s:3,e:4,top:620,cls:'big or',h:'<span class="fit">TU ?</span>',a:'slam',fs:560,fw:980});
// ---- SCÈNE B : titre (4-8 s)
add({s:4,e:8,top:70,left:0,w:1080,h:'<img src="${FA('zone242_wordmark_blanc.png')}" style="width:230px">',a:'fade'});
add({s:4,e:8,top:200,cls:'tag',h:'12 JOURS DE JEÛNE ET DE CONSÉCRATION',a:'up',d:.5});
add({s:4,e:8,top:560,cls:'big or',h:'<span class="fit">ÉCOLE</span>',a:'slam',fs:390,fw:980});
add({s:4.25,e:8,top:960,cls:'big wh',h:'<span class="fit">DES PROPHÈTES</span>',a:'slam',fs:170,fw:980});
add({s:5.5,e:8,top:1240,h:'<span style="display:inline-block;background:#150400;padding:22px 44px;font-weight:900;font-size:52px;letter-spacing:.06em">SAMEDI 12 DÉCEMBRE · 9H30</span>',a:'up',d:.45});
add({s:6.5,e:8,top:1420,cls:'tag',h:'ZONE 242 · SIKÈCODJI',a:'fade'});
// ---- SCÈNE C : intervenants (8-17 s)
const SP=[['pelagie','Prophétesse','PÉLAGIE','MANTANVI',8],['achille','Apôtre','ACHILLE','MANTANVI',11],['herman','Prophète','HERMAN','MENSAH',14]];
add({s:8,e:17,top:185,cls:'tag',h:'AVEC',a:'up'});
add({s:8,e:17,top:60,left:0,w:1080,h:'<img src="${FA('zone242_wordmark_blanc.png')}" style="width:200px">',a:'fade'});
for(const [id,role,first,last,s] of SP){
 add({s,e:s+3,top:250,left:190,w:700,css:'height:700px;text-align:left',h:'<div class="circ" style="left:0;top:0;width:700px;height:700px;background:#ff8803;border-color:#ff8803;transform:translate(34px,34px)"></div><div class="circ" style="left:0;top:0;width:700px;height:700px"><img src="${R('assets/')}'+id+'.png"></div>',a:'zoom',d:.5});
 add({s:s+.2,e:s+3,top:1000,h:'<span style="display:inline-block;background:#150400;color:#fff;padding:12px 34px;font-weight:800;font-size:38px;letter-spacing:.3em;text-transform:uppercase">'+role+'</span>',a:'left'});
 add({s:s+.3,e:s+3,top:1110,cls:'big wh',h:'<span class="fit">'+first+'</span>',a:'left',fs:260,fw:960});
 add({s:s+.55,e:s+3,top:1400,h:'<span class="fit" style="background:#ff8803;color:#150400;padding:6px 40px;font-weight:900;font-size:110px;letter-spacing:.02em">'+last+'</span>',a:'right'});
}
// ---- SCÈNE D : thèmes (17-23 s)
const TH=[['RECONNAÎTRE','LA VOIX DE DIEU'],['AGIR','QUAND DIEU PARLE'],['DÉCOUVRIR','LES DONS'],['PERCÉE','PROPHÉTIQUE'],['CHAMBRES','PROPHÉTIQUES']];
add({s:17,e:23,top:130,left:0,w:1080,h:'<img src="${FA('zone242_wordmark_blanc.png')}" style="width:200px">',a:'fade'});
add({s:17,e:23,top:230,cls:'tag',h:'AU PROGRAMME',a:'up'});
TH.forEach((t,i)=>{const s=17+i*1.2,e=i==4?23:s+1.2;
 add({s,e,top:600,cls:'tag',h:'0'+(i+1)+' / 05',a:'fade',css:'color:#8a0a10'});
 add({s,e,top:700,cls:'big or',h:'<span class="fit">'+t[0]+'</span>',a:'slam',fs:210,fw:980});
 add({s:s+.12,e,top:960,cls:'big wh',h:'<span class="fit">'+t[1]+'</span>',a:'slam',fs:140,fw:980});
});
add({s:17,e:23,top:1560,h:'<div style="display:flex;gap:10px;justify-content:center">'+[0,1,2,3,4].map(i=>'<i data-th="'+i+'" style="display:block;width:110px;height:10px;background:rgba(255,255,255,.35)"></i>').join('')+'</div>',a:'fade'});
// ---- SCÈNE E : date (23-27 s)
add({s:23,e:27,top:150,left:0,w:1080,h:'<img src="${FA('zone242_wordmark_blanc.png')}" style="width:200px">',a:'fade'});
add({s:23,e:27,top:260,cls:'tag',h:'RENDEZ-VOUS',a:'up'});
add({s:23,e:27,top:420,cls:'big wh',h:'<span class="fit">ÉCOLE DES PROPHÈTES</span>',a:'slam',fs:120,fw:980});
add({s:23.4,e:27,top:620,left:50,w:480,css:'height:520px;text-align:left',h:'<div class="box" style="left:0;top:0;width:440px;height:480px;padding-top:36px"><div style="font-size:62px;letter-spacing:.04em">SAM.</div><div style="font-size:190px;line-height:.9;letter-spacing:-.04em">12</div><div style="font-size:92px;line-height:1;letter-spacing:-.02em">DÉC</div><div style="font-size:50px;margin-top:6px">2026</div></div>',a:'left',d:.5});
add({s:23.8,e:27,top:620,left:570,w:480,css:'height:520px;text-align:left',h:'<div class="box" style="left:0;top:0;width:460px;height:480px;padding-top:80px"><div style="font-size:40px;letter-spacing:.2em">ACCUEIL</div><div style="font-size:150px;line-height:1;letter-spacing:-.05em;margin-top:30px">9H30</div></div>',a:'right',d:.5});
add({s:24.4,e:27,top:1190,cls:'big wh',h:'<span class="fit">RUPTURE DU JEÛNE · REPAS ENSEMBLE</span>',a:'up',fs:46,fw:980,css:'font-weight:800;letter-spacing:.04em'});
add({s:24.9,e:27,top:1330,h:'<span style="display:inline-block;background:#150400;padding:24px 36px;font-weight:900;font-size:34px;letter-spacing:.03em">GRATUIT · INSCRIPTION : ZONE-242.COM</span>',a:'up',d:.45});
// ---- SCÈNE F : appel (27-30 s)
add({s:27,e:31,top:360,cls:'big or',h:'<span class="fit">VIENS.</span>',a:'slam',fs:460,fw:980});
add({s:27.5,e:31,top:820,cls:'big wh',h:'<span class="fit">INVITE</span>',a:'slam',fs:300,fw:980});
add({s:28,e:31,top:1090,cls:'big wh',h:'<span class="fit">QUELQU’UN.</span>',a:'slam',fs:250,fw:980});
add({s:28.4,e:31,top:1390,left:0,w:1080,h:'<img src="${FA('logos_milmo_zone242_blanc.png')}" style="width:300px">',a:'fade'});
add({s:28.6,e:31,top:1720,cls:'tag',h:'SIKÈCODJI, RUE DE GOLF FM · COTONOU',a:'up',css:'font-size:30px'});
add({s:28.8,e:31,top:1780,cls:'tag',h:'01 41 62 77 77',a:'up',css:'font-size:40px;color:#ffd097'});

document.fonts.ready.then(()=>{for(const o of IT){if(o.fs)fit(o.el,o.fs,o.fw)} document.body.dataset.ready=1});

function render(t,frame){
 const beat=(t%.5), env=Math.exp(-beat*9);
 document.getElementById('bg').style.transform='scale('+(1+.05*env+.02*Math.sin(t*.8))+')';
 document.getElementById('flash').style.opacity=(.35*env).toFixed(3);
 document.getElementById('streak').style.transform='rotate(-8deg) translateX('+((t/30)*40-20)+'%)';
 document.getElementById('tb').setAttribute('seed',1+(frame>>1));
 document.getElementById('bar').style.width=(t>=4?(t/30*100):0)+'%';
 document.querySelectorAll('[data-th]').forEach(i=>{const k=+i.dataset.th;i.style.background=(t>=17+k*1.2)?'#ff8803':'rgba(255,255,255,.35)'});
 for(const o of IT){const el=o.el;
  if(t<o.s||t>=o.e){el.style.opacity=0;continue}
  const p=(t-o.s)/o.d; let x=0,y=0,sc=1,op=clamp(p*2.5);
  if(o.a=='slam'){const q=eob(p);sc=1.5-.5*q;op=clamp(.35+p*4)}
  else if(o.a=='zoom'){const q=eob(p);sc=.55+.45*q}
  else if(o.a=='left'){x=-(1-eox(p))*700}
  else if(o.a=='right'){x=(1-eox(p))*700}
  else if(o.a=='up'){y=(1-eox(p))*90}
  const out=o.e<31?clamp((o.e-t)/.03):1;
  el.style.opacity=(op*out).toFixed(3);
  el.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px) scale('+sc.toFixed(4)+')';
 }
}
</script></body></html>`;

(async () => {
  const mode = process.argv[2] || 'preview';
  const tmp = path.join(__dirname, '_v.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ready]');
  if (mode === 'preview') {
    const ts = process.argv.slice(3).map(Number);
    for (const t of ts) { await pg.evaluate(([t]) => render(t, Math.round(t * 30)), [t]);
      await pg.screenshot({ path: `/tmp/claude-0/-home-user-Motion/12d4e777-c4b0-5943-90a7-86ae1ad87cca/scratchpad/v_${t}.png` }); }
  } else {
    const fr = path.join(__dirname, '_frames'); fs.rmSync(fr, { recursive: true, force: true }); fs.mkdirSync(fr);
    for (let i = 0; i < 900; i++) {
      await pg.evaluate(([t, i]) => render(t, i), [i / 30, i]);
      await pg.screenshot({ path: path.join(fr, `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 93 });
    }
    console.log('frames ok');
  }
  await b.close(); fs.unlinkSync(tmp);
})();
