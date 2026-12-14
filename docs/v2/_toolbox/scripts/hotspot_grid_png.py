"""Plot layer 0 (silicon) of a HotSpot grid steady file. Usage: python hotspot_grid_png.py FLP GRIDSTEADY ROWS COLS OUT.png"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
flp, grid, R, C, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
vals = []
for line in open(grid):
    p = line.split()
    if line.startswith("Layer") and vals: break
    if len(p) == 2 and p[0].isdigit(): vals.append(float(p[1]))
T = np.array(vals[:R * C]).reshape(R, C) - 273.15
fig, ax = plt.subplots(figsize=(7, 7)); im = ax.imshow(T, cmap="inferno", origin="upper")
W = H = None; blocks = [l.split() for l in open(flp) if l.strip() and not l.startswith("#")]
W = max(float(b[1]) + float(b[3]) for b in blocks); H = max(float(b[2]) + float(b[4]) for b in blocks)
for b in blocks:
    n, w, h, x, y = b[0], *map(float, b[1:5])
    ax.add_patch(plt.Rectangle((x / W * C - .5, (H - y - h) / H * R - .5), w / W * C, h / H * R, fill=False, ec="w", lw=.6))
    ax.text((x + w / 2) / W * C, (H - y - h / 2) / H * R, n, color="w", fontsize=6, ha="center", va="center")
plt.colorbar(im, label="°C"); ax.axis("off"); plt.savefig(out, dpi=140, bbox_inches="tight"); print("max", T.max().round(2), "min", T.min().round(2))
