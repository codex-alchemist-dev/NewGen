"""colour-science smoke test: plot standard gamuts on the CIE 1931 diagram and print their xy areas.
Usage: micromamba run -n optics python colour_smoke.py OUTDIR  (pure library demo; no NewGen numbers)"""
import sys, os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, colour
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def area(p): x, y = p[:, 0], p[:, 1]; return 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))
for n in ["sRGB", "DCI-P3", "ITU-R BT.2020"]:
    cs = colour.RGB_COLOURSPACES[n]; print(f"{n:15s} xy area {area(cs.primaries):.4f}")
colour.plotting.plot_RGB_colourspaces_in_chromaticity_diagram_CIE1931(["sRGB", "DCI-P3", "ITU-R BT.2020"], show=False)
plt.savefig(f"{out}/gamuts_cie1931.png", dpi=130)
print("colour", colour.__version__)
