// Nuit de la Traversée, version épurée. Tout est fonction du temps : aucune horloge, aucun hasard non fixé.
(() => {
  // V : début de chaque morceau de phrase (s), relevé sur la voix par tools/caler.py
  const V = /*V*/{"a":[0.35,1.3],"b":[2.0,2.6],"c":[4.9,2.1],"d":[7.3,1.9],"e":[9.5,1.4],"e2":[11.0,2.4],"f":[13.7,2.2],"f2":[16.0,0.9],"g":[17.3,3.4],"h":[21.1,1.7],"h2":[22.8,2.0],"h3":[24.8,1.0],"i":[26.2,1.9],"i2":[28.2,1.4],"j":[29.9,1.5],"j2":[31.6,1.4],"j3":[33.2,0.9],"D":36}/*V*/;
  const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)], D = V.D;
  const tl = gsap.timeline({ paused: true }), flou = (n) => `blur(${n}px)`;
  const F = (e, a, b, t) => tl.fromTo(e, a, { ...b, immediateRender: true }, t);
  const debut = (k) => V[k][0], fin = (k) => V[k][0] + V[k][1];
  // plans visibles seulement pendant leur fenêtre
  const P = [["#s1", 0, debut("b") + .1], ["#s2", debut("b") - .25, debut("c") + .1], ["#s3", debut("c") - .22, debut("e") + .05], ["#s5", debut("e") - .25, debut("f") + .05], ["#s6", debut("f") - .2, debut("g") + .05], ["#s7", debut("g") - .25, debut("h") + .05], ["#s8", debut("h") - .25, debut("i") + .05], ["#s9", debut("i") - .2, debut("j") + .02], ["#s10", debut("j") - .16, D + 1]];
  // mots d'un morceau de phrase, répartis selon leur longueur
  const cale = (sel, k, o = {}) => { const e = $$(sel).flatMap((x) => [...x.querySelectorAll("span")]), l = e.map((x) => x.textContent.trim().length + 1.5), s = l.reduce((a, b) => a + b, 0); let c = 0; e.forEach((x, i) => { const t = debut(k) + V[k][1] * c / s - .05; c += l[i]; F(x, { opacity: 0, filter: flou(16) }, { opacity: 1, filter: flou(0), duration: .26, ease: "power2.out" }, t); F(x, { x: o.x ?? 60, scale: o.s ?? 1.18 }, { x: 0, scale: 1, duration: .5, ease: "expo.out" }, t); }); };
  const part = (e, t, v, d = .3) => tl.to(e, { ...v, opacity: 0, filter: flou(22), duration: d, ease: "power3.in" }, t - d);
  const arrive = (e, t, v, d = .55) => F(e, { ...v, opacity: 0, filter: flou(22) }, { x: 0, y: 0, scale: 1, opacity: 1, filter: flou(0), duration: d, ease: "expo.out" }, t);

  // ambiance
  F("#halo", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: 1.1, ease: "power2.out" }, .2); tl.to("#halo", { x: 90, y: 120, duration: D / 2, ease: "sine.inOut", yoyo: true, repeat: 1 }, 1.4);
  F("#arc1", { attr: { cx: -420 } }, { attr: { cx: 170 }, duration: 1.6, ease: "expo.out" }, .3); F("#arc2", { attr: { cx: 1560 } }, { attr: { cx: 960 }, duration: 1.6, ease: "expo.out" }, .3); tl.to("#arcs", { rotation: 40, svgOrigin: "540 960", duration: D, ease: "none" }, 0);

  // 1
  F("#t1", { scale: 3.4, opacity: 0, filter: flou(26) }, { scale: 1, opacity: 1, filter: flou(0), duration: .6, ease: "expo.out" }, .05); cale("#t1b", "a", { x: 0, s: 1.3 }); part("#s1", debut("b") - .02, { scale: .5 }, .28);

  // 2 : les aiguilles courent, minuit tombe sur « 2027 »
  const b0 = debut("b"), minuit = fin("b") - .28;
  F("#s2 .m", { scale: 2.6, opacity: 0, filter: flou(20) }, { scale: 1, opacity: 1, filter: flou(0), duration: .8, ease: "expo.out" }, b0 - .22);
  F("#montre", { rotation: -10 }, { rotation: 0, duration: minuit - b0 + .2, ease: "power1.out" }, b0 - .2); tl.to("#montre", { scale: 1.05, duration: .08, yoyo: true, repeat: 1 }, minuit);
  F("#ag1", { rotation: -30, svgOrigin: "602 586" }, { rotation: 0, duration: minuit - b0 + .1, ease: "power2.in" }, b0 - .1);
  const n = 14; F("#ag2", { rotation: -6 * n - 24, svgOrigin: "602 586" }, { rotation: 0, duration: minuit - b0 + .2, ease: `steps(${n})` }, b0 - .2);
  { const d = V.b[1]; [["#t2 span:nth-child(1)", 0], ["#t2 span:nth-child(2)", .15], ["#t2b span:nth-child(1)", .32], ["#t2b span:nth-child(2)", .38], ["#t2b span:nth-child(3)", .56]].forEach(([e, f]) => { F(e, { opacity: 0, y: 50, filter: flou(14) }, { opacity: 1, y: 0, filter: flou(0), duration: .4, ease: "power3.out" }, b0 + d * f); }); F("#d27 img", { opacity: 0, y: 130, rotation: 14, scale: .6 }, { opacity: 1, y: 0, rotation: 0, scale: 1, duration: .5, stagger: .07, ease: "back.out(1.7)" }, b0 + d * .62); }
  tl.to("#s2 .m", { y: 1500, filter: flou(20), duration: .34, ease: "power3.in" }, debut("c") - .26);

  // 3 : on longe le groupe de l'affiche, puis on s'arrête sur elle
  const c0 = debut("c"), d0 = debut("d"), k = .86;
  F("#gens", { x: -40, y: -1500, scale: k }, { y: 0, duration: .55, ease: "expo.out" }, c0 - .2); tl.to("#gens", { x: -900, duration: d0 - c0 - .1, ease: "sine.inOut" }, c0 - .1);
  arrive("#viseur", c0 - .1, { scale: 1.25, y: -300 }); cale("#t3", "c1"); cale("#t3b", "c2");
  part("#t3", d0 + .05, { y: -120 }); part("#t3b", d0 + .05, { y: -120 }); tl.to("#autres", { opacity: 0, filter: flou(26), duration: .4, ease: "power2.inOut" }, d0 - .06); tl.to("#viseur", { opacity: 0, scale: 1.3, transformOrigin: "50% 50%", duration: .4, ease: "power2.in" }, d0 - .15);
  F("#elle", { opacity: 0 }, { opacity: 1, duration: .2, ease: "none" }, d0 - .12);
  tl.to("#gens", { x: 540 - 1682 * 1.2, y: -30, scale: 1.2, duration: .8, ease: "expo.inOut" }, d0 - .3); tl.to("#gens", { x: 540 - 1682 * 1.27, y: -62, scale: 1.27, duration: debut("e") - d0 - .5, ease: "none" }, d0 + .5);
  cale("#t4", "d1"); cale("#t4b", "d2"); F("#qm", { opacity: 0, y: 160 }, { opacity: .6, y: 0, duration: .9, ease: "power3.out" }, d0 + .3); part("#s3", debut("e") - .02, { x: -900 }, .3);

  // 5 : 2026 se referme, la valise porte ce qu'on laisse
  const e0 = debut("e"), z = debut("e2");
  F("#d26 img", { opacity: 0, y: -160, scale: .7 }, { opacity: 1, y: 0, scale: 1, duration: .55, stagger: .06, ease: "back.out(1.5)" }, e0 - .15); cale("#t5", "e");
  F("#valise", { y: 1300, rotation: -14 }, { y: 0, rotation: 0, duration: .8, ease: "back.out(1.15)" }, e0 + .35);
  const w = V.e2[1]; [.12, .42, .68].forEach((f, i) => { const t = z + w * f; F(`#fils path:nth-child(${i + 1})`, { strokeDasharray: 1, strokeDashoffset: 1.02 }, { strokeDashoffset: 0, duration: .3, ease: "power2.out" }, t - .12); const p = $$("#s5 .k")[i]; F(p, { opacity: 0, scale: .4, filter: flou(12) }, { opacity: 1, scale: 1, filter: flou(0), duration: .42, ease: "back.out(1.8)" }, t); tl.to("#valise", { y: 10, duration: .07, yoyo: true, repeat: 1 }, t + .02); });
  part("#s5 .m", debut("f") - .02, { y: 500, scale: .4, rotation: -6 }, .36);

  // 6
  const f0 = debut("f"), fd = V.f[1], un = (e, t, u, dernier) => { F(e, { opacity: 0, scale: 1.7, filter: flou(20) }, { opacity: 1, scale: 1, filter: flou(0), duration: .34, ease: "expo.out" }, t); tl.to(e, { opacity: 0, scale: .72, filter: flou(16), duration: .16, ease: "power2.in" }, u - .12); };
  un(".m1", f0, f0 + fd * .38); un(".m2", f0 + fd * .40, f0 + fd * .72); un(".m3", f0 + fd * .72, debut("f2") - .02); cale("#t6", "f2", { x: 0, s: 1.6 });
  const r0 = debut("f2") - .05, rd = debut("g") - .4 - r0; F("#rive path", { strokeDasharray: 1, strokeDashoffset: 1.02 }, { strokeDashoffset: 0, duration: rd, ease: "power2.inOut" }, r0); F("#r26", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3 }, r0); F("#r27", { opacity: 0, y: 30, scale: .8 }, { opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(2)" }, r0 + rd * .8);
  part("#s6 .m", debut("g") - .02, { scale: 3.2 }, .3);

  // 7
  const g0 = debut("g"), G = V.gw ?? [.14, .36, .58, .78].map((f) => V.g[0] + V.g[1] * f);
  F("#t7 span", { opacity: 0, y: 60, filter: flou(14) }, { opacity: 1, y: 0, filter: flou(0), duration: .4, stagger: .08, ease: "power3.out" }, g0 - .1);
  $$("#s7 .ph").forEach((e, i) => { const s = i % 2 ? 1 : -1; F(e, { x: s * 900, rotation: s * 16, filter: flou(16) }, { x: 0, rotation: s * 1.6, filter: flou(0), duration: .6, ease: "expo.out" }, G[i] - .16); F(e.firstChild, { scale: 1.3 }, { scale: 1.04, duration: debut("h") - G[i], ease: "power1.out" }, G[i] - .16); F($$("#s7 .k")[i], { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .4, ease: "back.out(2)" }, G[i] + .04); });
  part("#s7 .m", debut("h") - .02, { y: -900 }, .3);

  // 8
  const H = [debut("h"), debut("h2"), debut("h3")];
  $$("#s8 .f").forEach((e, i) => { F(e, { y: 900, opacity: 0, scale: .86, filter: flou(14) }, { y: 0, opacity: 1, scale: 1, filter: flou(0), duration: .7, ease: "expo.out" }, H[i] - .2); F([...e.children].slice(1), { opacity: 0, x: 90, filter: flou(12) }, { opacity: 1, x: 0, filter: flou(0), duration: .45, stagger: .1, ease: "power3.out" }, H[i]); });
  const [p30, p29] = $$("#cal .p"); [p29, p30].forEach((e, i) => { gsap.set(e, { transformOrigin: "50% 0%", transformPerspective: 900 }); tl.to(e, { rotationX: -100, duration: .3, ease: "power2.in" }, H[0] + .25 + i * .34); tl.set(e, { opacity: 0 }, H[0] + .55 + i * .34); });
  F("#poignet", { scale: 1.35 }, { scale: 1.05, duration: 2.4, ease: "power2.out" }, H[1] - .2); part("#s8 .m", debut("i") - .02, { scale: .6 }, .3);

  // 9
  cale("#t9", "i"); part("#t9", debut("i2") + .02, { x: -900 }, .24); cale("#t9b", "i2a"); cale("#t9c", "i2b", { s: 1.3 });
  F("#cercle path", { strokeDasharray: 1, strokeDashoffset: 1.02 }, { strokeDashoffset: 0, duration: .62, ease: "power2.inOut" }, fin("i2") - .62); tl.to("#s9 .m", { scale: 1.05, duration: 1.4, ease: "none" }, debut("i2"));

  // 10 : le rideau se ferme, puis s'ouvre
  const j0 = debut("j"), ferme = j0 - .55, ouvre = j0 - .02;
  F("#rg", { x: -720 }, { x: 0, duration: .46, ease: "power3.in" }, ferme); F("#rd", { x: 720 }, { x: 0, duration: .46, ease: "power3.in" }, ferme); tl.to("#rg", { x: -578, scaleX: .92, duration: 1.15, ease: "power3.inOut" }, ouvre - .06); tl.to("#rd", { x: 578, scaleX: .92, duration: 1.15, ease: "power3.inOut" }, ouvre - .06);
  F("#tit", { scale: 1.9, opacity: 0, filter: flou(22) }, { scale: 1, opacity: 1, filter: flou(0), duration: .9, ease: "expo.out" }, ouvre + .16); F("#lum", { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: 1.1, ease: "power2.out" }, ouvre + .1); F("#lg", { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: .6, ease: "power3.out" }, ouvre + .6);
  F("#grp", { opacity: 0, y: 260 }, { opacity: 1, y: 0, duration: .9, ease: "expo.out" }, debut("j2") - .15); F("#inf > div", { opacity: 0, y: 50, filter: flou(10) }, { opacity: 1, y: 0, filter: flou(0), duration: .5, stagger: .12, ease: "power3.out" }, debut("j2") + .3); F("#att", { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: .55, ease: "back.out(1.9)" }, debut("j3") - .05); tl.to("#s10 .m", { scale: 1.02, duration: D - debut("j3"), ease: "none" }, debut("j3"));
  for (const [t, a] of [[minuit, .7], [ouvre + .3, .55]]) { tl.to("#eclat", { opacity: a, duration: .06, ease: "none" }, t - .06); tl.to("#eclat", { opacity: 0, duration: .5, ease: "power2.out" }, t); }

  // poussière d'or, dessinée à chaque image
  const h = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }, g1 = $("#poudre").getContext("2d"), g2 = $("#or").getContext("2d"), pt = $("#pt"), chemin = $("#rive path");
  const grains = (g, t, nb, a, v) => { g.clearRect(0, 0, 1080, 1920); for (let i = 0; i < nb; i++) { const p = h(i + 5), y = 1980 - ((h(i) * 2000 + t * v * (30 + 70 * p)) % 2060), x = h(i + 900) * 1080 + Math.sin(t * (.4 + p) + i) * 34, r = 1.4 + 5 * p * p, s = .5 + .5 * Math.sin(t * (2 + 3 * p) + i * 2.1); g.globalAlpha = a * (.25 + .75 * s); const q = g.createRadialGradient(x, y, 0, x, y, r * 2.4); q.addColorStop(0, "#ffeab0"); q.addColorStop(.35, "#d9a03c"); q.addColorStop(1, "rgba(200,140,40,0)"); g.fillStyle = q; g.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); } };
  function dessine() {
    const t = tl.time(); P.forEach(([s, a, b]) => { $(s).style.visibility = t >= a && t < b ? "visible" : "hidden"; });
    grains(g1, t, 46, .8, 1); if (t >= ouvre - .2) grains(g2, t, 120, .95, 2.2);
    const u = Math.max(0, Math.min(1, (t - r0) / rd)), o = u < .5 ? 2 * u * u : 1 - 2 * (1 - u) * (1 - u), m = 1 - o; pt.style.transform = `translate(${(m * m * m * 150 + 3 * m * m * o * 380 + 3 * m * o * o * 700 + o * o * o * 930 - 150).toFixed(2)}px,${(m * m * m * 1180 + 3 * m * m * o * 1100 + 3 * m * o * o * 1260 + o * o * o * 1180 - 1180).toFixed(2)}px)`; pt.style.opacity = t >= r0 ? 1 : 0;
  }
  tl.eventCallback("onUpdate", dessine); tl.set({}, {}, D); window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; dessine();
})();
