"""LPNPU V2 per-tile budgets (Dec 18 2026). All inputs are stated assumptions or
figures from merged V2 docs; outputs are planning numbers, not measurements."""
# --- always-on floor (uW), 25 C / 85 C ---
old = dict(wake=(20, 20), sram=(0.2, 19), heartbeat=(0.3, 0.3), sonar=(0.3, 0.3), gated=(1, 20))
# new: nW wake domain (assumed 1 uW: 510 pW XO + 5.8 nW timer + async latches + event input buffers)
# Sentinel SRAM shrinks to 64 KB activations (weights on the IGZO shelf): 0.5 MB -> 64 KB
k = 64 / 512
new = dict(wake=(1, 1), sram=(0.2 * k, 19 * k), heartbeat=(0.3, 0.3), sonar=(0.3, 0.3), gated=(1, 20),
           shelf_refresh=(0.001, 0.06))
# Sleep Bias: reverse bias from the decided 06E buried bias layer on gated logic and
# retained SRAM while asleep. 06E Ioff moves ~180x per 100 mV; we book only 10x.
sb = dict(new); sb["gated"] = (0.1, 2.0); sb["sram"] = (new["sram"][0] / 10, new["sram"][1] / 10)
for n, d in [("rejected pitch", old), ("per-tile V2", new), ("+ Sleep Bias", sb)]:
    print(f"{n:15s} floor 25C {sum(v[0] for v in d.values()):5.1f} uW   85C {sum(v[1] for v in d.values()):5.1f} uW")
# shelf refresh: 64 Mbit * 1 fJ/bit (assumed) / retention (1000 s at 25 C, 1 s hot assumed)
bits = 8 * 2**20 * 8
print(f"IGZO shelf refresh: {bits*1e-15/1000*1e6:.4f} uW @1000 s, {bits*1e-15/1*1e6:.3f} uW @1 s")
# --- wake to 88 TOPS: 7.5 MB ---
B = 7.5 * 2**20 * 8
for name, bw, pj in [("Kache via port", 0.5e12, 0.4), ("ZAM rated via port", 0.5e12, 0.57), ("IGZO shelf, local", 8e12, 0.05)]:
    print(f"reload {name:20s} {B/8/bw*1e6:6.2f} us  {B*pj*1e-12*1e6:6.1f} uJ")
# --- ternary assistant ---
tau = 3.5
for name, gb, gop in [("Llama 3.2 1B (pitch default)", None, None), ("BitNet b1.58 2B", 0.4, 4.0)]:
    if gb is None:
        print(f"{name:30s} 0.86 mJ/token (from ROUND8-ASSISTANT), 2.8 mW talking"); continue
    e = gb * 1e9 * 8 * 0.4e-12 / tau + gop * 1e9 / 63e12
    print(f"{name:30s} {e*1e3:.2f} mJ/token  talking {e*3.3*1e3:.2f} mW  busy hour {0.45*e/0.86e-3:.2f} mW")
# --- long-rhythm forecaster cost ---
ops = 490 * 1000 * 5 / 10e-3     # per thread per s
for thr in (20,):
    g = ops * thr
    print(f"long-rhythm scan {g/1e9:.1f} GOP/s for {thr} threads: {g/318e12*1e6:.0f} uW @318 TOPS/W, {g/63e12*1e6:.0f} uW @63 TOPS/W")
# --- thermal twin ---
g = 108 * 1000 * 2 * 10e3
print(f"thermal twin {g/1e9:.1f} GOP/s: {g/318e12*1e6:.0f}-{g/63e12*1e6:.0f} uW")
# --- learn-in-place ---
e = 64e3 * 2 * 3 / 63e12
print(f"learn-in-place update (64k params): {e*1e9:.1f} nJ; at 10 Hz {e*10*1e9:.0f} nW")
# --- core granule ---
for fam, t in [("Atom/AtomU/Core500/Pro/Xeon", 88), ("U3", 20), ("U5", 24), ("U7", 28), ("U9", 32)]:
    print(f"{fam:28s} {t} TOPS = {t//2} Neuron cores")
