"""MFX V2 (per-tile): every figure in MFX-V2.md. Decode lanes on 06E (Francis, Dec 18).

Run: python3 mfx_v2_calc.py   (no dependencies)
Tags in the doc: [V1] page value, [R] repo V2 figure, [S] sourced, [C] computed here, [A] assumption.
"""
import json

# ---- inputs -------------------------------------------------------------
V1_W = {"H.264": (3840, 2160, 60, 0.6), "VP9": (3840, 2160, 60, 0.7),
        "H.265": (7680, 4320, 60, 0.8), "AV1": (7680, 4320, 120, 1.0),
        "AV2": (7680, 4320, 120, 1.2)}                       # [V1] MFX codec table
V14 = 0.70                    # [R] 14A-E nominal (ELECTRICAL §1, range 0.65-0.75 V)
ION14 = 855                   # [R] 14A-E NMOS uA/um at 0.70 V
LANE14 = 0.5                  # [R] Gpx/s per V1-design lane (MX-4: 8 x 0.5)
def ion06(v, inversa=1.0):    # [R] 06E ELECTRICAL §4: 220*((V-0.12)/0.88)^1.3, Inversa gain excluded
    return 220 * ((v - 0.12) * inversa / 0.88) ** 1.3
INV = 1 / (1 - 0.25)          # [R/A] 06E ELECTRICAL §2: Cd/|Cfe| = 0.25 -> 1.33x internal gate gain
LOGIC = {"N3B": 13.0, "14A-E": 16.0, "06E": 60.0}            # [R] tiles_x9.json nodes
SRAM = {"14A-E": 4.4, "06E": 9.2}; SRAM22 = 1.08             # [R] mm2/MB at 22 nm (CACTI 7)
V1_DECODE_MM2_N3B, V1_SRAM_MB = 20.0, 4                       # [R] tiles_x9.json mfx parts
M2_NJ = 0.12                  # [S] Samsung ISSCC 2021 4.8, 0.12 nJ/px 8K30 AV1, 5 nm
RUNGS = (0.20, 0.25, 0.30, 0.45)  # [R] 06E Vmin Ladder 0.20/0.25/0.30 + 0.45 V top of normal rail
TOP = 0.45

def gpx(w, h, f): return w * h * f / 1e9
def e_scale(v): return (v / V14) ** 2                         # E ~ C V^2, equal C (conservative)
def lane(v, inv=1.0): return LANE14 * (ion06(v, inv) / v) / (ION14 / V14)   # Gpx/s per 06E lane
lane_mm2_14 = V1_DECODE_MM2_N3B / 8 * LOGIC["N3B"] / LOGIC["14A-E"]
lane_mm2_06 = V1_DECODE_MM2_N3B / 8 * LOGIC["N3B"] / LOGIC["06E"]
NJ1 = {c: p / gpx(w, h, f) for c, (w, h, f, p) in V1_W.items()}

def out(*a): print(*a)

out("== 1. V1 energy per pixel (MX-1) ==")
for c, e in NJ1.items(): out(f"  {c:6s} {e:.3f} nJ/px")

out("\n== 2. 06E lane per rung (repo Ion model; Inversa gain as upside) ==")
for v in RUNGS:
    out(f"  {v:.2f} V: lane {lane(v)*1e3:5.1f} Mpx/s (Inversa {lane(v,INV)*1e3:5.1f}), "
        f"energy x{e_scale(v):.3f}, AV1 {NJ1['AV1']*e_scale(v):.4f} nJ/px, M2 {M2_NJ*e_scale(v):.4f} nJ/px")

out("\n== 3. Lane array sized for V1's top tier (AV1/AV2 8K120) at the 0.45 V top rung ==")
r8k120 = gpx(7680, 4320, 120)
import math
n = math.ceil(r8k120 / lane(TOP)); ni = math.ceil(r8k120 / lane(TOP, INV))
v1_area = 8 * lane_mm2_14
out(f"  8K120 = {r8k120:.3f} Gpx/s; lanes {n} (Inversa {ni}); lane {lane_mm2_06:.3f} mm2 on 06E vs {lane_mm2_14:.3f} on 14A-E")
out(f"  array {n*lane_mm2_06:.1f} mm2 (Inversa {ni*lane_mm2_06:.1f}) vs V1 8-lane decode {v1_area:.1f} mm2 on 14A-E "
    f"-> x{n*lane_mm2_06/v1_area:.2f} (x{ni*lane_mm2_06/v1_area:.2f})")
s14, s06 = V1_SRAM_MB * SRAM22 / SRAM["14A-E"], V1_SRAM_MB * SRAM22 / SRAM["06E"]
out(f"  4 MB line/ref buffer: {s14:.2f} mm2 on 14A-E -> {s06:.2f} mm2 on 06E (0.45 V large-array rail)")
N = n
keepV1 = math.floor(v1_area / lane_mm2_06)
out(f"  same area as V1 ({v1_area:.1f} mm2) = {keepV1} lanes = {keepV1*lane(TOP):.2f} Gpx/s at 0.45 V (8K60 = {gpx(7680,4320,60):.2f})")

out("\n== 4. Operating points: lowest rung whose lane count fits in the array ==")
CASES = {"360p30 x49 gallery": 49 * gpx(640, 360, 30), "1080p30 call": gpx(1920, 1080, 30),
         "4x1080p60 + 4K60 (MX-3)": 4 * gpx(1920, 1080, 60) + gpx(3840, 2160, 60),
         "4K60": gpx(3840, 2160, 60), "4K120": gpx(3840, 2160, 120),
         "8K60": gpx(7680, 4320, 60), "8K120": r8k120}
def point(g, nj, lanes=N):
    for v in RUNGS:
        k = math.ceil(g / lane(v))
        if k <= lanes: return v, k, g * nj * e_scale(v) * 1e3
    return None
rows = {}
for name, g in CASES.items():
    a = point(g, NJ1["AV1"]); b = point(g, M2_NJ)
    v1 = g * NJ1["AV1"] * 1e3
    rows[name] = (g, v1, a, b)
    out(f"  {name:26s} {g:.3f} Gpx/s | V1 rate {v1:7.1f} mW | 06E {a[0]:.2f} V {a[1]:3d} lanes {a[2]:6.1f} mW"
        f" | 06E+M2 {b[2]:6.1f} mW")
out("  every rung for 4K60 AV1 (V1-basis / M2):")
for v in RUNGS:
    g = CASES["4K60"]
    out(f"    {v:.2f} V {math.ceil(g/lane(v)):3d} lanes  {g*NJ1['AV1']*e_scale(v)*1e3:5.1f} / {g*M2_NJ*e_scale(v)*1e3:5.1f} mW")

out("\n== 5. Peak rows of the V1 codec table on 06E at 0.45 V (V1 basis / M2 basis for AV1) ==")
for c, (w, h, f, p) in V1_W.items():
    g = gpx(w, h, f); v, k, mw = point(g, NJ1[c])
    out(f"  {c:6s} {w}x{h}@{f}: V1 {p:.2f} W -> {mw/1e3:.3f} W at {v:.2f} V on {k} lanes")

out("\n== 6. AV2 at AV1 energy per pixel (MX-2) on 06E ==")
ratio = NJ1["AV1"] / NJ1["AV2"]; vpar = TOP * math.sqrt(ratio)
k = math.ceil(r8k120 / lane(vpar))
out(f"  needs V x{math.sqrt(ratio):.3f}: {vpar:.3f} V; lanes {k} (+{k-N} over the {N}-lane array), "
    f"{r8k120*NJ1['AV2']*e_scale(vpar):.3f} W vs {r8k120*NJ1['AV2']*e_scale(TOP):.3f} W at 0.45 V")
out(f"  at 4K60 and below the array has spare lanes, so AV2 runs on a lower rung anyway: "
    f"4K60 AV2 {point(CASES['4K60'], NJ1['AV2'])[2]:.1f} mW")

out("\n== 7. Reach tier (MX-9): 16K60 / 8K240 = 7.96 Gpx/s at 0.45 V ==")
g = 2 * r8k120; k = math.ceil(g / lane(TOP)); ki = math.ceil(g / lane(TOP, INV))
out(f"  lanes {k} (Inversa {ki}); array {k*lane_mm2_06:.1f} mm2 ({ki*lane_mm2_06:.1f}); "
    f"AV1 {g*NJ1['AV1']*e_scale(TOP):.3f} W, M2 {g*M2_NJ*e_scale(TOP):.3f} W vs V1 8K120 1.0 W")

out("\n== 8. Families ledger effect (round 4h figures; draw = loads / 0.9) ==")
base_vid, base_call = 93.0, 11.7     # [R] ACTIVE-LEDGER 2a: MFX 4K60 (M1) and 1080p30 call line
for tag, nj in (("06E V1-basis", NJ1["AV1"]), ("06E + M2", M2_NJ)):
    dv = base_vid - point(CASES["4K60"], nj)[2]; dc = base_call - point(CASES["1080p30 call"], nj)[2]
    res = []
    for use, hrs, d in (("4K video", (109, 126, 154, 178), dv), ("call", (88, 101, 124, 142), dc)):
        s = [f"{h}->{wh/(wh/h - d/0.9/1000):.0f} h" for h, wh in zip(hrs, (70, 70, 99, 99))]
        res.append(f"{use} (-{d:.1f} mW): " + ", ".join(s))
    out(f"  {tag}: " + " | ".join(res) + "   [16/70, 14/70, 16/99, 14/99]")

out("\n== 9. Battery line (MX-6), V1 comparison basis ==")
for P in (2, 3, 5, 8):
    out(f"  platform {P} W: V1 saving 0.65 W -> +{(P/(P-0.65)-1)*100:.0f}%")

out("\n== 10. Decode-skip damage hints (D-hint): pixels the panel need not rewrite ==")
for share in (0.3, 0.6, 0.9):
    out(f"  {share:.0%} of 4K60 blocks skip (zero residual, zero motion): panel writes x{1-share:.1f}, "
        f"Display drive at 373 uJ/frame -> {373*(1-share)*60/1000:.1f} mW (from {373*60/1000:.1f})")

out("\n== 11. MFX cores = 8-lane clusters; family arrays ==")
for fam, cores in (("Laptop families (9 cores)", 9), ("Atom Ultra 500 (4 cores)", 4), ("Atom 500 (2 cores, V1)", 2)):
    L = cores * 8
    top = L * lane(TOP)
    p4k = point(CASES["4K60"], NJ1["AV1"], L); p4m = point(CASES["4K60"], M2_NJ, L)
    out(f"  {fam}: {L} lanes, {L*lane_mm2_06:.1f} mm2, top {top:.2f} Gpx/s at 0.45 V; "
        f"4K60 AV1 {p4k[2]:.1f} mW at {p4k[0]:.2f} V (M2 {p4m[2]:.1f})")

out("\n== 12. Reference reads per family memory (V1: Atom/Atom Ultra LPDDR6X, no ZAM, no Kache; i500 DDR6 + Kache; others ZAM + Kache) ==")
REF_GBs = {"4K60": 3.0, "1080p30": 3.0 / 8}      # [R/A] ROUND5: refs read at 2x frame, 3 B/px, after the 4 MB on-tile cache
PJ = {"ZAM": 1.2, "Kache": 0.4, "LPDDR6X": 3.0}   # [R] ledger ZAM 1.2, 2DKR Kache 0.4; [A] LPDDR6X 3.0 (~4 pJ/bit LPDDR5X class, -25% per SK hynix/Synopsys)
COMP = 1 - 0.40                                    # [A] lossless reference compression -40% (AFBC class)
for case, gbs in REF_GBs.items():
    gb = gbs * 8
    out(f"  {case}: raw {gb:.1f} Gb/s | ZAM {gb*PJ['ZAM']:.1f} mW | Kache+comp {gb*COMP*PJ['Kache']:.1f} mW | "
        f"LPDDR6X raw {gb*PJ['LPDDR6X']:.1f} mW | LPDDR6X+comp {gb*COMP*PJ['LPDDR6X']:.1f} mW")
frame = 1920 * 1080 * 1.5 * 10 / 8 / 1e6           # MB, 10-bit 4:2:0
slots = 8                                          # AV1/AV2 reference slots (7 refs + current)
mb = frame * COMP * slots; mm2 = mb * SRAM22 / SRAM["06E"]
out(f"  Ref-Resident 1080p (Atom): frame {frame:.2f} MB, x{COMP} compressed x {slots} slots = {mb:.1f} MB "
    f"-> {mm2:.2f} mm2 of 06E signature-cell SRAM; reference reads from LPDDR6X at 1080p: 0 mW (spill only)")
mb14 = 1440*2560*1.5*10/8/1e6*COMP*slots
out(f"  1440p would need {mb14:.1f} MB = {mb14*SRAM22/SRAM['06E']:.2f} mm2")
