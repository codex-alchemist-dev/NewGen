"""Meep FDTD smoke test: 2D dielectric waveguide bend, CW source, saves |Ez| field image. Usage: python meep_smoke.py OUTDIR"""
import sys, os, meep as mp, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; os.makedirs(out, exist_ok=True); mp.verbosity(0)
cell = mp.Vector3(16, 16); pml = [mp.PML(1.0)]
geo = [mp.Block(mp.Vector3(12, 1, mp.inf), center=mp.Vector3(-2.5, -3.5), material=mp.Medium(epsilon=12)),
       mp.Block(mp.Vector3(1, 12, mp.inf), center=mp.Vector3(3.5, 2), material=mp.Medium(epsilon=12))]
src = [mp.Source(mp.ContinuousSource(wavelength=2 * (11 ** 0.5), width=20), component=mp.Ez, center=mp.Vector3(-7, -3.5), size=mp.Vector3(0, 1))]
sim = mp.Simulation(cell_size=cell, boundary_layers=pml, geometry=geo, sources=src, resolution=10)
sim.run(until=200)
ez = sim.get_array(center=mp.Vector3(), size=cell, component=mp.Ez); eps = sim.get_array(center=mp.Vector3(), size=cell, component=mp.Dielectric)
plt.imshow(eps.T, cmap="binary", origin="lower"); plt.imshow(ez.T, cmap="RdBu", alpha=0.85, origin="lower"); plt.axis("off")
plt.savefig(f"{out}/meep_bend_ez.png", dpi=120, bbox_inches="tight"); print("meep", mp.__version__, "max|Ez|", float(np.abs(ez).max()))
