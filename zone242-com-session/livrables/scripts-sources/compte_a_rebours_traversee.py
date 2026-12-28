# Affiches « compte à rebours » Nuit de la Traversée (4:5). Usage : python compte_a_rebours_traversee.py <sortie> <3,2,1,0> (0 = « C'est ce soir »)
import sys, math, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; A = HERE / "carrousel_traversee_assets"; U = A.as_uri()
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
MONT = HERE.parents[2] / "zone242-motion-3d/assets/fonts"
VIB = A / "great-vibes-latin-400-normal.woff2"
face = "".join(f"@font-face{{font-family:Co;font-weight:{w};font-style:{s};src:url('{U}/cormorant-garamond-latin-{w}-{s}.woff2')}}" for w in (500, 600, 700) for s in ("normal", "italic"))
face += "".join(f"@font-face{{font-family:Mo;font-weight:{w};src:url('{MONT.as_uri()}/montserrat-latin-{w}-normal.woff2')}}" for w in (500, 600, 700, 800))
face += f"@font-face{{font-family:GV;src:url('{VIB.as_uri()}')}}"
CX, CY, R = 560, 612, 229
ticks = "".join(f'<line x1="0" y1="{-R+(14 if i%5 else 11)}" x2="0" y2="{-R+(23 if i%5 else 34)}" stroke="{"#c9973f" if i%5 else "#ffe09a"}" stroke-width="{1.6 if i%5 else 5}" transform="rotate({i*6})"/>' for i in range(60))
cal = '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#8a1f2b" stroke-width="1.7"><rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10H21M8 2.5V7M16 2.5V7"/></svg>'
pin = '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#8a1f2b" stroke-width="1.7"><path d="M12 22S5 15 5 9.5a7 7 0 0 1 14 0C19 15 12 22 12 22Z"/><circle cx="12" cy="9.5" r="2.6"/></svg>'
def cadran(n):
    if n == 0:
        return f"""<div class="a" style="left:{CX-R}px;top:{CY-142}px;width:{2*R}px;text-align:center;font-weight:700;font-size:42px;letter-spacing:.16em;text-indent:.16em;color:#fff3dc">C’EST</div>
<div class="a g" style="left:{CX-R}px;top:{CY-132}px;width:{2*R}px;text-align:center;font-family:GV;font-size:190px;line-height:1.3;white-space:nowrap;filter:drop-shadow(0 0 14px #ffc65a88)">ce soir</div>
<div class="a g" style="left:{CX-R}px;top:{CY+88}px;width:{2*R}px;text-align:center;font-weight:800;font-size:58px;line-height:1.1;filter:drop-shadow(0 0 10px #ffc65a66)">21H30</div>"""
    return f"""<div class="a g" style="left:{CX-R}px;top:{CY-160}px;width:{2*R}px;text-align:center;font-weight:800;font-size:184px;line-height:1;letter-spacing:-.03em;filter:drop-shadow(0 0 16px #ffc65a88)">{n:02d}</div>
<div class="a" style="left:{CX-R}px;top:{CY+26}px;width:{2*R}px;text-align:center;font-weight:700;font-size:26px;letter-spacing:.07em;color:#fff3dc">{"JOUR" if n==1 else "JOURS"} AVANT LA</div>
<div class="a g" style="left:{CX-R}px;top:{CY+50}px;width:{2*R}px;text-align:center;font-family:GV;font-size:92px;line-height:1.25;filter:drop-shadow(0 0 10px #ffc65a66)">Traversée</div>"""
def page(n):
    return f"""<meta charset=utf-8><style>{face}*{{box-sizing:border-box;margin:0}}.a{{position:absolute}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Mo;background:radial-gradient(circle at {CX}px {CY}px,#8a2231 0,#5b111d 330px,#360912 640px,#22050b 1000px)}}
.g{{background:linear-gradient(180deg,#fff0bd,#f0bf58 48%,#c98d2d 60%,#ffe29a);-webkit-background-clip:text;color:transparent}}
</style>
{"".join(f'<div class="a" style="left:{CX-r}px;top:{CY-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;border:{w}px solid #f3c66a;opacity:{o};filter:blur({b}px)"></div>' for r,w,o,b in ((420,10,.30,9),(424,2,.55,0),(560,14,.18,12),(566,1.5,.35,0),(720,12,.12,12)))}
<img class="a" src="{U}/bras_montre.png" style="left:0;top:0;width:1080px;filter:drop-shadow(0 26px 34px #0009)">
<div class="a" style="inset:0;background:radial-gradient(circle at {CX}px {CY}px,#0000 300px,#22050b55 720px,#22050bb0 1000px)"></div>
<div class="a" style="inset:0;transform:scale(.88);transform-origin:{CX}px {CY}px">
<div class="a" style="left:{CX-R}px;top:{CY-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;background:radial-gradient(circle at 50% 42%,#6d1624,#3a0911 62%,#1d0408);box-shadow:inset 0 10px 26px #000c,inset 0 0 0 2px #0008">
 <svg class="a" style="left:0;top:0" width="{2*R}" height="{2*R}" viewBox="{-R} {-R} {2*R} {2*R}">{ticks}</svg></div>
{cadran(n)}
<div class="a" style="left:{CX-R}px;top:{CY-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;background:linear-gradient(128deg,#fff3 0,#ffffff12 24%,#fff0 40%)"></div>
</div>
<img class="a" src="{U}/logo.png" style="left:64px;top:60px;height:150px">
<div class="a" style="left:0;right:0;bottom:0;height:330px;background:linear-gradient(#0000,#22050be0 60%)"></div>
<div class="a" style="left:44px;top:1092px;width:992px;height:168px;border-radius:26px;background:linear-gradient(180deg,#fbf1e6,#f0e2d5);box-shadow:0 20px 44px #0009,0 0 0 2px #d9ab4e;display:flex;align-items:center;color:#3a0d15">
 <div style="width:318px;display:flex;gap:16px;align-items:center;padding-left:28px">{cal}<div style="font-weight:800;font-size:27px;line-height:1.24"><span style="color:#8a1f2b">JEUDI 31</span><br>DÉCEMBRE<br>2026</div></div>
 <div style="width:326px;text-align:center;border:solid #d9ab4e;border-width:0 1.5px"><div style="font-family:Co;font-style:italic;font-weight:700;font-size:35px;line-height:1">Nuit de la Traversée</div><div style="display:inline-block;margin-top:14px;background:#5b111d;color:#ffe6ae;border-radius:40px;padding:12px 24px;font-weight:800;font-size:25px;white-space:nowrap">21H30 · À L’AUBE</div></div>
 <div style="flex:1;display:flex;gap:14px;align-items:center;padding-left:24px">{pin}<div style="font-weight:600;font-size:23px;line-height:1.32"><b style="font-weight:800;font-size:27px;color:#8a1f2b">ZONE 242</b><br>Sikècodji,<br>rue de Golf.FM</div></div></div>
<div class="a" style="left:0;width:1080px;top:1286px;text-align:center;color:#f0e2d5;font-weight:600;font-size:24px">contact.zone242@gmail.com &nbsp;|&nbsp; 0141627777</div>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for n in map(int, sys.argv[2].split(",")):
        t = HERE / "_rebours.html"; t.write_text(page(n)); pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / (f"Compte_a_rebours_Traversee_J-{n}_2160x2700.png" if n else "Compte_a_rebours_Traversee_Jour_J_2160x2700.png"))); t.unlink()
    b.close()
