"""Build per-tile die textures for a floorplan JSON by tiling real routed-layout textures.
Usage: python die_package_textures.py FLOORPLAN.json TEXDIR OUTDIR
FLOORPLAN: {"mm_px":19,"tiles":[{"id","x","y","w","h","node","label"}...]} (from the SKU die map)
TEXDIR has <design>_color.png/_film.png/_metal.png (die_texture.py output).
Repeat pitch per node: 04A finest, 06E x1.15, 14A-E x1.4 (same density factors the die map uses).
This is art scaling of real layout; real blocks would be far smaller than drawn."""
import sys, json, os, numpy as np
from PIL import Image
fp, texdir, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
F = json.load(open(fp)); MMPX = F["mm_px"]
# per-tile block pattern (cycled across columns): mixed real designs, e.g. GPU = MAC arrays + register-file strips
DESIGN = {"gpu": ["mac16", "mac16", "regfile"], "hnpu": ["mac16", "regfile"], "druid": ["mac16", "regfile"],
          "kachekore": ["regfile"], "compute": ["mac4", "regfile", "mac4"], "lpisland": ["mac4", "regfile"],
          "default": ["mac4", "mac16", "regfile"]}
DENS = {"04A": 1.0, "06E": 1.15, "14A-E": 1.4}
BLOCK_MM = 5.0          # on-screen size of one routed block at 04A
PX_PER_MM = 200; MAXPX = 4096
cache = {}
def load(d):
    if d not in cache:
        cache[d] = [np.asarray(Image.open(f"{texdir}/{d}_{k}.png")) for k in ("color", "film", "metal")]
    return cache[d]
for i, t in enumerate(F["tiles"]):
    if t["id"] == "zam": continue
    wmm, hmm = t["w"] / MMPX, t["h"] / MMPX
    sc = min(1.0, MAXPX / (max(wmm, hmm) * PX_PER_MM)); W, H = int(wmm * PX_PER_MM * sc), int(hmm * PX_PER_MM * sc)
    blk = int(BLOCK_MM * DENS.get(t["node"], 1.15) * PX_PER_MM * sc)
    pat = DESIGN.get(t["id"], DESIGN["default"])
    nx, ny = W // blk + 2, H // blk + 2
    res = []
    for k in range(3):
        blocks = {}
        for d in set(pat):
            b = np.asarray(Image.fromarray(load(d)[k]).resize((blk, blk), Image.LANCZOS)); blocks[d] = b
        rows = []
        for y in range(ny):
            row = [blocks[pat[(x + y) % len(pat)]] for x in range(nx)]
            row = [b[:, ::-1] if (x % 2) else b for x, b in enumerate(row)]   # mirrored replicas
            r = np.concatenate(row, 1); rows.append(r[::-1] if (y % 2) else r)
        res.append(np.concatenate(rows, 0)[:H, :W])
    # tint toward the tile's die-map colour (keynote colour-coding), keep layout luminance
    tc = np.array([int(t["color"][j:j + 2], 16) for j in (1, 3, 5)], np.float32) / 255.0
    c = res[0].astype(np.float32) / 255.0; lum = c.mean(2, keepdims=True)
    res[0] = (np.clip((0.7 * c + 0.3 * lum * tc * 2.2) ** 1.25, 0, 1) * 255).astype(np.uint8)
    name = f"{i:02d}_{t['id']}"
    for k, a in zip(("color", "film", "metal"), res): Image.fromarray(a).save(f"{out}/{name}_{k}.png")
    t["tex"] = name
json.dump(F, open(f"{out}/floorplan_tex.json", "w"), indent=1)
print("textures:", len([t for t in F["tiles"] if "tex" in t]))
