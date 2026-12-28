// Scène WebGL déterministe : tout est fonction du temps t (secondes)
const VS = `attribute vec2 a;varying vec2 p;void main(){p=vec2((a.x*.5+.5)*1920.,(.5-a.y*.5)*1080.);gl_Position=vec4(a,0.,1.);}`;
const FS = `precision highp float;varying vec2 p;uniform float t;uniform sampler2D sT,sR,sM;
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float h1(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
float io(float x){x=clamp(x,0.,1.);return x<.5?8.*x*x*x*x:1.-pow(-2.*x+2.,4.)/2.;}
float star(vec2 d,float s){d/=s;float r=length(d);return (exp(-abs(d.x)*9.)*exp(-abs(d.y)*.9)+exp(-abs(d.y)*9.)*exp(-abs(d.x)*.9))*.8+exp(-r*r*3.);}
float tw(float a){float x=(t-a)/.9;return x<0.||x>1.?0.:sin(3.14159*x);}
void main(){
 vec2 c=vec2(960.,540.);vec2 q=p-c;
 float lum=ss(0.3,2.6,t);float d=length(q*vec2(.78,1.15));
 vec3 col=mix(vec3(.30,.028,.070),vec3(.045,.003,.012),ss(60.,1050.,d))*(.45+.55*lum);
 float an=atan(q.x,q.y+900.);col+=vec3(.16,.05,.035)*pow(.5+.5*sin(an*26.+t*.25),3.)*ss(700.,-500.,q.y)*.16*lum;
 // caméra : avance lente
 float z=.93+.07*(1.-pow(1.-clamp((t-1.4)/3.8,0.,1.),3.))+.022*clamp((t-5.)/7.,0.,1.);
 vec2 w=q/z;vec2 uv=vec2(w.x/1470.+.5,w.y/667.6+.5);
 vec2 cu=clamp(uv,.002,.998);vec3 M=texture2D(sM,cu).rgb;vec2 U=vec2(148.+cu.x*1004.,196.+cu.y*456.);
 float t1=1.75+(U.x-160.)/900.*1.15,t2=3.+(U.x-245.)/840.*1.15+(U.y-440.)/190.*.12,t3=2.6+(600.-U.x)/440.*.45+clamp((U.y-440.)/120.,0.,1.)*.15;
 float tm=mix(mix(t1,t2,M.r),t3,M.b);if(U.x>1086.)tm=4.35+(U.y-290.)/305.*.55;
 float fl=t<5.?0.:exp(-(t-5.)*2.3);float base=ss(3.4,5.,t);
 // halo et rayons
 vec2 ru=vec2(w.x/1470.*816./1216.+.5,w.y/667.6*.5+.5);vec3 R=texture2D(sR,ru).rgb*step(0.,ru.x)*step(ru.x,1.)*step(0.,ru.y)*step(ru.y,1.);
 float rv=ss(0.,.7,t-tm);
 col+=vec3(1.,.55,.20)*R.g*rv*(.17+.55*fl);col+=vec3(1.,.70,.34)*R.r*(base*.16*(1.+.18*sin(t*1.7))+1.05*fl);
 // titre
 if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){
  vec4 T=texture2D(sT,uv);float pl=texture2D(sM,uv).g;float dt=t-tm;
  float a=T.a*ss(0.,.16,dt);vec3 g=T.rgb;
  float chaud=ss(-.02,.05,dt)*exp(-max(dt-.05,0.)*4.5);g=mix(g,vec3(1.,.93,.74),chaud*.85*pl);
  float x=uv.x+(uv.y-.5)*.22;float b1=(t-5.7)/1.25,b2=(t-9.)/1.35;
  float sh=exp(-pow((x-mix(-.2,1.25,b1))/.035,2.))+.8*exp(-pow((x-mix(-.2,1.25,b2))/.035,2.));
  g+=vec3(1.,.90,.66)*sh*pl*.62+vec3(1.,.8,.5)*fl*pl*.32;
  col=mix(col,g,a);
  col+=vec3(1.,.62,.22)*exp(-pow((dt-.02)/.10,2.))*(pl*.9+T.a*.25);
 }
 // éclats sur les arêtes
 vec2 o=w;
 #define G(X,Y,A,S) col+=vec3(1.,.9,.68)*star(o-vec2(((X)-650.)*1.4641,((Y)-424.)*1.4641),S)*tw(A);
 G(500.,224.,5.05,46.) G(975.,404.,5.35,40.) G(248.,614.,5.6,34.) G(1084.,545.,6.3,40.) G(232.,240.,6.9,36.) G(1112.,296.,7.5,30.) G(745.,274.,8.1,34.) G(500.,224.,9.3,42.) G(975.,404.,9.9,38.) G(1084.,545.,10.5,36.)
 // rideaux de velours : ils se froncent en s'ouvrant
 float sd=q.x<0.?-1.:1.;float X=960.-abs(q.x);float yy=p.y/1080.;
 float k=io((t-.55-.16*yy)/2.3);float br=sin(p.y*.006+t*.9+sd)*7.*(1.-.6*k);
 float W=mix(968.,158.-40.*yy*yy,k)+br*k;float e=X-W;
 col*=1.-.62*exp(-max(e,0.)/70.)*step(0.,e);
 if(e<1.){
  float u=X/W;float ph=u*(9.+sd*.4)+.10*sin(p.y*.0043+u*7.+sd+t*.7*(1.-k)+k*4.)+.05*sin(p.y*.011+u*19.);
  float f=6.28318*ph;float hgt=.5+.5*sin(f)+.22*sin(f*2.+1.3*sd+u*5.);float nx=cos(f)+.44*cos(f*2.+1.3*sd+u*5.);
  float lit=clamp(.5-.42*nx*sd,0.,1.);
  vec3 v=mix(vec3(.050,.000,.010),vec3(.40,.024,.066),pow(clamp(hgt*.55+lit*.45,0.,1.),1.45));
  v+=vec3(.50,.17,.16)*pow(clamp(lit*hgt,0.,1.),4.)*.55;
  v*=.93+.10*h1(floor(p*vec2(1.6,.35)));
  float sp=exp(-dot(q,q)/420000.)*(1.-k)*ss(0.,.5,t);v*=.42+.95*sp+.75*k*ss(1.35,0.,yy);
  v*=.45+.55*ss(0.,16.,-e);col=mix(col,v,ss(1.,-1.,e));
 }
 col+=vec3(1.,.72,.42)*exp(-abs(q.x)/90.)*exp(-pow((t-.95)/.32,2.))*.28;
 col*=1.-.30*ss(500.,1150.,length(q));col*=ss(0.,.35,t);
 col+=(h1(p+fract(t)*91.)-.5)/160.;gl_FragColor=vec4(col,1.);}`;
const PV = `attribute vec4 a;attribute float s;varying vec2 v;void main(){v=vec2(a.z,a.w);gl_Position=vec4(a.x/960.-1.,1.-a.y/540.,0.,1.);gl_PointSize=s*2.;}`;
const PF = `precision mediump float;varying vec2 v;void main(){float r=length(gl_PointCoord-.5)*2.;float a=v.y>.5?smoothstep(1.,.72,r)*.8:exp(-r*r*5.)*smoothstep(1.,.8,r);vec3 c=mix(vec3(1.,.62,.24),vec3(1.,.93,.72),v.y>.5?.1:exp(-r*r*9.));gl_FragColor=vec4(c*a*v.x,1.);}`;
const prog = (g, a, b) => { const p = g.createProgram(); for (const [k, s] of [[g.VERTEX_SHADER, a], [g.FRAGMENT_SHADER, b]]) { const h = g.createShader(k); g.shaderSource(h, s); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(h)); g.attachShader(p, h); } g.linkProgram(p); return p; };
const img = (u) => new Promise((ok, ko) => { const i = new Image(); i.onload = () => ok(i); i.onerror = ko; i.src = u; });
let S = 7; const R = () => { S = (S * 1664525 + 1013904223) >>> 0; return S / 4294967296; };
// particules : poussière d'or, bokeh, étincelles le long de l'écriture, éclat final
const sx = (u) => 960 + (u - 650) * 1.45, sy = (u) => 540 + (u - 424) * 1.45, L = [];
for (let i = 0; i < 90; i++) L.push({ k: 0, x: R() * 1920, y: R() * 1200, v: 8 + R() * 22, a: R() * 6.28, s: 2 + R() * 5, o: .25 + R() * .55 });
for (let i = 0; i < 16; i++) { const g = R() < .5; L.push({ k: 1, x: g ? 200 + R() * 300 : 1420 + R() * 300, y: R() * 1100, v: 5 + R() * 9, a: R() * 6.28, s: 16 + R() * 34, o: .05 + R() * .10 }); }
const jet = (x, y, t, n, f) => { for (let i = 0; i < n; i++) { const a = R() * 6.28, v = f * (.2 + R()); L.push({ k: 2, x, y, t: t + R() * .05, vx: Math.cos(a) * v, vy: Math.sin(a) * v - f * .3, d: .5 + R() * 1.1, s: 3 + R() * 7, o: .6 + R() * .6 }); } };
for (let i = 0; i <= 46; i++) { const u = i / 46; jet(sx(170 + 890 * u), sy(250 + 130 * R()), 1.8 + 1.15 * u, 5, 120); }
for (let i = 0; i <= 18; i++) { const u = i / 18; jet(sx(590 - 400 * u), sy(405 + 60 * u * u), 2.65 + .42 * u, 5, 110); }
for (let i = 0; i <= 46; i++) { const u = i / 46; jet(sx(250 + 830 * u), sy(450 + 140 * R()), 3.1 + 1.15 * u, 5, 120); }
for (let i = 0; i <= 14; i++) { const u = i / 14; jet(sx(1112), sy(295 + 295 * u), 4.38 + .55 * u, 4, 90); }
for (let i = 0; i < 420; i++) { const a = R() * 6.28, v = 260 + R() * 900; L.push({ k: 2, x: 960 + Math.cos(a) * 420 * R(), y: 540 + Math.sin(a) * 180 * R(), t: 5, vx: Math.cos(a) * v, vy: Math.sin(a) * v * .62 - 60, d: 1 + R() * 2.2, s: 3 + R() * 9, o: .5 + R() * .8 }); }
export async function creer(cv) {
  const g = cv.getContext("webgl", { preserveDrawingBuffer: true, antialias: false, alpha: false }); const P = prog(g, VS, FS), Q = prog(g, PV, PF);
  const ims = await Promise.all(["titre", "rayons", "temps"].map((n) => img(`assets/${n}.png`)));
  ims.forEach((im, i) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, im); for (const k of [g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T]) g.texParameteri(g.TEXTURE_2D, k, g.CLAMP_TO_EDGE); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR); });
  const qb = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, qb); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); const pb = g.createBuffer();
  return (t) => {
    g.viewport(0, 0, cv.width, cv.height); g.disable(g.BLEND); g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, qb); let l = g.getAttribLocation(P, "a"); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 2, g.FLOAT, false, 0, 0);
    g.uniform1f(g.getUniformLocation(P, "t"), t); ["sT", "sR", "sM"].forEach((n, i) => g.uniform1i(g.getUniformLocation(P, n), i)); g.drawArrays(g.TRIANGLES, 0, 3);
    const D = []; const am = Math.min(1, Math.max(0, (t - 1.6) / 1.6));
    for (const e of L) {
      if (e.k < 2) { const y = ((e.y - e.v * t) % 1200 + 1200) % 1200 - 60; D.push(e.x + Math.sin(t * .5 + e.a) * 18, y, e.o * am * (e.k ? 1 : .55 + .45 * Math.sin(t * 2.3 + e.a * 3)), e.k, e.s); }
      else { const q = t - e.t; if (q <= 0 || q > e.d) continue; const f = (1 - Math.exp(-2.6 * q)) / 2.6; D.push(e.x + e.vx * f, e.y + e.vy * f + 70 * q * q, e.o * (1 - q / e.d) ** 1.5, 0, e.s); }
    }
    g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE); g.useProgram(Q); g.bindBuffer(g.ARRAY_BUFFER, pb); g.bufferData(g.ARRAY_BUFFER, new Float32Array(D), g.DYNAMIC_DRAW);
    l = g.getAttribLocation(Q, "a"); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 4, g.FLOAT, false, 20, 0); const m = g.getAttribLocation(Q, "s"); g.enableVertexAttribArray(m); g.vertexAttribPointer(m, 1, g.FLOAT, false, 20, 16);
    g.drawArrays(g.POINTS, 0, D.length / 5); g.disableVertexAttribArray(m); g.finish();
  };
}
