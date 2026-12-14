"""Plot |U| + streamlines from an OpenFOAM 2D structured case (blockMesh NX x NY, ascii). Usage: python foam_cavity_png.py CASE/TIME/U NX NY OUT.png"""
import sys, re, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f, nx, ny, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
s = open(f).read(); blk = s.split("internalField")[1].split("(", 1)[1]
v = np.array(re.findall(r"\(([-\d.e+]+) ([-\d.e+]+) ([-\d.e+]+)\)", blk)[:nx * ny], float)
U, V = v[:, 0].reshape(ny, nx), v[:, 1].reshape(ny, nx); M = np.hypot(U, V)
x, y = np.linspace(0, 1, nx), np.linspace(0, 1, ny)
plt.figure(figsize=(6, 6)); plt.imshow(M, origin="lower", extent=(0, 1, 0, 1), cmap="magma")
plt.streamplot(x, y, U, V, color="w", density=1.4, linewidth=.6); plt.axis("off"); plt.savefig(out, dpi=140, bbox_inches="tight")
print("max |U|", M.max().round(4))
