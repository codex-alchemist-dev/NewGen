"""Kache Kore round 3 (PROPOSED): variation sigma at the 0.30 V hold, retention ladder at 40 and 85 C,
and a 64-100 TB/s fabric cost sketch. Prints every number in RETENTION.md section 2/5 and ACTIVE.md section 5."""
import math
from importlib.machinery import SourceFileLoader
import os, io, contextlib
here = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    R = SourceFileLoader("r", os.path.join(here, "kache_retention.py")).load_module()

# ---- 1. Sigma needed at the hold ---------------------------------------------------------
HOT_BITS = 16*2**30*8/3.5                      # X9 hot tier
def nsig_raw(bits): return math.sqrt(2*math.log(bits))
# With SECDED per 72-bit word: array fails if any word has 2 bad bits. Target P(array) = 1e-3.
words = HOT_BITS/64
p2 = 1e-3/(math.comb(72, 2)*words); p_bit = math.sqrt(p2)
from statistics import NormalDist
nsig_ecc = -NormalDist().inv_cdf(p_bit)
DRV0_85 = 4*R.ss(85)/math.log(10)
# Mismatch sensitivity k (V of DRV per V of sigma-step): 2.5 (round 2, A) or 1.2 calibrated on Qin 2004
# (0.13 um: +92 mV DRV at 3 sigma; assuming that cell's sigma Vt was 25 mV, A).
K = {"k 2.5 (round 2)": 2.5, "k 1.2 (Qin 2004 calibrated)": 92/(3*25)}
print(f"X9 hot tier {HOT_BITS:.2e} bits: raw tail {nsig_raw(HOT_BITS):.2f} sigma; with SECDED (72,64) tail {nsig_ecc:.2f} sigma (p_bit {p_bit:.1e})")
print(f"DRV0 at 85 C: {DRV0_85*1e3:.0f} mV")
for rail in (0.30, 0.35, 0.45):
    row = []
    for kn, k in K.items():
        for tag, n in (("no ECC", nsig_raw(HOT_BITS)), ("SECDED", nsig_ecc)):
            row.append(f"{kn}, {tag}: {(rail-DRV0_85)/(k*n)*1e3:.1f} mV")
    print(f"  sigma Vt needed at {rail:.2f} V -> " + " | ".join(row))
# Pelgrom: sigma = AVt / sqrt(W L). 04A cell device: W 0.05 um (3 sheets), L 0.010 um (Lg 5-10 nm, CFET-2D)
WL = 0.05*0.010
for avt in (0.5, 1.0, 1.5):
    print(f"  AVt {avt} mV.um -> sigma {avt/math.sqrt(WL):.0f} mV at W.L {WL} um^2; area x4 -> {avt/math.sqrt(4*WL):.0f} mV")
for kn, k in K.items():
    smax = (0.30-DRV0_85)/(k*nsig_ecc)
    print(f"  AVt needed at 0.30 V ({kn}, SECDED): {smax*1e3*math.sqrt(WL):.2f} mV.um at 1x area, {smax*1e3*math.sqrt(4*WL):.2f} at 4x area")
# 2D anchor: Smithe et al., ACS Nano 11, 8456 (2017): sigma VT ~1.1 V on thick back oxide, ~33 mV projected at EOT 0.9 nm, ~10 um^2 devices
print(f"  2D anchor (Smithe 2017): 33 mV at ~10 um^2 and EOT 0.9 nm -> AVt-equivalent {33*math.sqrt(10):.0f} mV.um (device-to-device, not pure Pelgrom)")

# ---- 2. Retention ladder at 40 and 85 C (X9, 16 GB) --------------------------------------
GB = 16; tot = GB*1024; hot = tot/3.5; keep = 64
def mW(T, step, rung=0.30):
    dvt = R.DVT_MID
    if step == 0: return (hot*R.sram_uW_MB(T) + (tot-hot)*R.igzo(T))/1e3
    if step == 1: return (hot*R.sram_uW_MB(T, rung, dvt) + (tot-hot)*R.igzo(T))/1e3
    if step == 2: return (keep*R.sram_uW_MB(T, rung, dvt) + (tot-keep)*R.igzo(T))/1e3
E_move = (hot-keep)*2*R.uJ(0.4)/1e3          # mJ, IGZO round trip for the moved lines
print(f"\nX9 ladder: move energy (IGZO round trip, {hot-keep:.0f} MB) {E_move:.1f} mJ")
for T in (40, 85):
    s = [mW(T, i) for i in range(3)]
    tbe = E_move/(s[1]-s[2])                   # s
    print(f"  {T} C: step0 {s[0]:.2f} mW, step1 {s[1]:.3f} mW, step2 {s[2]:.4f} mW; step2 break-even {tbe:.1f} s; "
          f"rung 0.35 step1 {mW(T,1,0.35):.3f} mW")
    for dur in (10, 60, 600, 3600):
        e1 = s[1]*dur; e2 = (s[2]*dur + E_move) if dur > tbe else e1
        print(f"     idle {dur:5d} s: step1 only {e1:8.1f} mJ, ladder {min(e1, s[2]*dur+E_move):8.1f} mJ")

# ---- 3. Fabric 64-100 TB/s cost sketch ---------------------------------------------------
OTHER = 58; FAB0 = 125                          # TB/s
FJ = 6.5                                        # fJ/bit, FOveros ledger 200 G column (proposed)
EDGE = 4.0                                      # Tb/s per mm, arXiv 2509.20584 (FOveros ledger)
AREA_IO = 0.3                                   # TB/s per mm^2 optical area I/O (floorplan MC demand density, A as capability)
KACHE_FOOT = 553/2                              # mm^2, Kache 553 mm^2 of 06E over 2 tiers (floorplan)
LANE = 200                                      # Gb/s per wavelength
print("\nFabric options (X9):")
for name, kache, fab in (("F0 today", 48, 125), ("F1", 64, 156.25), ("F2", 100, 187.5)):
    load = (OTHER+kache)/fab
    pbps = fab*8/1000
    lanes = fab*8e3/LANE
    combs = math.ceil(pbps/0.5)                 # ledger: 2 combs per 1 Pbps with margin -> 0.5 Pbps per comb
    print(f"  {name}: fabric {pbps:.2f} Pbps ({fab:.0f} TB/s), Kache {kache} TB/s, load {load*100:.0f}%; "
          f"lanes {lanes:.0f} at {LANE} G (+{lanes-FAB0*8e3/LANE:.0f}); combs {combs} (+{combs-2}), comb overhead +{(combs-2)*0.4:.1f} W; "
          f"fabric link power {pbps*1e15*FJ*1e-15:.1f} W (+{(pbps-1)*1e15*FJ*1e-15:.1f}); "
          f"edge for all fabric {pbps*1000/EDGE:.0f} mm (+{(pbps-1)*1000/EDGE:.0f}); "
          f"Kache optical I/O area {kache/AREA_IO:.0f} mm^2 = {kache/AREA_IO/KACHE_FOOT*100:.0f}% of the {KACHE_FOOT:.0f} mm^2 footprint; "
          f"Kache array power {kache*8*0.4:.0f} W at 0.4, {kache*8*0.21:.0f} W at 0.21; hot banks {kache*1e12/(2e9*64):.0f}")
