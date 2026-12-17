"""Kache Kore idle retention options (PROPOSED). Prints every number in RETENTION.md.
Inputs are the hub idle ledger figures (families/IDLE-LEDGER.md, round 3) or labelled ASSUMPTIONS."""
import math

# --- Ledger inputs (families/IDLE-LEDGER.md / idle_ledger.py) ---------------------------
P25, P85 = 0.01e3/16, 0.7e3/16              # SRAM retention uW/MB at 0.45 V park rail (Druid r3 scaled)
k = math.log(P85/P25)/60
def sram(T): return P25*math.exp(k*(T-25))  # uW per MB
SRAM_FRAC = 1/3.5                           # ledger ASSUMPTION: hot tier = 1/3.5 of Kache
I25, I85 = 0.08e-3, 8e-3                    # IGZO hold, uW per MB (ledger ASSUMPTION)
ki = math.log(I85/I25)/60
def igzo(T): return I25*math.exp(ki*(T-25))
BITS = 8*2**20                               # bits per MB
def uJ(pj): return BITS*pj*1e-12*1e6         # transfer energy per MB in uJ
E_KACHE = 0.4                                # pJ/bit Kache access (coordinator figure, C)
E_ZAM, E_ZAM_RATED = 1.2, 0.57               # pJ/bit ZAM (F) / rated (U)

# --- Retention-voltage option (ASSUMPTIONS, this doc) -----------------------------------
V0, V1 = 0.45, 0.30          # park rail -> retention rail (04A Vmin ladder step); DRV must be <= 0.30 V (open)
DIBL_I = 1.5                 # leakage current falls 1.5x from 0.45 to 0.30 V (A)
RV_rail = (V1/V0)/DIBL_I     # power factor from rail drop alone
DVT, SS = 0.060, 0.065       # reverse back-gate Vt shift 60 mV; 65 mV/dec subthreshold slope (A)
RV_bg = 10**(-DVT/SS)        # power factor from back-gate
RV = RV_rail*RV_bg
def sram_rv(T): return sram(T)*RV

print(f"SRAM retention uW/MB  : 25C {sram(25):.2f}  40C {sram(40):.2f}  85C {sram(85):.1f}")
print(f"Retention voltage     : rail factor {1/RV_rail:.2f}x, back-gate {1/RV_bg:.1f}x, combined {1/RV:.0f}x lower")
print(f"  -> uW/MB            : 40C {sram_rv(40):.3f}  85C {sram_rv(85):.2f}")
print(f"IGZO hold uW/MB       : 40C {igzo(40)*1e3:.2f} nW  85C {igzo(85)*1e3:.1f} nW")

# --- Break-even (t_be = E_transfer / P_saved) -------------------------------------------
cases = [
  ("To IGZO, one way (ledger)",            uJ(E_KACHE)),
  ("To IGZO, round trip (down + promote)", 2*uJ(E_KACHE)),
  ("To ZAM, clean line (restore only)",    uJ(E_ZAM)),
  ("To ZAM, clean line, rated 0.57",       uJ(E_ZAM_RATED)),
  ("To ZAM, dirty line (write back + restore)", 2*uJ(E_ZAM)),
]
print("\nBreak-even per MB vs SRAM retention at 0.45 V | vs lowered retention voltage")
for name, E in cases:
    row=[]
    for T in (25, 40, 85):
        row.append(E/(sram(T)-igzo(T)))
    row2=[E/(sram_rv(T)-igzo(T)) for T in (40, 85)]
    print(f"  {name:42s} E {E:5.1f} uJ | 25C {row[0]:6.1f} s  40C {row[1]:6.2f} s  85C {row[2]*1e3:6.0f} ms | RV 40C {row2[0]:6.1f} s  85C {row2[1]:5.2f} s")

# --- Per-family Kache idle (hot tier + IGZO hold) ---------------------------------------
KEEP = 64
def kache(GB, T, opt):
    total = GB*1024; hot = total*SRAM_FRAC
    if GB == 0: return 0.0
    if opt == "base": return (hot*sram(T) + (total-hot)*igzo(T))/1e3
    if opt == "rv":   return (hot*sram_rv(T) + (total-hot)*igzo(T))/1e3
    if opt == "keep": return (KEEP*sram(T) + (total-KEEP)*igzo(T))/1e3
    if opt == "keeprv": return (KEEP*sram_rv(T) + (total-KEEP)*igzo(T))/1e3
fams = [("Core 500", 2, 12), ("Core i500", 4, 12), ("Core Ultra 500", 8, 12),
        ("Core Xeon 500 (X7)", 12, 12), ("Core Xeon 500 (X9)", 16, 16), ("Atom / Atom Ultra", 0, 0)]
print("\nKache idle mW (smallest-largest part): base | retention voltage | 64 MB kept + rest in IGZO/ZAM | 64 MB kept at retention voltage")
for f, lo, hi in fams:
    out=[]
    for T in (40, 85):
        out.append(" / ".join(f"{kache(lo,T,o):.2f}-{kache(hi,T,o):.2f}" if lo!=hi else f"{kache(hi,T,o):.2f}" for o in ("base","rv","keep","keeprv")))
    print(f"  {f:22s} 40C: {out[0]}\n  {'':22s} 85C: {out[1]}")

# --- Family totals: ledger 'now' totals with the Kache line swapped ----------------------
ledger_now = {"Core 500 (C9)":(132,283,12), "Core i500 (I9)":(107,257,12), "Core Ultra 500 (U7)":(146,299,12),
              "Core Ultra 500 (U9)":(156,309,12), "Core Xeon 500 (X7)":(164,372,16), "Core Xeon 500 (X9)":(218,428,16)}
SIZE = {"Core Xeon 500 (X7)":12}   # decided cap: X7 is 12 GB, ledger used 16 GB
print("\nFamily idle totals mW (ledger 'now' with Kache line replaced), 40C / 85C")
for f,(n40,n85,ledgerGB) in ledger_now.items():
    GB = SIZE.get(f, ledgerGB)
    led = lambda T: ledgerGB*1024*SRAM_FRAC*sram(T)/1e3  # ledger counted hot tier only
    base = lambda T,o: (n40 if T==40 else n85) - led(T) + kache(GB,T,o)
    print(f"  {f:22s} Kache {GB:2d} GB | base {base(40,'base'):5.0f}/{base(85,'base'):5.0f} | rv {base(40,'rv'):5.0f}/{base(85,'rv'):5.0f} | keep {base(40,'keep'):5.0f}/{base(85,'keep'):5.0f} | keep+rv {base(40,'keeprv'):5.0f}/{base(85,'keeprv'):5.0f}")
