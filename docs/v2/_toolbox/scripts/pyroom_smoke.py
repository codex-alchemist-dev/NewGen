"""pyroomacoustics smoke test: shoebox room, image-source + ray tracing hybrid, RT60 and an RIR plot. Usage: python pyroom_smoke.py OUTDIR"""
import sys, os, numpy as np, pyroomacoustics as pra, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
room = pra.ShoeBox([6, 4.5, 3], fs=48000, materials=pra.Material(0.25, 0.1), max_order=3, ray_tracing=True, air_absorption=True)
room.set_ray_tracing(); room.add_source([1.5, 2.0, 1.6]); room.add_microphone([4.2, 2.6, 1.2])
room.compute_rir(); rir = room.rir[0][0]
print("pyroomacoustics", pra.__version__, "RT60 measured [s]:", round(float(room.measure_rt60()[0, 0]), 3), "Sabine est:", round(float(room.rt60_theory()), 3))
plt.plot(np.arange(len(rir)) / 48000, rir); plt.xlabel("s"); plt.title("Room impulse response"); plt.savefig(f"{out}/rir.png", dpi=120)
