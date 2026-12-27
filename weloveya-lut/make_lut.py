"""LUT 33 points pour photos de nuit developpees (entree et sortie sRGB)."""
import numpy as np

N = 33
LUMA = np.array([0.2126, 0.7152, 0.0722])

def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def hue_of(c):
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    return np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)) % 360

def band(h, center, width):
    d = np.abs((h - center + 180) % 360 - 180)
    return 1 - smooth(0, width, d)

def grade(rgb, k=1.0):
    y = rgb @ LUMA
    # Courbe : noirs a peine releves, ombres ouvertes, hautes lumieres adoucies
    xs = [0, .06, .15, .30, .50, .70, .85, 1.0]
    ys = [.012, .062, .153, .318, .535, .735, .868, .975]
    y2 = np.interp(y, xs, ys)
    c = rgb + (y2 - y)[..., None]
    # Split toning : ombres bleu canard, hautes lumieres chaudes
    sh = smooth(0, .12, y) * (1 - smooth(.15, .50, y))
    hi = smooth(.45, .80, y) * (1 - smooth(.90, 1.0, y))
    c = c + sh[..., None] * np.array([-.016, .004, .022])
    c = c + hi[..., None] * np.array([.020, .006, -.018])
    # Saturation selective
    h = hue_of(rgb)
    y3 = (c @ LUMA)[..., None]
    skin = band(h, 25, 30)
    sat = (1.08
           - .16 * band(h, 240, 50)   # bleus LED
           - .12 * band(h, 310, 50)   # magentas LED
           - .15 * band(h, 115, 55)   # verts parasites
           - .05 * skin)              # peaux : pas d'orange fluo
    c = y3 + (c - y3) * sat[..., None]
    c = np.clip(c, 0, 1)
    return rgb + k * (c - rgb)

def write(name, title, k):
    v = np.linspace(0, 1, N)
    b, g, r = np.meshgrid(v, v, v, indexing="ij")  # rouge varie le plus vite
    out = grade(np.stack([r, g, b], -1), k).reshape(-1, 3)
    with open(name, "w") as f:
        f.write(f'TITLE "{title}"\nLUT_3D_SIZE {N}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        np.savetxt(f, out, fmt="%.6f")

if __name__ == "__main__":
    write("WeLovEya_Night_v1.cube", "WeLovEya Night v1", 1.0)
    write("WeLovEya_Night_v1_doux.cube", "WeLovEya Night v1 doux", 0.6)
    ramp = np.repeat(np.linspace(0, 1, 1024)[:, None], 3, 1)
    print("rampe neutre monotone:", bool((np.diff(grade(ramp) @ LUMA) >= -1e-9).all()))
    for n, p in {"peau tres foncee": (60, 40, 32), "peau foncee": (105, 70, 52),
                 "peau claire": (205, 160, 135), "bleu LED": (30, 50, 240),
                 "magenta LED": (230, 30, 200), "noir": (0, 0, 0), "blanc": (255, 255, 255)}.items():
        print(n, p, "->", tuple(int(x) for x in np.round(grade(np.array(p) / 255) * 255)))
