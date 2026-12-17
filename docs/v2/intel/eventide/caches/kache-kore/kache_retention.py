"""Kache Kore idle retention, round 2 (PROPOSED). Prints every number in RETENTION.md.
Round 2 replaces the Druid-L2 per-MB rate with a 04A HVT cell leakage figure derived from
nodes/04A/ELECTRICAL.md, and derives the hot-tier data retention voltage (DRV).
Tags: F Francis, C coordinator, U tile doc unchecked, A assumption made here."""
import math

# --- 04A device figures (nodes/04A/ELECTRICAL.md) ----------------------------------------
VT_HVT25 = 0.24      # HVT Vt, meets 1 pA/um at 25 C (C)
SS25 = 0.040         # V/dec at 25 C (A in 04A doc); scales with T/298 (computed there)
DVT_DT = -0.001      # V per K (04A operating-range section)
I_REF = 1e-6         # A/um at Vgs = Vt (04A method)
def ss(T): return SS25*(T+273.15)/298.15
def vt(T, dvt=0.0): return VT_HVT25 + DVT_DT*(T-25) + dvt
def ioff(T, dvt=0.0): return I_REF*10**(-vt(T, dvt)/ss(T))      # A per um, Vgs = 0

# --- Cell leakage model (A) ---------------------------------------------------------------
W_LEAK = 0.15        # um of off-device width leaking per bit: 3 off paths x 0.05 um (3-sheet device) (A)
BITS = 8*2**20
def sram_uW_MB(T, V=0.45, dvt=0.0): return BITS*W_LEAK*ioff(T, dvt)*V*1e6

# Back gate: 0.3 V swing cap; coupling 0.16-0.28 V/V from the 04A C_q table -> dVt 49-84 mV
BG_SWING = 0.30
COUPLING = {"Cq 12 (low)": 0.09/0.55, "Cq 8 (mid)": 0.09/0.45, "Cq 3 (high)": 0.09/0.32}
DVT_MID = BG_SWING*COUPLING["Cq 8 (mid)"]

print("04A HVT Ioff (pA/um):", {T: round(ioff(T)*1e12, 1) for T in (25, 40, 85, 125)})
print("SS (mV/dec):", {T: round(ss(T)*1e3, 1) for T in (25, 40, 85)})
print("Back-gate dVt at 0.3 V swing (mV):", {k: round(BG_SWING*c*1e3) for k, c in COUPLING.items()})
print("\nHot-tier SRAM retention, 04A cell (uW per MB):")
for label, V, dvt in [("0.45 V park rail", 0.45, 0), ("0.30 V rail", 0.30, 0), ("0.30 V + back gate (mid)", 0.30, DVT_MID)]:
    print(f"  {label:26s}", {T: round(sram_uW_MB(T, V, dvt), 3) for T in (25, 40, 85)})
druid = {25: 0.62, 40: 1.81, 85: 43.8}
print("  Druid-L2 rate (round 1)    ", druid)
for T in (40, 85):
    print(f"  Option A factor at {T} C: {sram_uW_MB(T)/sram_uW_MB(T,0.30,DVT_MID):.0f}x"
          f" (back gate range {sram_uW_MB(T)/sram_uW_MB(T,0.30,BG_SWING*COUPLING['Cq 12 (low)']):.0f}-{sram_uW_MB(T)/sram_uW_MB(T,0.30,BG_SWING*COUPLING['Cq 3 (high)']):.0f}x)")

# --- Data retention voltage (A, derivation) -----------------------------------------------
# DRV = DRV0 + mismatch term. DRV0: cross-coupled pair keeps loop gain > 1 in subthreshold,
# about 4 * n*kT/q = 4 * SS/ln10. Mismatch: DRV moves ~2.5 V per V of worst-pair Vt offset,
# at the tail of the array (N sigma for the bit count).
def drv(T, sigma, bits):
    nsig = math.sqrt(2*math.log(bits))           # tail of a Gaussian over 'bits' samples
    return 4*ss(T)/math.log(10) + 2.5*nsig*sigma, nsig
hot_bits_x9 = 16*2**30*8/3.5
print(f"\nDRV, X9 hot tier ({hot_bits_x9:.2e} bits):")
for sigma in (0.002, 0.005, 0.010, 0.012, 0.015):
    d25, n = drv(25, sigma, hot_bits_x9); d85, _ = drv(85, sigma, hot_bits_x9)
    print(f"  sigma Vt {sigma*1e3:4.0f} mV ({n:.1f} sigma tail): DRV 25C {d25*1e3:4.0f} mV, 85C {d85*1e3:4.0f} mV -> margin at 0.30 V: {(0.30-d85)*1e3:4.0f} mV")
# Largest sigma that still holds at 0.30 V, 85 C
lo, hi = 0.0, 0.05
for _ in range(60):
    mid = (lo+hi)/2
    lo, hi = (mid, hi) if drv(85, mid, hot_bits_x9)[0] < 0.30 else (lo, mid)
print(f"  Largest sigma Vt holding at 0.30 V, 85 C: {lo*1e3:.1f} mV")
print("  Back gate: DRV0 depends on slope, not Vt, so +60 mV Vt does not raise DRV0;"
      " back-gate coupling spread adds to sigma (A).")

# --- Break-even and per-family tables (round 2 rate) --------------------------------------
SRAM_FRAC = 1/3.5
I25, I85 = 0.08e-3, 8e-3                      # IGZO hold uW/MB (ledger A)
ki = math.log(I85/I25)/60
def igzo(T): return I25*math.exp(ki*(T-25))
def uJ(pj): return BITS*pj*1e-12*1e6
def A(T): return sram_uW_MB(T, 0.30, DVT_MID)
cases = [("To IGZO, round trip", 2*uJ(0.4)), ("To ZAM, clean, 1.2 pJ/bit", uJ(1.2)),
         ("To ZAM, clean, 0.57 pJ/bit", uJ(0.57)), ("To ZAM, dirty, write back + restore", 2*uJ(1.2))]
print("\nBreak-even per MB vs 0.45 V retention (25/40/85 C) | vs option A (40/85 C)")
for n, E in cases:
    b = [E/(sram_uW_MB(T)-igzo(T)) for T in (25, 40, 85)]
    a = [E/(A(T)-igzo(T)) for T in (40, 85)]
    print(f"  {n:36s} {E:5.1f} uJ | {b[0]:7.1f} s {b[1]:7.2f} s {b[2]*1e3:7.1f} ms | {a[0]:8.0f} s {a[1]:6.1f} s")

KEEP = 64
def kache(GB, T, opt):
    if GB == 0: return 0.0
    tot = GB*1024; hot = tot*SRAM_FRAC
    s = {"base": sram_uW_MB(T), "A": A(T)}
    if opt in ("base", "A"): return (hot*s[opt] + (tot-hot)*igzo(T))/1e3
    if opt == "B": return (KEEP*sram_uW_MB(T) + (tot-KEEP)*igzo(T))/1e3
    if opt == "AB": return (KEEP*A(T) + (tot-KEEP)*igzo(T))/1e3
fams = [("Core 500", 2, 12), ("Core i500", 4, 12), ("Core Ultra 500", 8, 12), ("Xeon X7", 12, 12), ("Xeon X9", 16, 16)]
def fmt(lo, hi, T, o):
    a, b = kache(lo, T, o), kache(hi, T, o)
    f = lambda x: f"{x:.2f}" if x < 10 else f"{x:.0f}"
    return f(b) if lo == hi else f"{f(a)}-{f(b)}"
print("\nKache idle mW, smallest-largest part: today | A | B | A+B  (40 C ; 85 C)")
for f, lo, hi in fams:
    print(f"  {f:15s} 40C " + " | ".join(fmt(lo, hi, 40, o) for o in ("base","A","B","AB"))
          + " ; 85C " + " | ".join(fmt(lo, hi, 85, o) for o in ("base","A","B","AB")))

# Family totals: ledger 'now' (which used the Druid rate) with the Kache line replaced
ledger = {"Core 500 (C9)":(132,283,12,12), "Core i500 (I9)":(107,257,12,12), "Core Ultra 500 (U7)":(146,299,12,12),
          "Core Ultra 500 (U9)":(156,309,12,12), "Xeon (X7)":(164,372,16,12), "Xeon (X9)":(218,428,16,16)}
def druid_line(GB, T): return GB*1024*SRAM_FRAC*druid[T]/1e3
print("\nFamily idle totals mW: today(04A rate) | A | B | A+B  (40 C ; 85 C)")
for f, (n40, n85, lGB, GB) in ledger.items():
    row = []
    for T, n in ((40, n40), (85, n85)):
        row.append(" | ".join(f"{n - druid_line(lGB,T) + kache(GB,T,o):.0f}" for o in ("base","A","B","AB")))
    print(f"  {f:20s} {GB:2d} GB  40C {row[0]} ; 85C {row[1]}")
