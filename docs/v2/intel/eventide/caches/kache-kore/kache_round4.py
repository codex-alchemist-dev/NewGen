"""Kache Kore round 4 (PROPOSED): per-bank retention rung distribution on X9 under grounded AVt,
and active-mode Kache energy for the 2DKR glyph tier and an LLM KV cache. Prints every number in ROUND4.md."""
import math, random
from statistics import NormalDist
N = NormalDist()

# ---- 1. Per-bank rung distribution ----------------------------------------------------------
BANKS = 384                                     # X9 hot tier (ACTIVE.md), 12.2 MB each
BITS_BANK = 16*2**30*8/3.5/BANKS
WORDS = BITS_BANK/64                            # SECDED (72,64) words per bank
SS85 = 0.040*(85+273.15)/298.15
DRV0 = 4*SS85/math.log(10)                      # 83 mV at 85 C
RUNGS = (0.30, 0.35, 0.45)
WL = 0.05*0.010                                 # um^2, 04A cell device
SIG_G = 0.010                                   # bank-to-bank (global) Vt spread, 10 mV (A)
def p_bank_ok(V, sigma, k, shift):
    z = (V - DRV0 - k*shift)/(k*sigma)
    p = 1 - N.cdf(z)                            # bit fails at V
    return math.exp(-WORDS*math.comb(72, 2)*p*p) # no word with two failing bits
def run(avt, area, k, seed=1):
    random.seed(seed)
    sigma = avt*1e-3/math.sqrt(WL*area)
    counts = {r: 0 for r in RUNGS}; counts["fails 0.45"] = 0
    for _ in range(BANKS):
        shift = random.gauss(0, SIG_G)
        for r in RUNGS:
            if random.random() < p_bank_ok(r, sigma, k, shift):
                counts[r] += 1; break
        else:
            counts["fails 0.45"] += 1
    return sigma, counts
# step-1 power factor per rung relative to 0.30 V (rail ratio only)
REL = {0.30: 1.0, 0.35: 0.35/0.30, 0.45: 0.45/0.30}
X9_STEP1_85 = 17.976                             # mW, whole hot tier at 0.30 V (round 3)
print(f"Bank: {BITS_BANK:.2e} bits, {WORDS:.2e} words; DRV0 85C {DRV0*1e3:.0f} mV; bank-to-bank sigma {SIG_G*1e3:.0f} mV (A)")
cases = [(1.0, 1, 1.2), (1.0, 4, 1.2), (1.5, 4, 1.2), (0.5, 1, 1.2), (1.0, 4, 2.5), (0.5, 4, 2.5)]
for avt, area, k in cases:
    sigma, c = run(avt, area, k)
    ok = BANKS - c["fails 0.45"]
    mw = sum(c[r]*REL[r] for r in RUNGS)/BANKS*X9_STEP1_85 if ok == BANKS else float('nan')
    share = ", ".join(f"{r:.2f} V {c[r]/BANKS*100:.0f}%" for r in RUNGS)
    print(f"  AVt {avt} mV.um, area x{area}, k {k}: sigma {sigma*1e3:.0f} mV -> {share}, fails 0.45 V {c['fails 0.45']/BANKS*100:.0f}%"
          + (f"; X9 step 1 at 85 C {mw:.1f} mW" if ok == BANKS else ""))

# ---- 2. Glyph tier (2DKR) ---------------------------------------------------------------------
GLYPH_B = 4.6e3                                  # bytes per glyph-phase (2DKR round 12)
PJ = {"0.4 planning (C)": 0.4, "0.21 hot hit (derived)": 0.21, "ZAM 1.2 (F)": 1.2}
GLYPHS_PAGE = 157782/13                          # 2DKR SUMMARY: 13 pages
ONTILE_MISS = 1 - 0.864                          # first-load on-tile hit 86.4%
print(f"\nGlyph fetch from Kache: " + ", ".join(f"{n}: {GLYPH_B*8*p*1e-3:.1f} nJ" for n, p in PJ.items()))
fetches = GLYPHS_PAGE*ONTILE_MISS
print(f"Page load: {GLYPHS_PAGE:.0f} glyphs, {fetches:.0f} Kache fetches -> " +
      ", ".join(f"{n}: {fetches*GLYPH_B*8*p*1e-6:.1f} uJ" for n, p in PJ.items()))
for hz in (120, 240):
    print(f"Worst case, full re-layout every frame at {hz} Hz: " +
          ", ".join(f"{n}: {fetches*hz*GLYPH_B*8*p*1e-9:.2f} mW" for n, p in PJ.items()))
print("Blit per glyph (2DKR): 1.5 nJ")

# ---- 3. LLM KV cache in Kache --------------------------------------------------------------------
# 8B-class model, Llama-3-8B shape (A): 32 layers, 8 KV heads, head dim 128 -> 65,536 values/token
VALS = 2*32*8*128//2*1                           # K and V: 2 x 32 x 8 x 128 = 65,536
VALS = 2*32*8*128
CTX = 128*1024
for name, bytes_ in (("FP16", 2), ("FP8", 1), ("FP4", 0.5)):
    kv = VALS*bytes_*CTX
    print(f"\nKV {name}: {VALS*bytes_/1024:.0f} KB/token, {kv/2**30:.1f} GiB at 128k")
    for n, p in PJ.items():
        print(f"   decode read per token at {n}: {kv*8*p*1e-9:.1f} mJ")
    print(f"   KV-bound ceiling at 48 TB/s: {48e12/kv:,.0f} tok/s; Kache power at 48 TB/s {48*8*0.4:.0f} W (0.4)")
    print(f"   prefill write per token: {VALS*bytes_*8*0.4e-12*1e6:.2f} uJ; IGZO hold at 85 C: {kv/2**20*8e-9*1e3:.3f} mW")
