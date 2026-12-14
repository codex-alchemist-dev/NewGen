"""Render a 2D scalar field from a .vtu (Elmer/FEniCS/any) with matplotlib. Usage: python vtu_2d_png.py FILE.vtu FIELD OUT.png"""
import sys, meshio, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.tri as mtri
m = meshio.read(sys.argv[1]); f = m.point_data[sys.argv[2]].ravel()
tri = np.vstack([c.data for c in m.cells if c.type == "triangle"])
T = mtri.Triangulation(m.points[:, 0], m.points[:, 1], tri)
plt.figure(figsize=(6, 5)); plt.tricontourf(T, f, 64, cmap="inferno"); plt.colorbar(label=sys.argv[2]); plt.axis("equal"); plt.axis("off")
plt.savefig(sys.argv[3], dpi=140, bbox_inches="tight"); print(sys.argv[2], "min", f.min(), "max", f.max())
