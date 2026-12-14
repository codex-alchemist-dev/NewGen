"""Composite KLayout per-layer masks (real routed layout) into die-shot textures.
Usage: python die_texture.py MASKDIR OUTPREFIX [--px N]
Writes OUTPREFIX_color.png (albedo), OUTPREFIX_film.png (thin-film thickness, 0-255 -> 0-1000 nm, for Cycles'
Principled 'Thin Film Thickness'), OUTPREFIX_metal.png (metal coverage). Colours are art direction in the style of
iridescent die photos; geometry is untouched layout from the masks. Upper metals cover lower layers like a real
die seen from the top, with partial see-through so the transistor rows still read."""
import sys, numpy as np
from PIL import Image, ImageFilter
md, outp = sys.argv[1], sys.argv[2]
px = int(sys.argv[sys.argv.index("--px") + 1]) if "--px" in sys.argv else None
def m(n):
    im = Image.open(f"{md}/{n}.png").convert("L")
    if px: im = im.resize((px, px), Image.BILINEAR)
    return np.asarray(im, np.float32) / 255.0
# bottom -> top: (layer, colour RGB 0-1, opacity, film thickness nm, metal?)
STACK = [("nwell", (0.10, 0.05, 0.16), 0.35, 120, 0), ("diff", (0.10, 0.32, 0.18), 0.9, 180, 0),
         ("poly", (0.62, 0.16, 0.22), 0.9, 260, 0), ("li1", (0.36, 0.22, 0.70), 0.45, 330, 1),
         ("met1", (0.10, 0.62, 0.88), 0.72, 420, 1), ("met2", (0.95, 0.70, 0.25), 0.7, 520, 1),
         ("met3", (0.85, 0.30, 0.72), 0.68, 610, 1), ("met4", (0.30, 0.85, 0.80), 0.62, 720, 1),
         ("met5", (0.98, 0.62, 0.34), 0.55, 840, 1)]
VIAS = ["mcon", "via", "via2", "via3", "via4"]
# crop to the placed core (rows of cells), dropping the empty IO margin
_d = m("diff"); _ys, _xs = np.where(_d > 0.5); Y0, Y1, X0, X1 = _ys.min(), _ys.max(), _xs.min(), _xs.max()
_m = m
def m(n): return _m(n)[Y0:Y1, X0:X1]
h, w = m("met1").shape
col = np.zeros((h, w, 3), np.float32); col[:] = (0.015, 0.018, 0.03)    # bare silicon, near-black blue
film = np.full((h, w), 60.0, np.float32); metal = np.zeros((h, w), np.float32)
for name, c, a, t, isM in STACK:
    k = m(name) * a
    col = col * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]
    film = film * (1 - k) + t * k; metal = np.maximum(metal, k * isM)
v = np.zeros((h, w), np.float32)
for n in VIAS: v = np.maximum(v, m(n))
col = col * (1 - 0.6 * v[..., None]) + np.array((1.0, 0.92, 0.75)) * 0.6 * v[..., None]   # bright via landings
# soft bloom on the brightest metal so it reads under keynote lighting (quarter-size blur)
lum = col.mean(2); small = Image.fromarray((np.clip(lum, 0, 1) * 255).astype(np.uint8)).resize((w // 4, h // 4))
glow = np.asarray(small.filter(ImageFilter.GaussianBlur(3)).resize((w, h)), np.float32) / 255.0
col = np.clip(col + 0.25 * glow[..., None] * col, 0, 1)
Image.fromarray((col ** (1 / 1.1) * 255).astype(np.uint8)).save(f"{outp}_color.png")
Image.fromarray((np.clip(film / 1000, 0, 1) * 255).astype(np.uint8)).save(f"{outp}_film.png")
Image.fromarray((np.clip(metal, 0, 1) * 255).astype(np.uint8)).save(f"{outp}_metal.png")
print("wrote", outp, w, h)
