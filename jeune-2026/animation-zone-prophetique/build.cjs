// Animation « ZONE PROPHÉTIQUE » — 1920x1080, 30 fps, 8 s.
// Usage : node build.cjs preview t1 t2 ...   |   node build.cjs video
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = (n) => 'file://' + path.join(__dirname, '..', 'assets', n);
const DUR = 8;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:900;src:url(${A('montserrat-latin-900-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${A('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${A('montserrat-latin-700-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;overflow:hidden;font-family:M,sans-serif;color:#fff;position:relative;background:#2a0306}
#bg{position:absolute;inset:-200px;background:
 radial-gradient(circle 620px at 50% 50%,#ffe6c0 0%,#ffb877 34%,#ff6a44 62%,rgba(255,40,44,0) 100%),
 radial-gradient(ellipse 80% 40% at 50% 112%,#ff9a1a 0%,#ff4a2a 46%,rgba(255,40,44,0) 80%),
 linear-gradient(180deg,#ff2530 0%,#ff2c2c 55%,#c4101a 100%);transform-origin:50% 50%}
#dark{position:absolute;inset:0;background:#1a0204}
#flash{position:absolute;inset:0;background:#fff1d6;opacity:0}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse 75% 75% at 50% 50%,rgba(0,0,0,0) 50%,rgba(70,0,8,.55) 100%)}
#grain{position:absolute;inset:-20px;width:1960px;height:1120px;opacity:.9;mix-blend-mode:overlay;pointer-events:none}
.it{position:absolute;opacity:0;white-space:nowrap}
.big{font-weight:900;text-transform:uppercase;line-height:.9;letter-spacing:-.03em}
.ch{display:inline-block;will-change:transform}
.or{color:#ff8803;-webkit-text-stroke:5px #fff1d6;paint-order:stroke fill;text-shadow:0 14px 0 #a3140c,0 26px 50px rgba(110,0,10,.45)}
.wh{color:#fff;text-shadow:0 10px 0 rgba(120,0,10,.35),0 20px 40px rgba(60,0,8,.4)}
.tag{font-weight:800;letter-spacing:.24em;text-transform:uppercase;text-shadow:0 3px 12px rgba(100,0,10,.45)}
.box{background:#ff8803;color:#150400;text-align:center;font-weight:900;text-transform:uppercase;width:430px;height:170px;padding-top:20px}
.box b{display:block;font-size:62px;line-height:1;letter-spacing:-.02em}
.box i{display:block;font-style:normal;font-size:34px;font-weight:800;margin-top:10px;letter-spacing:.06em}
.pill{background:#150400;color:#fff;font-weight:900;border-radius:60px;padding:22px 56px;font-size:38px;letter-spacing:.03em}
svg.ring{position:absolute;left:0;top:0}
</style></head><body>
<div id="dark"></div><div id="bg"></div>
<svg class="ring" width="1920" height="1080"><g id="rings" style="transform-origin:960px 540px">
 <circle cx="960" cy="540" r="470" fill="none" stroke="#fff1d6" stroke-width="3" stroke-dasharray="3 22" opacity=".8"/>
 <circle cx="960" cy="540" r="560" fill="none" stroke="#fff1d6" stroke-width="2" stroke-dasharray="120 60" opacity=".45"/>
</g><g id="emb"></g></svg>
<img id="logo" class="it" src="${A('zone242_wordmark_blanc.png')}" style="left:84px;top:50px;width:210px">
<div id="t1" class="it tag" style="left:0;width:1920px;top:104px;text-align:center;font-size:34px">Weekend prophétique · 11 – 13 décembre 2026</div>
<div id="zone" class="it big wh" style="left:0;width:1920px;top:210px;text-align:center;font-size:300px"></div>
<div id="proph" class="it big or" style="left:0;width:1920px;top:480px;text-align:center;font-size:200px"></div>
<div id="b0" class="it box" style="left:200px;top:770px"><b>VEN. 11 DÉC</b><i>19H45</i></div>
<div id="b1" class="it box" style="left:745px;top:770px"><b>SAM. 12 DÉC</b><i>9H30</i></div>
<div id="b2" class="it box" style="left:1290px;top:770px"><b>DIM. 13 DÉC</b><i>8H45</i></div>
<div id="url" class="it pill" style="left:0;width:fit-content;top:978px">zone-242.com/zone-prophetique</div>
<div id="vig"></div><div id="flash"></div>
<svg id="grain" viewBox="0 0 1960 1120"><filter id="gn"><feTurbulence id="tb" type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="1"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 2.2 -.55"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
<script>
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eob=(p)=>{const c=1.8;p=clamp(p)-1;return 1+(c+1)*p*p*p+c*p*p};
const eox=(p)=>p>=1?1:1-Math.pow(2,-10*clamp(p));
const $=(i)=>document.getElementById(i);
function letters(id,txt){const e=$(id);e.innerHTML=txt.split('').map(c=>'<span class="ch">'+c+'</span>').join('');return [...e.querySelectorAll('.ch')]}
let L1,L2;
// graines de braises (déterministes)
const EMB=[];let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
for(let i=0;i<46;i++)EMB.push({x:rnd()*1920,y0:rnd()*1300,v:60+rnd()*120,r:2+rnd()*5,d:rnd()*3});
const emb=$('emb');EMB.forEach(()=>{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('fill','#ffd7a3');emb.appendChild(c)});
document.fonts.ready.then(()=>{
 L1=letters('zone','ZONE');L2=letters('proph','PROPHÉTIQUE');
 const p=$('proph');p.style.fontSize='200px';
 // ajuste PROPHÉTIQUE à 1700 px
 let w=p.scrollWidth,fs=200;const tmp=document.createElement('span');
 p.style.width='auto';p.style.display='inline-block';const w0=p.getBoundingClientRect().width;fs=200*1700/w0;p.style.fontSize=fs+'px';p.style.display='block';p.style.width='1920px';
 $('url').style.left=((1920-$('url').getBoundingClientRect().width)/2)+'px';
 document.body.dataset.ready=1});

function render(t,frame){
 // fond : s'allume, puis respire
 const on=eox(t/1.0);
 $('dark').style.opacity=1-on*1;
 $('bg').style.opacity=on;
 $('bg').style.transform='scale('+(.7+.3*eox(t/1.6)+.015*Math.sin(t*2))+')';
 $('rings').style.transform='rotate('+(t*8)+'deg) scale('+(.8+.2*eox(t/1.4))+')';
 $('rings').style.opacity=clamp((t-.3)/.6);
 $('tb').setAttribute('seed',1+(frame>>1));
 // braises
 [...emb.children].forEach((c,i)=>{const e=EMB[i];const y=1180-((t*e.v+e.y0)%1300);c.setAttribute('cx',e.x+Math.sin(t*1.3+i)*18);c.setAttribute('cy',y);c.setAttribute('r',e.r);c.setAttribute('opacity',(clamp(t-e.d)*.75*clamp((y+40)/200)).toFixed(2))});
 // flash aux impacts
 const hits=[1.0+.0,1.9,4.4,4.8,5.2];let fl=0;hits.forEach((h,i)=>{if(t>=h)fl=Math.max(fl,(i<2?.5:.18)*Math.exp(-(t-h)*9))});
 $('flash').style.opacity=fl.toFixed(3);
 // logo + tag
 $('logo').style.opacity=clamp((t-.5)/.5);
 const t1=$('t1');t1.style.opacity=clamp((t-.7)/.5);t1.style.transform='translateY('+((1-eox((t-.7)/.7))*-30)+'px)';
 // ZONE : lettre par lettre (1.0 s)
 L1.forEach((c,i)=>{const p=(t-(1.0+i*.09))/.32;c.style.opacity=clamp(p*4);const q=eob(p);c.style.transform='translateY('+((1-q)*-160)+'px) scale('+(1.9-.9*q)+') rotate('+((1-q)*(i%2?-8:8))+'deg)'});
 $('zone').style.opacity=t>=1.0?1:0;
 // PROPHÉTIQUE : lettre par lettre (1.9 s)
 L2.forEach((c,i)=>{const p=(t-(1.9+i*.05))/.3;c.style.opacity=clamp(p*4);const q=eob(p);c.style.transform='translateY('+((1-q)*120)+'px) scale('+(1.7-.7*q)+')'});
 $('proph').style.opacity=t>=1.9?1:0;
 $('proph').style.transform='scaleY(1.25)';
 // légère respiration du titre après les impacts
 const br=1+.012*Math.sin(t*3.2)*clamp((t-3)/.5);
 $('zone').style.transform='scale('+br+')';
 // boîtes jours
 [0,1,2].forEach(i=>{const s=4.4+i*.4,p=(t-s)/.5;const b=$('b'+i);b.style.opacity=clamp(p*4);b.style.transform='translateY('+((1-eob(p))*160)+'px) scale('+(.85+.15*eob(p))+')'});
 // url
 const u=$('url');const pu=(t-6.3)/.5;u.style.opacity=clamp(pu*3);u.style.transform='translateY('+((1-eox(pu))*40)+'px)';
}
</script></body></html>`;
(async () => {
  const mode = process.argv[2] || 'preview';
  const tmp = path.join(__dirname, '_a.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + tmp); await pg.waitForSelector('body[data-ready]');
  if (mode === 'preview') {
    for (const t of process.argv.slice(3).map(Number)) {
      await pg.evaluate(([t]) => render(t, Math.round(t * 30)), [t]);
      await pg.screenshot({ path: `/tmp/claude-0/-home-user-Motion/12d4e777-c4b0-5943-90a7-86ae1ad87cca/scratchpad/z_${t}.png` });
    }
  } else {
    const fr = path.join(__dirname, '_frames'); fs.rmSync(fr, { recursive: true, force: true }); fs.mkdirSync(fr);
    for (let i = 0; i < DUR * 30; i++) {
      await pg.evaluate(([t, i]) => render(t, i), [i / 30, i]);
      await pg.screenshot({ path: path.join(fr, `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 93 });
    }
    console.log('frames ok');
  }
  await b.close(); fs.unlinkSync(tmp);
})();
