"""Eventide family idle ledger, round 3 (PROPOSED). Prints every number in IDLE-LEDGER.md.
All inputs are tile-doc figures (source noted) or labelled ASSUMPTIONS."""
import math

# SRAM retention per MB, scaled from Druid round 3: 16 MB L2 = 0.01 mW @25 C, 0.7 mW @85 C
P25, P85 = 0.01e3/16, 0.7e3/16            # uW per MB
k = math.log(P85/P25)/60                   # exponential fit between the two points
def sram_uW_per_MB(T): return P25*math.exp(k*(T-25))
dbl = math.log(2)/k                        # degrees C per doubling

print(f"SRAM retention uW/MB: 25C {sram_uW_per_MB(25):.2f}, 40C {sram_uW_per_MB(40):.2f}, 85C {sram_uW_per_MB(85):.1f}; doubles every {dbl:.1f} C")

# Restore energies per MB (8.39e6 bits)
bits = 8*2**20
for name, pj in [("ZAM decided 1.2 pJ/bit", 1.2), ("ZAM rated 0.57 pJ/bit", 0.57), ("Kache IGZO tier 0.4 pJ/bit (coordinator Kache figure)", 0.4)]:
    E = bits*pj*1e-12*1e6  # uJ per MB
    be = {T: E/sram_uW_per_MB(T) for T in (25, 40, 85)}
    print(f"{name}: {E:.1f} uJ/MB; break-even vs retention 25C {be[25]:.1f} s, 40C {be[40]:.2f} s, 85C {be[85]*1e3:.0f} ms")
# IGZO hold (ASSUMPTION: 10 fJ/bit per refresh; retention 1e3 s at 25 C, 10 s at 85 C)
for T, tret in [(25, 1e3), (85, 10)]:
    print(f"IGZO hold {T}C: {bits*10e-15/tret*1e9:.2f} nW/MB")
print(f"Restore time per MB at 1 TB/s: {2**20/1e12*1e6:.2f} us")

SRAM_FRAC = 1/3.5   # ASSUMPTION: SRAM hot tier = 1/3.5 of Kache (gain-cell stack 3-4x all-SRAM)
def kache_mW(GB, T, keep_MB=None):
    MB = GB*1024*SRAM_FRAC if keep_MB is None else keep_MB
    return MB*sram_uW_per_MB(T)/1e3

# ZAM round 6 (PR 584): <=45 C base floor and stretch incl. 24 h patrol scrub; 85 C kept from r3/r4 (conservative) + hot scrub 0.35 mW on X9, pro rata by stack
# family: ZAM mW at <=45 C / 85 C (ZAM round 3 s1.6); zs = stretch floor 0.81 mW/stack (ZAM round 4 s4; 85 C = r3 refresh + floor)
# 2DKR retained part 0.26 mW (2DKR round 13), Kache GB max, cut tiles, Killer count, I/O ports
fam = {
 "Core 500 (C9)":        dict(zam=(9.9, 11.3), zs=(1.7, 1.3+1.62+0.09), kache=12, cut=4, killer=1, ports=4, lpnpu=True),
 "Core i500 (I9)":       dict(zam=(0, 0), zs=(0, 0),  kache=12, cut=4, killer=1, ports=4, lpnpu=False),
 "Core Ultra 500 (U7)":  dict(zam=(19.8, 22.5), zs=(3.4, 2.5+3.24+0.18), kache=12, cut=7, killer=1, ports=4, lpnpu=True),
 "Core Ultra 500 (U9)":  dict(zam=(29.6, 32.5), zs=(5.0, 2.5+4.86+0.26), kache=12, cut=7, killer=1, ports=4, lpnpu=True),
 "Core Xeon 500 (X7)":   dict(zam=(30.1, 40.1), zs=(5.6, 10.1+4.86+0.26), kache=12, cut=9, killer=1, ports=4, lpnpu=True),
 "Core Xeon 500 (X9)":   dict(zam=(39.9, 50.1), zs=(7.3, 10.1+6.48+0.35), kache=16, cut=13, killer=2, ports=4, lpnpu=True),
 "Atom 500 (A9)":        dict(zam=(0, 0), zs=(0, 0),  kache=0,  cut=4, killer=1, ports=1, lpnpu=True),
 "Atom Ultra 500 (P9 DX)": dict(zam=(0, 0), zs=(0, 0), kache=0, cut=5, killer=2, ports=1, lpnpu=True),
}

# Kache hot-tier idle per family, Kache RETENTION round 2 (PR 580, 04A-cell rate), mW at (40 C, 85 C)
KACHE_R2 = {12: dict(today=(8.8, 357), A=(0.22, 13), AB=(0.01, 0.34)),
            16: dict(today=(12, 476), A=(0.29, 18), AB=(0.01, 0.38))}
def kache_r2(GB, state, T):
    if not GB: return 0.0
    return KACHE_R2[GB][state][0 if T < 85 else 1]
KACHE_STRETCH_STATE = "AB"   # ladder step 2 (after break-even: ~108 s at 40 C, ~1.8 s at 85 C); step 1 = "A"
RET_A = 19       # Kache RETENTION.md option A: 0.30 V rail + reverse back gate, about 19x lower
# LPNPU Sentinel 22 uW typical / 60 uW hot; SONAR compute 0.3 uW, the S1 front end (<=5 mW) is the real cost (lpnpu/SENTINEL.md)
HWTD_ROOT = 0.23  # Thread Director round 4 (PR 575): 0.08-0.23 mW at 40 C, 0.11-0.26 mW at 85 C; top end used
def now(f, T):
    d = dict(PSM=15, Killer=25*f["killer"], IO=10*f["ports"],
             LPNPU=(0.022 if T < 85 else 0.06) if f["lpnpu"] else 0, SONAR=5.0003*f["killer"] if f["lpnpu"] else 5,
             GNA=1, Audio=1.8, KR2D=0.26, Display=0.5, HWTD=HWTD_ROOT if T < 85 else 0.26,
             CutTiles=(1.7 if T >= 85 else 1.0)*f["cut"],
             Kache=kache_r2(f["kache"], "today", T), ZAM=f["zam"][0 if T < 85 else 1])
    return d
def stretch(f, T):
    d = dict(PSM=6, Killer=8*f["killer"], IO=1,
             LPNPU=(0.022 if T < 85 else 0.06) if f["lpnpu"] else 0, SONAR=4*f["killer"] if f["lpnpu"] else 1,
             GNA=0.1, Audio=1.8, KR2D=0.26, Display=0.01, HWTD=HWTD_ROOT if T < 85 else 0.26,
             CutTiles=0.2*f["cut"],
             Kache=kache_r2(f["kache"], KACHE_STRETCH_STATE, T), ZAM=f["zs"][0 if T < 85 else 1])
    return d
print()
print(f"{'family':26s} {'now40':>7s} {'now85':>7s} {'str40':>7s} {'str85':>7s}  (mW)")
for n, f in fam.items():
    a, b, c, e = (sum(g(f, T).values()) for g, T in ((now, 40), (now, 85), (stretch, 40), (stretch, 85)))
    print(f"{n:26s} {a:7.1f} {b:7.1f} {c:7.1f} {e:7.1f}")
print()
print("Kache hot-tier retention, full hot tier (mW): ", {g: (round(kache_mW(g, 40), 1), round(kache_mW(g, 85), 1)) for g in (2, 4, 8, 12, 16)})
print("Kache kept set 64 MB (mW): 40C %.2f 85C %.2f" % (kache_mW(0, 40, 64), kache_mW(0, 85, 64)))
print("U7 now40 breakdown:", {k: round(v, 2) for k, v in now(fam['Core Ultra 500 (U7)'], 40).items()})
print("U7 str40 breakdown:", {k: round(v, 2) for k, v in stretch(fam['Core Ultra 500 (U7)'], 40).items()})
print("X9 str40 breakdown:", {k: round(v, 2) for k, v in stretch(fam['Core Xeon 500 (X9)'], 40).items()})

print()
HR = (0.11, 0.26)
for n, f in fam.items():
    lo = sum(stretch(f, 85).values()) - 0.26 + HR[0]; hi = lo - HR[0] + HR[1]
    print(f"{n:26s} stretch85 with HWTD root 0.11-0.26 mW: {lo:6.1f}-{hi:6.1f} mW")

print()
x9 = fam["Core Xeon 500 (X9)"]
for st in ("AB", "A"):
    KACHE_STRETCH_STATE = st
    d = stretch(x9, 85)
    print(f"X9 stretch 85C, Kache {st}: total {sum(d.values()):.2f} mW;", {k: round(v, 2) for k, v in d.items()})
KACHE_STRETCH_STATE = "AB"
