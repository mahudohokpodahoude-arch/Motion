# Visuel « La palette » (dress code) pour la Nuit de la Traversée 2026-2027, 1080×1350 rendu en 2160×2700.
# Usage : python palette_nuit_traversee.py <sortie.png>
import pathlib, sys, shutil
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.parent.mkdir(parents=True, exist_ok=True)
T = OUT.parent / "_res_palette"; T.mkdir(exist_ok=True)
FD = next(pathlib.Path("/root/.claude/plugins").rglob("wedding-invite/assets/fonts"))
for src, n in [(FD / "CormorantGaramond-600.ttf", "corm.ttf"), (FD / "GreatVibes-400.ttf", "gv.ttf"),
               (R / "teaser-wzw-reels/assets/montserrat-latin-600-normal.woff2", "m6.woff2"), (R / "teaser-wzw-reels/assets/montserrat-latin-800-normal.woff2", "m8.woff2"),
               (R / "presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(src, T / n)
COLORS = [("Bordeaux", "#4A181A"), ("Rose poudré", "#945A50"), ("Taupe", "#634330"), ("Caramel", "#83471F"), ("Champagne", "#BE987D")]
circles = "".join(f'<div class="c"><div class="ring"><div class="dot" style="background:{h}"></div></div><div class="nm">{n}</div><div class="hx">{h}</div></div>' for n, h in COLORS)
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Co;src:url(corm.ttf)}}@font-face{{font-family:Gv;src:url(gv.ttf)}}
@font-face{{font-family:M;font-weight:600;src:url(m6.woff2)}}@font-face{{font-family:M;font-weight:800;src:url(m8.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:M;color:#4A181A;
 background:radial-gradient(ellipse at 50% 36%,#fdf7ec 0%,#f4e6d2 58%,#e7d1b3 100%)}}
.a{{position:absolute}} .gold{{color:#a8742a}}
.frame{{inset:26px;border:1.5px solid rgba(168,116,42,.55)}}
.top{{top:62px;font-weight:600;font-size:19px;letter-spacing:.3em;color:#9a6a22}}
.kick{{left:0;width:1080px;text-align:center;top:196px;font-weight:600;font-size:24px;letter-spacing:.42em;color:#9a6a22}}
.title{{left:0;width:1080px;text-align:center;top:236px;font-family:Co;font-weight:600;font-size:136px;line-height:1.05;color:#4A181A}}
.sub{{left:0;width:1080px;text-align:center;top:410px;font-size:25px;font-weight:600;color:#6b4a3a;letter-spacing:.02em}}
.row{{left:0;width:1080px;top:520px;display:flex;justify-content:center;gap:30px}}
.c{{width:158px;text-align:center}}
.ring{{width:158px;height:158px;border-radius:50%;border:2px solid rgba(168,116,42,.75);padding:9px}}
.dot{{width:100%;height:100%;border-radius:50%;box-shadow:0 8px 18px rgba(74,24,26,.28)}}
.nm{{margin-top:26px;font-family:Gv;font-size:42px;line-height:1;color:#8a5a1a;white-space:nowrap;margin-left:-20px;margin-right:-20px}}
.hx{{margin-top:16px;font-size:18px;letter-spacing:.2em;color:#7a5c48}}
.sep{{left:490px;width:100px;top:905px;height:1.5px;background:rgba(168,116,42,.75)}}
.out{{left:0;width:1080px;text-align:center;top:940px;font-family:Co;font-weight:600;font-size:66px;line-height:1.18;color:#4A181A}}
.out i{{font-family:Gv;font-style:normal;color:#a8742a;font-size:84px;line-height:.9}}
.foot{{bottom:62px;font-weight:600;font-size:19px;letter-spacing:.24em;color:#9a6a22}}
svg{{position:absolute;overflow:visible}}
</style>
<div class="a frame"></div>
<div class="a top" style="left:70px">DRESS CODE</div><div class="a top" style="right:70px">NUIT DE LA TRAVERSÉE</div>
<svg id="fw1" style="left:130px;top:178px"></svg><svg id="fw2" style="left:950px;top:178px"></svg>
<div class="a kick">LE DRESS CODE</div><div class="a title">La palette</div>
<div class="a sub">Cinq couleurs pour une seule nuit de traversée.</div>
<div class="a row">{circles}</div>
<div class="a sep"></div>
<div class="a out">Choisis 1, 2 ou<br>les <i>5 couleurs</i> !</div>
<svg id="fw3" style="left:135px;top:1130px"></svg><svg id="fw4" style="left:945px;top:1130px"></svg>
<div class="a foot" style="left:70px">JEUDI 31 DÉC. · 21H30</div>
<img class="a" src="logos.png" style="left:490px;bottom:48px;width:100px;filter:brightness(0);opacity:.78">
<div class="a foot" style="right:70px">À L'AUBE</div>
<script>
function burst(id, cx, n, r1, r2, col, dotr){{
  const s = document.getElementById(id); let h = '';
  for (let i = 0; i < n; i++){{ const a = i / n * Math.PI * 2, l = r2 - (i % 2 ? 12 : 0);
    const x1 = Math.cos(a) * r1, y1 = Math.sin(a) * r1, x2 = Math.cos(a) * l, y2 = Math.sin(a) * l;
    h += `<line x1="${{x1}}" y1="${{y1}}" x2="${{x2}}" y2="${{y2}}" stroke="${{col}}" stroke-width="1.6" stroke-linecap="round"/><circle cx="${{x2}}" cy="${{y2}}" r="${{dotr}}" fill="${{col}}"/>`; }}
  h += `<circle r="3.5" fill="${{col}}"/>`; s.innerHTML = h; }}
burst('fw1', 0, 36, 14, 62, '#b98531', 2.4); burst('fw2', 0, 32, 14, 58, '#b9695c', 2.4);
burst('fw3', 0, 30, 10, 38, '#b98531', 2); burst('fw4', 0, 28, 10, 36, '#b9695c', 2);
// étoiles discrètes (déterministes)
for (let i = 0; i < 60; i++){{ const d = document.createElement('div'); d.className='a';
  const x = (i * 197 + 53) % 1040 + 20, y = (i * 331 + 91) % 1290 + 20, r = 1 + (i % 3) * .6;
  d.style.cssText = `left:${{x}}px;top:${{y}}px;width:${{r*2}}px;height:${{r*2}}px;border-radius:50%;background:#b98531;opacity:${{.16 + (i % 5) * .05}}`; document.body.appendChild(d); }}
</script>"""
f = T / "p.html"; f.write_text(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=2).new_page()
    pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(700); pg.screenshot(path=str(OUT)); b.close()
shutil.rmtree(T); print("ok", OUT)
