# REJECTED (Francis, Dec 18 11:03 UTC): all V2 proposals rejected for now; figures kept for history only. See V1-AUDIT.md.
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

# ZAM round 6 (PR 584): <=45 C base and stretch incl. scrub; ZAM round 7 (PR 621) s3.2: 85 C base and stretch incl. hot scrub (assumes 06E-M keeps its 10x margin at 85 C)
# family: ZAM mW at <=45 C / 85 C (ZAM round 3 s1.6); zs = stretch floor 0.81 mW/stack (ZAM round 4 s4; 85 C = r3 refresh + floor)
# 2DKR retained part 0.26 mW (2DKR round 13), Kache GB max, cut tiles, Killer count, I/O ports
fam = {
 "Core 500 (C9)":        dict(zam=(9.9, 11.8), zs=(1.7, 3.6), kache=12, cut=4, killer=1, ports=4, lpnpu=True),
 "Core i500 (I9)":       dict(zam=(0, 0), zs=(0, 0),  kache=12, cut=4, killer=1, ports=4, lpnpu=False),
 "Core Ultra 500 (U7)":  dict(zam=(19.8, 23.5), zs=(3.4, 7.2), kache=12, cut=7, killer=1, ports=4, lpnpu=True),
 "Core Ultra 500 (U9)":  dict(zam=(29.6, 33.4), zs=(5.0, 8.8), kache=12, cut=7, killer=1, ports=4, lpnpu=True),
 "Core Xeon 500 (X7)":   dict(zam=(30.1, 45.1), zs=(5.6, 20.5), kache=12, cut=9, killer=1, ports=4, lpnpu=True),
 "Core Xeon 500 (X9)":   dict(zam=(39.9, 55.1), zs=(7.3, 22.3), kache=16, cut=13, killer=2, ports=4, lpnpu=True),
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

# Round 3h: deep idle, folding in the tile rounds that pushed the radio, security and audio floors (all PROPOSED).
#   Killer S1 round 4 s2: chip 1 (Wi-Fi TWT + BLE + SONAR) ~0.7-1.5 mW (present 1.3, absent 0.5); chip 2 power-cut by HWTD.
#     SONAR <= 0.3 mW is inside the chip 1 figure (DSP pre-filter; LPNPU only on Doppler energy).
#   PSM round 4 s3: whole PSM in standby <= 0.5 mW (CSME domain up, reachable <= 200 us; vault in retention).
#   Klangkerne K23: idle ~0.2 mW.
#   ZAM: unchanged (stretch floor); ZAM round 8 M1 (IGZO access cell) shown as an option for 85 C.
M1_85 = {"Core 500 (C9)": 1.6, "Core Ultra 500 (U7)": 3.3, "Core Ultra 500 (U9)": 5.0, "Core Xeon 500 (X7)": 5.0, "Core Xeon 500 (X9)": 6.9}
def deep(f, T, killer_mW=1.5, zam_m1=None):
    d = stretch(f, T)
    d.update(PSM=0.5, Killer=killer_mW, SONAR=0.0, Audio=0.2)
    if zam_m1 is not None: d["ZAM"] = zam_m1
    return d
print("\nRound 3h deep idle (mW): 40 C / 85 C / 85 C with ZAM M1 / 40 C user absent (Killer 0.5)")
for n, f in fam.items():
    a = sum(deep(f, 40).values()); b = sum(deep(f, 85).values())
    c = sum(deep(f, 85, zam_m1=M1_85.get(n, f["zs"][1])).values()); e = sum(deep(f, 40, killer_mW=0.5).values())
    print(f"   {n:26s} {a:6.1f} {b:6.1f} {c:6.1f} {e:6.1f}")
for n in ("Core Ultra 500 (U7)", "Core Xeon 500 (X9)"):
    for T in (40, 85):
        print(f"{n} deep {T}C:", {k: round(v, 2) for k, v in deep(fam[n], T).items()})

# Round 3i: hot Xeon idle without ZAM M1 (PROPOSED). At 85 C the ZAM line is refresh on the idle footprint
# (Z6 4x bins + Z7 free-page skip; footprint 8 GB C / 16 GB U / 64 GB X, ZAM r5 s1.4) + periphery floor + scrub (ZAM r7 s3.2).
#  T1 temperature-tracked refresh: already in Z6 (retention bins re-set by temperature, RAIDR-class); no further credit taken.
#  T2 Cold Park compression: HWTD, above ~70 C and after break-even, compresses idle-cold pages in the ZAM base die
#     (R11 compress-then-encrypt engine). Ratio 2x (A; zram LZ4 class is 2-3x). Display, 2DKR and OS-hot pages excluded.
#  T3 Kache IGZO park: up to 8 GB of the compressed footprint moves into Kache's 06E IGZO tier (hold 8.39 nW/MB at 85 C),
#     where no refresh is needed for >10^3 s (imec 2T0C). Kache's own content is at its ladder step 2 (64 MB kept).
#  T4 (flagged, not default) Empty-stack cut: footprint consolidated into one stack; stacks holding no data drop their floor.
#     Francis: power-cutting memory is bad, so this is shown only as a bound.
REFRESH85 = {"Core 500 (C9)": (1.94, 8), "Core Ultra 500 (U7)": (3.88, 16), "Core Ultra 500 (U9)": (3.88, 16),
             "Core Xeon 500 (X7)": (15.5, 64), "Core Xeon 500 (X9)": (15.5, 64)}
STACKS = {"Core 500 (C9)": 2, "Core Ultra 500 (U7)": 1, "Core Ultra 500 (U9)": 2, "Core Xeon 500 (X7)": 4, "Core Xeon 500 (X9)": 8}
FLOOR_STACK = 0.81
def cold_park(n, ratio=2.0, park_GB=8.0):
    ref, fp = REFRESH85[n]
    phys = fp/ratio; parked = min(park_GB, phys); left = phys - parked
    return ref*left/fp, parked*1024*8.39e-6   # mW refresh left, mW IGZO hold
def breakeven_s(fp_GB, saved_mW, pj_bit=0.57, engine_pj_bit=0.1):
    bits = fp_GB*8e9
    return (2*bits*pj_bit + bits*engine_pj_bit)*1e-12 / (saved_mW*1e-3)
print("\nRound 3i, deep idle at 85 C without M1 (mW): today / T2+T3 Cold Park / + T4 bound | ZAM line | break-even")
for n in REFRESH85:
    f = fam[n]; base = sum(deep(f, 85).values()); z = f["zs"][1]
    ref, _ = REFRESH85[n]; left, hold = cold_park(n)
    z23 = z - ref + left + hold; t23 = base - z + z23
    t4 = t23 - (STACKS[n]-1)*FLOOR_STACK
    be = breakeven_s(REFRESH85[n][1], ref - left - hold)
    print(f"   {n:26s} {base:6.1f} {t23:6.1f} {t4:6.1f} | ZAM {z:5.1f} -> {z23:5.2f} | {be:5.0f} s")

# Round 3j: ZAM M1 (IGZO access cell, OCTRAM-style) ADOPTED by Francis (Dec 18 2026 card).
# ZAM round 8 s4: refresh becomes a guard-band term (~0.6 uW/GB); ZAM idle = floor + scrub, nearly flat with temperature.
# 85 C line = ZAM r8 table; 40 C line = ZAM PR 715 <=45 C figures.
# Cold Park (round 3i) saves under 0.05 mW once refresh is gone, so it is not used; it stays only as the fallback if the
# remaining gate (storage-capacitor leakage at 85-105 C) misses.
# ZAM PR 715 (IGZO cell figures): <=45 C line per family; X9 holds ~6.9 mW at 95-105 C.
M1_45 = {"Core 500 (C9)": 1.6, "Core Ultra 500 (U7)": 3.3, "Core Ultra 500 (U9)": 4.9, "Core Xeon 500 (X7)": 4.9, "Core Xeon 500 (X9)": 6.6}
def zam_m1(n, f, T):
    if n not in M1_85: return f["zs"][0 if T < 85 else 1]
    return M1_45[n] if T < 85 else M1_85[n]
def deep_m1(n, T, killer_mW=1.5):
    return deep(fam[n], T, killer_mW=killer_mW, zam_m1=zam_m1(n, fam[n], T))
DEEP_M1 = {n: (sum(deep_m1(n, 40).values()), sum(deep_m1(n, 85).values())) for n in fam}
print("\nRound 3j deep idle with ZAM M1 adopted (mW): 40 C / 85 C / 40 C user absent")
for n in fam:
    print(f"   {n:26s} {DEEP_M1[n][0]:6.1f} {DEEP_M1[n][1]:6.1f} {sum(deep_m1(n, 40, killer_mW=0.5).values()):6.1f}")

# Round 3k: V1 SKU-page audit (Dec 18, after Francis rejected the pitches). V1 facts, all 96 SKU pages:
#   Atom 500 / Atom Ultra 500: LPDDR6X ON-PACKAGE (soldered), no ZAM, no Kache Kore. A9 24-48 GB, P9 28-56 GB.
#   Core i500: DDR6 / LPDDR6X off-package, no ZAM, no LP Island, no LPNPU, no HNPU (GNA only); Kache 1-4 GB (V1).
# Error fixed: rounds 3-3j called Atom's LPDDR6X "device-side, on the board" and left it out of chip idle. V1 puts it
# on the package, so it is counted here. Anchor: Micron LPDDR5 IDD6 (ZAM round 4 s1): per GB, temperature-flat floor
# 0.31 mW; refresh 0.46 mW at 25 C, 0.92 at 45 C, 9.7 at 85 C (datasheet maximum). 40 C by doubling every 20 C.
# Commodity partial-array self-refresh (PASR) keeps refresh on the idle footprint only (8 GB, A); floor on every die.
LP_FLOOR = 0.31
def lp_refresh(T):
    return 9.7 if T >= 85 else 0.46*2**((T-25)/20)
def lpddr_mW(GB, T, footprint=8.0, pasr=True):
    return GB*LP_FLOOR + (min(footprint, GB) if pasr else GB)*lp_refresh(T)
LPDDR = {"Atom 500 (A9)": (24, "package"), "Atom Ultra 500 (P9 DX)": (28, "package"), "Core i500 (I9)": (32, "board")}
print("\nRound 3k, V1 audit: memory line (mW) 40 C PASR / 85 C PASR / 40 C full array, and chip+memory deep idle 40 / 85 C")
for n, (GB, where) in LPDDR.items():
    m40, m85, full = lpddr_mW(GB, 40), lpddr_mW(GB, 85), lpddr_mW(GB, 40, pasr=False)
    c40, c85 = DEEP_M1[n]
    print(f"   {n:26s} {GB} GB {where:7s} mem {m40:5.1f} / {m85:5.1f} / {full:5.1f} | chip {c40:4.1f}/{c85:4.1f} -> {c40+m40:5.1f} / {c85+m85:5.1f}")
# Like-for-like (coordinator, PR 723 audit): book the DRAM line on both sides. Chip without memory + memory line.
print("\nRound 3k like-for-like deep idle (mW): chip w/o memory | memory (where) | total, at 40 C and 85 C")
LFL = {}
for n, f in fam.items():
    row = []
    for T in (40, 85):
        tot = DEEP_M1[n][0 if T < 85 else 1]; z = zam_m1(n, f, T) if f["zs"][0] else 0.0
        if n in LPDDR: m = lpddr_mW(LPDDR[n][0], T); where = "LPDDR6X " + LPDDR[n][1]
        else: m = z; where = "ZAM"
        row.append((tot - z, m, tot - z + m, where))
    LFL[n] = row
    (a, b, c, w), (d, e, g, _) = row
    print(f"   {n:26s} 40C {a:5.1f} + {b:5.1f} = {c:5.1f} | 85C {d:5.1f} + {e:5.1f} = {g:5.1f}  [{w}]")

# Round 3l: V1 FAMILY PAGES win over the generated SKU pages (Francis, Dec 18: "SKU pages were generated, so some of
# them didn't follow the intended thing. Follow the family page."). Family/hub facts used here:
#   Atom 500: LPDDR6X 8-24 GB; Atom Ultra 500: LPDDR6X 12-28 GB (hub). Placement not stated: package-on-package kept (A).
#   Core i500: "Conventional DDR6 - no Z-Angle Memory" (family page). Not LPDDR6X, so its memory line is re-booked.
#   Kache on Core 500 / i500 is not on the family pages but is Francis's own card (Dec 17: 2-12 GB / 4-12 GB): kept.
# DDR6 has no public datasheet; DDR5 is the anchor.
#   85 C bound: Micron 16Gb DDR5 die rev D datasheet (Rev F 04/2024), self-refresh 0-85 C maxima, x8:
#     IDD6N 112 mA x 1.1 V + IPP6N 15 mA x 1.8 V + IDDQ6N 50 mA x 1.1 V = 205 mW per 2 GB die = 102 mW/GB.
#   40 C typical: measured DDR5 SO-DIMM suspend deltas (Framework community, s2idle): 8 GB stick 46 mW, 48 GB 449 mW,
#     32 GB ~90 mW -> 3-9 mW/GB, battery-side. Central 6 mW/GB (A). No partial-array credit taken.
DDR_40, DDR_40_BAND, DDR_85 = 6.0, (3.0, 9.0), (1.1*112 + 1.8*15 + 1.1*50)/2
I500_GB = 32   # laptop working capacity (A); the family page gives none
print(f"\nRound 3l (family pages win): Core i500 DDR6 line, {I500_GB} GB: 40 C {DDR_40*I500_GB:.0f} mW "
      f"(band {DDR_40_BAND[0]*I500_GB:.0f}-{DDR_40_BAND[1]*I500_GB:.0f}), 85 C datasheet bound {DDR_85*I500_GB/1000:.2f} W ({DDR_85:.0f} mW/GB)")
LFL_3L = dict(LFL)
n = "Core i500 (I9)"
c40, c85 = DEEP_M1[n]
LFL_3L[n] = [(c40, DDR_40*I500_GB, c40 + DDR_40*I500_GB, "DDR6 board"), (c85, DDR_85*I500_GB, c85 + DDR_85*I500_GB, "DDR6 board")]
print("Round 3l like-for-like deep idle (mW): chip w/o memory + memory = total, 40 C | 85 C")
for n, ((a, b, c, w), (d, e, g, _)) in LFL_3L.items():
    print(f"   {n:26s} 40C {a:5.1f} + {b:6.1f} = {c:6.1f} | 85C {d:5.1f} + {e:7.1f} = {g:7.1f}  [{w}]")

# Round 3m: Core i500 carries NO GNA (V1 family pages, confirmed by the GNA thread, Dec 18). The 0.1 mW GNA line is
# removed from i500. New always-on home (DEFAULTS row 17, proposed): an always-on microcontroller on the IO tile hosts
# the sensor hub (sensors already land on the IO tile over I3C / SPI, IO notes option B); the SONAR check runs DSP-only
# on the Killer S1 pre-filter (already inside its 0.5-1.5 mW chip-1 figure); a confirmed event wakes a Compute Tile core
# through the HWTD root director. IO-tile MCU in retention with a slow sensor poll: 0.05 mW (A, small-MCU class).
IO_MCU = 0.05  # V1 audit (Dec 18): i500 always-on home is V1 SmartSound/Wake-on-Voice on 14A-E (hub L116); 0.05 mW kept as placeholder, no V1 figure
i5 = fam["Core i500 (I9)"]
def deep_i500(T, killer_mW=1.5):
    d = deep(i5, T, killer_mW=killer_mW); d["GNA"] = 0.0; d["IOMCU"] = IO_MCU; return d
c40, c85 = sum(deep_i500(40).values()), sum(deep_i500(85).values())
print(f"\nRound 3m: Core i500 without GNA, IO-tile MCU sensor hub: chip w/o memory {c40:.2f} / {c85:.2f} mW (40 / 85 C); "
      f"with 32 GB DDR6 {c40 + DDR_40*I500_GB:.0f} mW / {(c85 + DDR_85*I500_GB)/1000:.2f} W")
