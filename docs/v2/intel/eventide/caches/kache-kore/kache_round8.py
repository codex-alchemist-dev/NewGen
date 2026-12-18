"""Kache Kore round 8: family audit against the V1 SKU pages (Dec 18 2026).
Francis rejected every V2 pitch because many assumed Atom uses ZAM. This script re-runs every
family-dependent Kache figure with each family's real backing memory, NPU and GPU (V1 skus.json).
Tags in ROUND8-FAMILY-AUDIT.md. Inputs are earlier rounds' figures unless marked A (assumption made here)."""
GB, MB = 1e9, 2**20

# ---- V1 family facts (family pages on main win over the generated SKU pages: Francis, Dec 18) ----
FAM = [
 # name,             Kache V2 GB (decided), backing memory,                 NPU,              GPU on the Kache port
 ("Core 500",        (2, 12),  "ZAM only, on-package (no DDR6)",          "low-power HNPU + LPNPU", "Druid"),
 ("Core i500",       (4, 12),  "conventional DDR6 (no ZAM)",              "none (HNPU and LPNPU disabled)", "Druid only; F-suffix none"),
 ("Core Ultra 500",  (8, 12),  "ZAM + optional DDR6",                     "HNPU + LPNPU",       "Elementalist (every part, Francis Dec 17) + Druid"),
 ("Xeon X7",         (12, 12), "ZAM + DDR6",                              "HNPU + LPNPU",       "up to 4x E1080 + Druid"),
 ("Xeon X9",         (16, 16), "ZAM + DDR6",                              "HNPU + LPNPU",       "up to 4x E1080 + Druid"),
 ("Atom 500 / Atom Ultra 500", None, "LPDDR6X only (no ZAM, no DDR6)", "LPNPU only", "Druid"),
]
print("== 1. Families (V1) ==")
for n, k, m, npu, gpu in FAM:
    print(f"  {n:26s} Kache {'none' if k is None else f'{k[0]}-{k[1]} GB':9s} | {m:42s} | {npu:20s} | {gpu}")

# ---- backing-store energy per bit ----
EZ = 1.21e-12                       # ZAM 1.2 decided + 0.01 fabric (round 6)
ED = (6e-12, 10e-12, 15e-12)        # DDR6 off-package DIMM path, low/planning/high (A). Anchors: HBM2 3.97 pJ/bit
                                    # (O'Connor et al., MICRO 2017), LPDDR-class ~4.5 (Druid round 3), GDDR5-class ~14.
DDR6_BW = (2*96/8*9.6e9, 2*96/8*12.8e9)   # two channels assumed (family page gives none), 96-bit DDR6 DIMMs (JEDEC preview), V1 "DDR6-9600+" to 12.8 GT/s
print(f"\n DDR6 dual-channel bandwidth {DDR6_BW[0]/GB:.0f}-{DDR6_BW[1]/GB:.0f} GB/s (A: 2 x 96-bit, 9.6-12.8 GT/s)")

# ---- retention power per MB (back-solved from RETENTION.md, X9 hot tier 4,571 MB) ----
HOT_X9_MB = 16e9/3.5/1e6
P045 = {25: 10.07e-6/18, 40: 11.7e-3/HOT_X9_MB, 85: 476e-3/HOT_X9_MB}   # W per MB at the 0.45 V park rail
PA   = {40: 0.29e-3/HOT_X9_MB, 85: 18.0e-3/HOT_X9_MB}                     # W per MB at option A (0.30 V + back gate)
bits_mb = 8*MB
print("\n== 2. Break-even per MB, i500 (DDR6) beside ZAM (RETENTION §3) ==")
rows = [("To ZAM, clean, 1.2 pJ/bit", bits_mb*EZ),
        ("To ZAM, dirty (write back + restore)", 2*bits_mb*EZ)]
for e in ED:
    rows += [(f"To DDR6, clean, {e*1e12:.0f} pJ/bit", bits_mb*e), (f"To DDR6, dirty, {e*1e12:.0f} pJ/bit", 2*bits_mb*e)]
for name, E in rows:
    t = {T: E/P for T, P in P045.items()}; ta = {T: E/P for T, P in PA.items()}
    print(f"  {name:38s} {E*1e6:6.1f} uJ | vs 0.45 V: {t[25]:6.0f} s / {t[40]:5.1f} s / {t[85]*1e3:5.0f} ms | vs A: {ta[40]:6.0f} s / {ta[85]:5.1f} s")

print("\n== 3. Step 2 on the I9 (12 GB, DDR6) ==")
HOT = 12e9/3.5; KEPT = 64e6; MOVED = HOT - KEPT
EI = (0.13e-12, 0.36e-12)
def mj(b, e): return b*8*e*1e3
print(f"  hot tier {HOT/GB:.2f} GB, moved {MOVED/GB:.2f} GB, IGZO tiers {(12e9-HOT)/GB:.2f} GB")
for dirty in (0.1, 0.3):
    r1 = [mj(MOVED, e) for e in EI]
    print(f"  dirty {dirty:.0%}: R1 demote all {r1[0]:.1f}-{r1[1]:.1f} mJ + displaced write-back to DDR6 "
          f"{mj(MOVED*dirty, ED[1]):.0f} mJ (10 pJ) | R2 drop clean {mj(MOVED*dirty,EI[0]):.1f}-{mj(MOVED*dirty,EI[1]):.1f} mJ "
          f"+ write-back {mj(MOVED*dirty*dirty, ED[1]):.1f} mJ")
print("  refill on wake (share of moved lines touched again):")
for frac in (0.05, 0.25, 1.0):
    b = MOVED*frac
    dd = [mj(b, e) for e in ED]
    print(f"   {frac:4.0%} ({b/GB:.2f} GB): from IGZO {mj(b,EI[0]):.1f}-{mj(b,EI[1]):.1f} mJ | from DDR6 {dd[0]:.0f}/{dd[1]:.0f}/{dd[2]:.0f} mJ, "
          f"bulk {b/DDR6_BW[1]*1e3:.1f}-{b/DDR6_BW[0]*1e3:.1f} ms")
# I9 Kache idle: option A 13 mW at 85 C, 0.22 mW at 40 C; step 2 0.34 / 0.01 mW (RETENTION §4)
for T, a, s2 in ((85, 13.0, 0.34), (40, 0.22, 0.01)):
    save = a - s2
    for e in ED:
        full = mj(MOVED, e)
        print(f"   {T} C: step 2 saves {save:.2f} mW; a full DDR6 refill at {e*1e12:.0f} pJ/bit ({full:.0f} mJ) pays back in {full/save:,.0f} s")
    r1w = mj(MOVED, EI[1])*2
    print(f"   {T} C: R1 round trip through IGZO ({r1w:.1f} mJ worst) pays back in {r1w/save:,.1f} s")
print("  first touch on a dropped line: DDR6 self-refresh exit ~0.3-0.4 us (A: DDR5 tXS = tRFC + 10 ns) + controller wake <=1.5 us (ledger)"
      " + ~90 ns access (A)")
print(f"  Wake Warm, 1 GB: from IGZO ~20 us (X9 port); from DDR6 {1e9/DDR6_BW[1]*1e3:.1f}-{1e9/DDR6_BW[0]*1e3:.1f} ms")

print("\n== 4. KV split rule per family ==")
# Balanced split (K1): with share f of the movable bytes in Kache, t = max((S - f*M)/Z, f*M/K). Optimum, when it fits: t = S/(Z+K).
# Gain over all-in-backing-store = (Z+K)/Z while the Kache share fits; never below 1.
for n, Z in (("X9, ZAM 42 TB/s, Kache 48 TB/s", 42e12),):
    print(f"  {n}: KV-only split at 8B 128k = 2.05x (round 5); ceiling (Z+K)/Z = {(Z+48e12)/Z:.2f}x")
print("  Core 500 / Ultra / X7: ZAM and Kache port bandwidth per family are not set in V2. Gain = 1 + K/Z, never below 1.")
# i500: no ZAM, no NPU. Whole 8B W4 model + KV pinned in Kache.
W = 8e9*0.5; kvtok = 2*32*8*128*0.5
for ctx in (32_000, 128_000):
    S = W + kvtok*ctx
    print(f"  i500 8B INT4, {ctx//1000}k FP4 KV: {S/GB:.2f} GB (fits the 12 GB I9 with {12-S/GB:.1f} GB left)")
    for Zd in DDR6_BW:
        print(f"    all in DDR6 at {Zd/GB:.0f} GB/s: {Zd/S:5.1f} tok/s, memory energy {mj(S, ED[1])/1e3*1e3:,.0f} mJ/token (10 pJ)")
    for K in (0.5e12, 1e12, 2e12):
        print(f"    pinned in Kache, port {K/1e12:.1f} TB/s (A): {K/S:6.0f} tok/s, {mj(S,EI[0]):.0f}-{mj(S,EI[1]):.0f} mJ/token")
