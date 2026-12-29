# Sépare personnages et décors (réseau isnet) : m_*.png = masque, f_*.png = décor reconstitué derrière. Usage : python tools/detourer.py <isnet.onnx>
import sys, pathlib, numpy as np, cv2, onnxruntime as ort
R = pathlib.Path(__file__).resolve().parents[1]/"refs"; s = ort.InferenceSession(sys.argv[1], providers=["CPUExecutionProvider"])
for n in ("p_nathan_lit", "p_maya_appel", "p_nathan_debout", "p_priere", "p_foule_dos", "p_amis_proche", "p_amis_dos"):
    im = cv2.imread(str(R/f"{n}.png")); h, w = im.shape[:2]; x = cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32)/255-.5
    m = s.run(None, {s.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]; m = cv2.resize((m-m.min())/(m.max()-m.min()), (w, h), interpolation=cv2.INTER_CUBIC); m = np.clip((m-.12)/.76, 0, 1); cv2.imwrite(str(R/f"m_{n}.png"), (m*255).astype(np.uint8))
    if n not in ("p_foule_dos", "p_amis_dos"):
        t = cv2.resize(im, (w//4, h//4), interpolation=cv2.INTER_AREA); k = (cv2.dilate(cv2.resize(m, (w//4, h//4)), np.ones((9, 9))) > .03).astype(np.uint8)*255; f = cv2.inpaint(t, k, 5, cv2.INPAINT_TELEA); f = cv2.resize(cv2.GaussianBlur(f, (0, 0), 6), (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
        a = cv2.GaussianBlur(cv2.dilate((m > .03).astype(np.float32), np.ones((25, 25))), (0, 0), 6)[..., None]; cv2.imwrite(str(R/f"f_{n}.png"), (im*(1-a)+f*a).clip(0, 255).astype(np.uint8))
    print(n)
