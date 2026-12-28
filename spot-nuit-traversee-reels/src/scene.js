// Scène WebGL déterministe : tout est fonction du temps t (secondes)
const VS = `attribute vec2 a;varying vec2 p;void main(){p=vec2((a.x*.5+.5)*1080.,(.5-a.y*.5)*1920.);gl_Position=vec4(a,0.,1.);}`;
const FS = `precision highp float;varying vec2 p;uniform float t;uniform sampler2D sT,sR,sM;
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float h1(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
float io(float x){x=clamp(x,0.,1.);return x<.5?8.*x*x*x*x:1.-pow(-2.*x+2.,4.)/2.;}
float star(vec2 d,float s){d/=s;float r=length(d);return (exp(-abs(d.x)*9.)*exp(-abs(d.y)*.9)+exp(-abs(d.y)*9.)*exp(-abs(d.x)*.9))*.8+exp(-r*r*3.);}
float tw(float a){float x=(t-a)/.9;return x<0.||x>1.?0.:sin(3.14159*x);}
void main(){
 vec2 c=vec2(540.,960.);vec2 q=p-c;float lum=.55+.45*ss(3.4,5.2,t);float d=length(q*vec2(1.25,.74));
 float s4=ss(13.7,14.2,t);
 vec3 col=mix(vec3(.33,.032,.078),vec3(.045,.003,.012),ss(60.,1050.,d))*lum;
 float an=atan(q.x,q.y+1500.);col+=vec3(.20,.065,.04)*pow(.5+.5*sin(an*30.+t*.35),3.)*ss(900.,-900.,q.y)*(.12+.20*s4);
 // ouverture : un rai de lumière traverse l'écran
 float o1=1.-ss(3.2,3.6,t);float bx=q.x+q.y*.32-mix(-1100.,1000.,(t-.05)/1.5),b2=q.x+q.y*.32-mix(-1100.,1100.,(t-2.55)/.6);
 col+=vec3(1.,.62,.30)*(exp(-pow(bx/170.,2.))*.42+exp(-pow(b2/210.,2.))*.6+.16*exp(-dot(q,q)/330000.))*o1;
 // titre : tau = temps de l'animation d'origine, l'eclat (5 s) tombe sur l'explosion du morceau
 float T0=5.581;float k=t<T0?5.+(t-T0)*2.15:5.+(t-T0);
 float vis=ss(3.55,3.7,t)*(1.-ss(8.22,8.42,t));
 if(vis>0.){
  float sortie=pow(clamp((t-7.85)/.55,0.,1.),3.);
  float z=.90+.10*(1.-pow(1.-clamp((t-3.7)/1.9,0.,1.),3.))+.045*clamp((t-T0)/2.6,0.,1.)+2.6*sortie;
  vec2 w=(p-vec2(540.,800.))/z;vec2 U=vec2(617.,424.)+w/.985;vec2 uv=vec2((U.x-148.)/1004.,(U.y-196.)/456.);
  vec3 M=texture2D(sM,clamp(uv,.002,.998)).rgb;
  float t1=1.75+(U.x-160.)/900.*1.15,t2=3.+(U.x-245.)/840.*1.15+(U.y-440.)/190.*.12,t3=2.6+(600.-U.x)/440.*.45+clamp((U.y-440.)/120.,0.,1.)*.15;
  float tm=mix(mix(t1,t2,M.r),t3,M.b);float fl=k<5.?0.:exp(-(k-5.)*2.3);float base=ss(3.4,5.,k);
  vec2 ru=vec2((U.x-650.)/1496.+.5,(U.y-424.)/912.+.5);vec3 R=texture2D(sR,clamp(ru,.001,.999)).rgb*step(0.,ru.x)*step(ru.x,1.)*step(0.,ru.y)*step(ru.y,1.);
  float pil=1.-ss(1000.,1090.,U.x)*(1.-ss(560.,700.,U.y));
  col+=vis*(vec3(1.,.55,.20)*R.g*pil*ss(0.,.7,k-tm)*(.17+.55*fl)+vec3(1.,.70,.34)*R.r*pil*(base*.16*(1.+.18*sin(t*1.7))+1.05*fl));
  col+=vis*vec3(1.,.62,.30)*exp(-dot(w,w)/300000.)*fl*.5;
  if(uv.x>0.&&U.x<1085.5&&uv.y>0.&&uv.y<1.){
   vec4 X=texture2D(sT,uv);float pl=M.g;float dt=k-tm;float a=X.a*ss(0.,.16,dt)*vis;vec3 g=X.rgb;
   g=mix(g,vec3(1.,.93,.74),ss(-.02,.05,dt)*exp(-max(dt-.05,0.)*4.5)*.85*pl);
   float x=uv.x+(uv.y-.5)*.22;g+=vec3(1.,.90,.66)*exp(-pow((x-mix(-.2,1.25,(t-6.5)/1.0))/.04,2.))*pl*.65+vec3(1.,.8,.5)*fl*pl*.32;
   col=mix(col,g,a);col+=vis*vec3(1.,.62,.22)*exp(-pow((dt-.02)/.10,2.))*(pl*.9+X.a*.25);
  }
 }
 // scene des infos : colonnes de lumiere
 float s5=ss(19.4,19.9,t)*(1.-ss(25.,25.3,t));col+=s5*vec3(.95,.48,.22)*(exp(-pow((q.x-330.-60.*sin(t*.7))/130.,2.))+exp(-pow((q.x+330.+60.*sin(t*.6))/130.,2.)))*.10*ss(960.,-960.,q.y);
 float s6=ss(25.,25.4,t);col+=s6*vec3(1.,.55,.28)*exp(-dot(q*vec2(1.,.72),q*vec2(1.,.72))/330000.)*(.34+.5*exp(-max(t-25.116,0.)*2.5)+.35*exp(-max(t-27.907,0.)*2.5)*step(27.907,t));
 col*=1.-.35*ss(600.,1250.,length(q));col+=(h1(p+fract(t)*91.)-.5)/150.;gl_FragColor=vec4(col,1.);}`;
// avant-plan : rideaux de velours (alpha premultiplie)
const FR = `precision highp float;varying vec2 p;uniform float t;
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float h1(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
float io(float x){x=clamp(x,0.,1.);return x<.5?4.*x*x*x:1.-pow(-2.*x+2.,3.)/2.;}
void main(){vec2 q=p-vec2(540.,960.);float sd=q.x<0.?-1.:1.;float X=540.-abs(q.x);float yy=p.y/1920.;
 float f1=io((t-2.98-.10*yy)/.52),k=io((t-3.62-.22*yy)/1.75);float reste=mix(40.-12.*yy*yy,-90.,ss(7.8,8.3,t));
 float re=ss(13.75,14.6,t)*(1.-ss(24.8,25.2,t))*(40.-10.*yy*yy);
 float W=t<3.6?mix(-60.,548.,f1):mix(548.,reste,k);if(t>8.4)W=mix(-90.,70.,re/40.);
 W+=sin(p.y*.006+t*.9+sd)*6.*step(10.,W)*(1.-ss(400.,540.,W));float e=X-W;
 if(e>60.||W<-50.){gl_FragColor=vec4(0.);return;}
 float om=.60*exp(-max(e,0.)/34.);
 float n=mix(7.,3.2,ss(500.,90.,W));float u=X/max(W,1.);float ph=u*n+.10*sin(p.y*.0034+u*7.+sd+t*.7+k*4.)+.05*sin(p.y*.009+u*19.);
 float f=6.28318*ph;float hgt=.5+.5*sin(f)+.22*sin(f*2.+1.3*sd+u*5.);float nx=cos(f)+.44*cos(f*2.+1.3*sd+u*5.);float lit=clamp(.5-.42*nx*sd,0.,1.);
 vec3 v=mix(vec3(.050,.000,.010),vec3(.42,.026,.070),pow(clamp(hgt*.55+lit*.45,0.,1.),1.45))+vec3(.50,.17,.16)*pow(clamp(lit*hgt,0.,1.),4.)*.6;
 v*=.93+.10*h1(floor(p*vec2(1.6,.35)));v*=.62+.75*exp(-dot(q,q)/520000.)+.25*ss(1.,0.,yy);v*=.45+.55*ss(0.,16.,-e);
 float a=ss(1.,-1.,e);vec3 gl=vec3(1.,.72,.42)*exp(-abs(q.x)/80.)*exp(-pow((t-3.75)/.16,2.))*.5;
 gl_FragColor=vec4(v*a+gl*a,max(a,om));}`;
const PV = `attribute vec4 a;attribute float s;varying vec2 v;void main(){v=vec2(a.z,a.w);gl_Position=vec4(a.x/540.-1.,1.-a.y/960.,0.,1.);gl_PointSize=s;}`;
const PF = `precision mediump float;varying vec2 v;void main(){float r=length(gl_PointCoord-.5)*2.;float a=v.y>.5?smoothstep(1.,.72,r)*.8:exp(-r*r*5.)*smoothstep(1.,.8,r);vec3 c=mix(vec3(1.,.62,.24),vec3(1.,.93,.72),v.y>.5?.1:exp(-r*r*9.));gl_FragColor=vec4(c*a*v.x,0.);}`;
const prog = (g, a, b) => { const p = g.createProgram(); for (const [k, s] of [[g.VERTEX_SHADER, a], [g.FRAGMENT_SHADER, b]]) { const h = g.createShader(k); g.shaderSource(h, s); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(h)); g.attachShader(p, h); } g.linkProgram(p); return p; };
const img = (u) => new Promise((ok, ko) => { const i = new Image(); i.onload = () => ok(i); i.onerror = ko; i.src = u; });
let S = 7; const R = () => { S = (S * 1664525 + 1013904223) >>> 0; return S / 4294967296; };
// particules : poussière d'or, bokeh, étincelles de l'écriture, éclats sur les temps forts
const T0 = 5.581, sx = (u) => 540 + (u - 617) * .985, sy = (u) => 800 + (u - 424) * .985, tt = (k) => T0 + (k - 5) / 2.15, L = [];
for (let i = 0; i < 110; i++) L.push({ k: 0, x: R() * 1080, y: R() * 2040, v: 14 + R() * 40, a: R() * 6.28, s: 5 + R() * 11, o: .25 + R() * .55 });
for (let i = 0; i < 20; i++) L.push({ k: 1, x: R() * 1080, y: R() * 2040, v: 10 + R() * 26, a: R() * 6.28, s: 40 + R() * 90, o: .04 + R() * .09 });
const jet = (x, y, t, n, f) => { for (let i = 0; i < n; i++) { const a = R() * 6.28, v = f * (.2 + R()); L.push({ k: 2, x, y, t: t + R() * .05, vx: Math.cos(a) * v, vy: Math.sin(a) * v - f * .3, d: .5 + R() * .9, s: 6 + R() * 13, o: .6 + R() * .6 }); } };
for (let i = 0; i <= 40; i++) { const u = i / 40; jet(sx(170 + 890 * u), sy(250 + 130 * R()), tt(1.8 + 1.15 * u), 5, 150); jet(sx(250 + 830 * u), sy(450 + 140 * R()), tt(3.1 + 1.15 * u), 5, 150); }
for (let i = 0; i <= 16; i++) { const u = i / 16; jet(sx(590 - 400 * u), sy(405 + 60 * u * u), tt(2.65 + .42 * u), 5, 130); }
const eclat = (t, y, n, f, rx, ry) => { for (let i = 0; i < n; i++) { const a = R() * 6.28, v = f * (.25 + R()), r = Math.sqrt(R()); L.push({ k: 2, x: 540 + Math.cos(a) * rx * r, y: y + Math.sin(a) * ry * r, t, vx: Math.cos(a) * v, vy: Math.sin(a) * v * 1.2 - 60, d: .9 + R() * 1.9, s: 6 + R() * 17, o: .5 + R() * .8 }); } };
eclat(2.7907, 860, 150, 620, 260, 260); eclat(T0, 800, 420, 900, 420, 200); eclat(8.372, 900, 90, 700, 400, 200); eclat(12.558, 1300, 90, 600, 420, 120); eclat(19.535, 620, 130, 620, 260, 160); eclat(25.116, 860, 260, 900, 460, 560); eclat(27.907, 860, 260, 900, 460, 560);
const cadre = (g) => { const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); return b; };
const plein = (g, P, b, cv, t) => { g.viewport(0, 0, cv.width, cv.height); g.disable(g.BLEND); g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, b); const l = g.getAttribLocation(P, "a"); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 2, g.FLOAT, false, 0, 0); g.uniform1f(g.getUniformLocation(P, "t"), t); };
export async function creer(fond, avant) {
  const g = fond.getContext("webgl", { preserveDrawingBuffer: true, antialias: false, alpha: false }), P = prog(g, VS, FS), qb = cadre(g);
  const ims = await Promise.all(["titre", "rayons", "temps"].map((n) => img(`assets/${n}.png`)));
  ims.forEach((im, i) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, im); for (const k of [g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T]) g.texParameteri(g.TEXTURE_2D, k, g.CLAMP_TO_EDGE); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR); });
  const h = avant.getContext("webgl", { preserveDrawingBuffer: true, antialias: false, alpha: true, premultipliedAlpha: true }), PR = prog(h, VS, FR), Q = prog(h, PV, PF), qh = cadre(h), pb = h.createBuffer();
  return (t) => {
    plein(g, P, qb, fond, t); ["sT", "sR", "sM"].forEach((n, i) => g.uniform1i(g.getUniformLocation(P, n), i)); g.drawArrays(g.TRIANGLES, 0, 3); g.finish();
    plein(h, PR, qh, avant, t); h.drawArrays(h.TRIANGLES, 0, 3);
    const D = [], am = Math.min(1, .35 + t / 1.2);
    for (const e of L) {
      if (e.k < 2) { const y = ((e.y - e.v * t) % 2040 + 2040) % 2040 - 60; D.push(e.x + Math.sin(t * .5 + e.a) * 26, y, e.o * am * (e.k ? 1 : .55 + .45 * Math.sin(t * 2.3 + e.a * 3)), e.k, e.s); }
      else { const q = t - e.t; if (q <= 0 || q > e.d) continue; const f = (1 - Math.exp(-2.6 * q)) / 2.6; D.push(e.x + e.vx * f, e.y + e.vy * f + 90 * q * q, e.o * (1 - q / e.d) ** 1.5, 0, e.s); }
    }
    h.enable(h.BLEND); h.blendFunc(h.ONE, h.ONE); h.useProgram(Q); h.bindBuffer(h.ARRAY_BUFFER, pb); h.bufferData(h.ARRAY_BUFFER, new Float32Array(D), h.DYNAMIC_DRAW);
    const l = h.getAttribLocation(Q, "a"); h.enableVertexAttribArray(l); h.vertexAttribPointer(l, 4, h.FLOAT, false, 20, 0); const m = h.getAttribLocation(Q, "s"); h.enableVertexAttribArray(m); h.vertexAttribPointer(m, 1, h.FLOAT, false, 20, 16);
    h.drawArrays(h.POINTS, 0, D.length / 5); h.disableVertexAttribArray(m); h.finish();
  };
}
