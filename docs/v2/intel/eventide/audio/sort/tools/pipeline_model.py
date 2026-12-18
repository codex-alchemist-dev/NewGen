"""Sonoral V2 round 2 model: whole-SoRT power, energy per ray-path, latency, memory.

Every constant is an estimate for Intel 04A unless marked V1 or SoRT. Ranges are
(low, mid, high). Traversal energy per step comes from the SoRT thread's
energy_model.py case E (PR 476): 26 pJ mid, 23.4 / 29.2 pJ at 0.1 / 1.0 pJ/bit bLLC.
Run: python3 pipeline_model.py   (moved from audio/tools/sonoral_model.py on Dec 18; SoRT owns hardware figures)
"""

BLOCK = 128 / 48000            # s, V1 default audio block (2.67 ms)
SHORT = 64 / 48000             # s, opt-in short block (SoRT S8)
C_SOUND = 343.0                # m/s

# V1 reference scene (Sonoral "Deep Benchmarks")
SOURCES, RAYS, BOUNCES = 64, 32, 3
PATHS_REF = SOURCES * RAYS * BOUNCES          # 6,144
STEPS_PER_PATH = 42                            # V1-derived: 96M x 2.67 ms / 6,144
V1_POWER = {"CPU software": 1840, "GPU compute": 1120, "GPU RTU-shared": 640, "SoRT V1": 118}  # mW, V1

# Per-op energies, 04A (estimate): (low, mid, high)
STEP_PJ = (23.4, 26.0, 29.2)                   # SoRT case E, traversal + node fetch
MAC_PJ = (0.05, 0.10, 0.25)                    # FP16-class multiply-add
SRAM_PJ_BIT = (0.02, 0.03, 0.05)               # local SRAM
OVERHEAD = (0.20, 0.30, 0.50)                  # clock tree, control, pipeline regs, share of dynamic
LEAK_MW_MM2 = (5.0, 10.0, 20.0)                # awake logic at 0.25-0.35 V, dual-Vt
CORES_PER_DIE = 32                             # SoRT S4
CORE_MM2 = 7.2 * 0.6 / CORES_PER_DIE           # ~60% of die is core logic (estimate)
DIE_PEAK_MW = 346                              # SoRT round 2 section 5
GSTEPS_PER_DIE = 8.23e9                        # SoRT case E

def per_path_pj(i, hoa_order=3):
    mac, sram = MAC_PJ[i], SRAM_PJ_BIT[i]
    segs = BOUNCES + 1
    distance = segs * (64 * sram + 8 * mac)               # 2 ROM reads + 8-band multiply
    material = BOUNCES * (128 * sram + 8 * mac)           # 16 B LUT read + 8 multiplies
    doppler = 20 * mac                                    # one divide, ~20 MAC-equivalents
    sh = (hoa_order + 1) ** 2
    directivity = 16 * 8 * mac                            # 3rd-order SH directivity, 8 bands
    hoa = sh * 8 * mac                                    # HOA encode, 8 bands
    ira = 2 * 160 * sram + 8 * mac                        # 20 B tap read-modify-write + decay
    resolvers = distance + material + doppler + directivity + hoa
    trav = STEPS_PER_PATH * STEP_PJ[i]
    return trav, resolvers, ira

def du_pj(i):           # one UTD evaluation, 8 bands x ~40 FLOP + edge fetch
    return 320 * MAC_PJ[i] + 160 * SRAM_PJ_BIT[i]

def bdu_pj(i):          # one ear fork: Woodworth ITD + head-shadow ILD, ~100 ops
    return 100 * MAC_PJ[i]

def reference_scene(i):
    trav, res, ira = per_path_pj(i)
    dyn = PATHS_REF * (trav + res + ira)
    du_evals = 2.4e6 * BLOCK                               # V1 DU rate per block
    dyn += du_evals * du_pj(i)
    forks = SOURCES * 7                                    # direct + 6 first-order, <= V1's 512
    dyn += forks * bdu_pj(i)
    dyn_mw = dyn * 1e-12 / BLOCK * 1e3
    dyn_mw *= 1 + OVERHEAD[i]
    cores = 1                                              # 258k steps fit one core's 257M steps/s
    leak = cores * CORE_MM2 * LEAK_MW_MM2[i] + 0.2 + 0.5   # + S5 banks for one room + shared IRA/control
    return dyn_mw, leak, dyn_mw + leak

def max_paths_per_die(i):
    trav, res, ira = per_path_pj(i)
    leak = CORES_PER_DIE * CORE_MM2 * LEAK_MW_MM2[i] + 2.5 + 0.5
    budget = DIE_PEAK_MW - leak
    per_path = (trav + res + ira) * (1 + OVERHEAD[i])
    return budget * 1e-3 * BLOCK / (per_path * 1e-12), leak

print("== Reference scene (64 x 32 x 3, 48 kHz, 128-sample block), whole SoRT ==")
for i, name in enumerate(["low", "mid", "high"]):
    d, l, t = reference_scene(i)
    print(f"  {name:4s}: dynamic {d:6.2f} mW + leakage {l:5.2f} mW = {t:6.2f} mW   (V1: 118 mW, {118/t:5.1f}x lower)")

print("\n== Energy per ray-path, reference scene ==")
for k, p in V1_POWER.items():
    print(f"  {k:15s}: {p*1e-3*BLOCK/PATHS_REF*1e9:8.1f} nJ/path")
for i, name in enumerate(["low", "mid", "high"]):
    t = reference_scene(i)[2]
    print(f"  SoRT V2 {name:4s}  : {t*1e-3*BLOCK/PATHS_REF*1e9:8.2f} nJ/path")

print("\n== Per ray-path breakdown (mid, pJ) ==")
trav, res, ira = per_path_pj(1)
print(f"  traversal {trav:.0f} + resolvers {res:.1f} + IRA {ira:.1f} = {trav+res+ira:.0f}")
trav7, res7, _ = per_path_pj(1, hoa_order=7)
print(f"  HOA 7th order adds {res7-res:.1f} pJ/path ({(res7-res)/(trav+res+ira)*100:.1f}% of path energy)")

print("\n== Cross-check: ray-paths per block per die at 346 mW (SoRT case E says 522,466) ==")
for i, name in enumerate(["low", "mid", "high"]):
    n, l = max_paths_per_die(i)
    print(f"  {name:4s}: {n:9,.0f} paths/block (leakage {l:.1f} mW)")

print("\n== Reference scene timing ==")
steps = PATHS_REF * STEPS_PER_PATH
print(f"  steps/block {steps:,}; one core (case E /32) {steps/(GSTEPS_PER_DIE/32)*1e3:.2f} ms of {BLOCK*1e3:.2f} ms; all 32 cores {steps/GSTEPS_PER_DIE*1e6:.0f} us")

print("\n== Effective ray-paths in every IR (V1 IRA 8-frame history) ==")
for tier, dies in [("Core 500", 1), ("A/P/I/U", 2), ("Xeon/X9", 4)]:
    print(f"  {tier:9s}: V1 {6144*dies*8:>9,}   V2 {522466*dies*8:>12,}")

print("\n== Motion-to-ear latency (V1 raw 2.9 ms, V1 full RT 6.4 ms) ==")
raw, v1 = 2.9, 6.4
extra = v1 - raw - BLOCK * 1e3                       # V1 commit + handoff share (inferred)
print(f"  V1 RT increment: block {BLOCK*1e3:.2f} + other {extra:.2f} ms")
print(f"  V2 default (deadline clocking):        {raw + BLOCK*1e3 + extra:.2f} ms (unchanged)")
print(f"  V2 short block (64 smp):               {raw + SHORT*1e3 + extra:.2f} ms")
race = steps / GSTEPS_PER_DIE * 1e3
print(f"  V2 Race + 64-smp pickup, worst / mean: {raw + race + SHORT*1e3 + 0.1:.2f} / {raw + race + SHORT*1e3/2 + 0.1:.2f} ms")
print(f"  V2 head rotation via Acoustic Timewarp: {raw + 0.1:.2f} ms (re-evaluate ITD/ILD + HOA rotation at handoff)")

print("\n== Delay-tap and Doppler resolution ==")
frac = 64
dt = 1 / 48000 / frac
print(f"  1/{frac} sample = {dt*1e6:.3f} us = {dt*C_SOUND*1e3:.3f} mm of path")
v = dt * C_SOUND / BLOCK
print(f"  smallest velocity resolved per block: {v*100:.2f} cm/s; Doppler ratio {v/C_SOUND:.1e} = {1200*v/C_SOUND/0.6931*0.6931/0.6931:.2f} cents (approx)")

print("\n== IRA reach and memory ==")
taps = 8192
print(f"  {taps} taps = {taps/48:.0f} ms at 48 kHz; mixing-time rule t_mix ~ sqrt(V) ms covers V <= {(taps/48)**2:,.0f} m^3")
rec = 4 + 8 * 2
print(f"  sparse tap record {rec} B -> {taps*rec/1024:.0f} KB per listener; 4 listener slots {4*taps*rec/1024:.0f} KB per die")

print("\n== Woodworth ITD at 90 deg, a = 0.0875 m ==")
import math
print(f"  {0.0875/C_SOUND*(math.pi/2+1)*1e6:.0f} us")

print("\n== Diffraction need vs spec ==")
need = 1024 * 64 * 3 / BLOCK
print(f"  1,024 sources x 64 diffracted paths x 3 edges per block = {need/1e6:.1f} M evals/s; spec 32 DU x 8 M/s = 256 M/s ({256e6/need:.1f}x margin)")
print(f"  power at full DU rate (mid): {256e6*du_pj(1)*1e-12*1e3:.1f} mW")

# ---------------- Round 3 additions ----------------
print("\n== R3: itemised reference-scene power, SoRT (mid) ==")
i = 1
trav, res, ira = per_path_pj(i)
blk = lambda pj: pj * 1e-12 / BLOCK * 1e3            # pJ per block -> mW
items = {
    "traversal + node fetch (case E, S5/L0 hits inside)": PATHS_REF * trav,
    "resolvers (distance, material, Doppler, directivity, HOA3)": PATHS_REF * res,
    "IRA tap accumulate": PATHS_REF * ira,
    "DU (V1 rate, 6,400 evals)": 2.4e6 * BLOCK * du_pj(i),
    "BDU forks (448)": SOURCES * 7 * bdu_pj(i),
}
dyn = sum(items.values())
for k, v in items.items():
    print(f"  {k:58s} {blk(v):6.3f} mW")
print(f"  {'clock tree + control (30%)':58s} {blk(dyn)*OVERHEAD[i]:6.3f} mW")
print(f"  {'leakage (1 core, S5 banks for one room, shared)':58s} {reference_scene(i)[1]:6.3f} mW")
print(f"  {'TOTAL':58s} {reference_scene(i)[2]:6.3f} mW")
v1_case_a = PATHS_REF * STEPS_PER_PATH * 1044          # SoRT case A pJ/step, V1 memory model
print(f"  same scene, traversal at SoRT case A (V1 memory model, 1,044 pJ/step): {blk(v1_case_a):.1f} mW")
print(f"  -> cache/compression saving on traversal: {1044/STEP_PJ[1]:.1f}x, counted once (energy per step only)")

print("\n== R3: MAC-energy sensitivity (Klangkerne uses 2 pJ/MAC on 14A-E) ==")
for mac in (0.1, 0.5, 2.0):
    old = MAC_PJ
    MAC_PJ = (mac, mac, mac)
    t, r, a = per_path_pj(1)
    MAC_PJ = old
    print(f"  {mac:.1f} pJ/MAC: resolvers {r:6.1f} pJ/path, path total {t+r+a:7.0f} pJ, scene approx {blk(PATHS_REF*(t+r+a))*1.3 + reference_scene(1)[1]:5.2f} mW")

print("\n== R3: Tier-Invariant mode cost on Core 500 ==")
ira_fixed = 2 * (4 + 8 * 4) * 8 * SRAM_PJ_BIT[1] + 8 * MAC_PJ[1]   # 36 B records, 32-bit fixed-point bands
extra = PATHS_REF * (ira_fixed - ira)
print(f"  IRA record 20 B -> 36 B (32-bit fixed-point per band): +{ira_fixed-ira:.1f} pJ/path, +{blk(extra)*1.3*1000:.0f} uW on the reference scene")
inv_budget = 400_000
p = inv_budget * (trav + res + ira_fixed) * 1.3 * 1e-12 / BLOCK * 1e3 + 46.2
print(f"  largest invariant budget {inv_budget:,} paths (77% of case E, 23% guard band): {p:.0f} mW on Core 500, under the 346 mW die peak")
print(f"  latency: 0 added (same block, same handoff); Race allowed")

# ---------------- Round 4 additions ----------------
import math
print("\n== R4: dispatch across sound cores (case E, one die) ==")
paths = 522_466
per_core = paths / CORES_PER_DIE
print(f"  {per_core:,.0f} ray-paths per core per block")
for cv in (0.5, 1.0, 2.0):   # coefficient of variation of one path's step count
    print(f"  static partition, path-cost CV {cv}: expected core imbalance ~{cv/math.sqrt(per_core)*100*2:.2f}% (2 sigma, independent paths)")

print("\n== R4: X9 inter-die IR merge over the copper Foveros bond ==")
taps, rec = 8192, 20
for lst in (1, 4, 16):
    bytes_blk = taps * rec * 3 * lst                 # three remote dies send partial IRs
    bw = bytes_blk / BLOCK
    for pj in (0.05,):
        print(f"  {lst:2d} listeners: {bytes_blk/1024:7.0f} KB/block, {bw/1e9:5.2f} GB/s, {bw*8*pj*1e-12*1e3:5.2f} mW at {pj} pJ/bit")

print("\n== R4: compat.h source-out buffers ==")
for n in (256, 1024, 4096):
    print(f"  {n:5d} sources, mono FP32 48 kHz: {n*48000*4/1e6:7.1f} MB/s to the title")

print("\n== R4: CTS reference tracer run time (V1 CPU software rate: 96.7 M steps/s on 4 P-cores) ==")
rate = PATHS_REF * STEPS_PER_PATH / BLOCK
for paths_ref in (1e8, 1e9):
    t = paths_ref * STEPS_PER_PATH / rate
    print(f"  {paths_ref:.0e} paths per golden scene: {t:7.0f} s single precision, ~{2*t:7.0f} s double precision")
print(f"  200 scenes at 1e8 paths, double precision: {200*2*1e8*STEPS_PER_PATH/rate/3600:.1f} h")

# ---------------- Round 5 additions ----------------
print("\n== R5: measured locality (SoRT locality-trace.md): R4 ~76x, Atom A ~33x sorted ==")
STEP_MEAS = 26.0 * 85.0 / 76.0          # same TE power, 76x instead of 85x -> higher pJ/step (leaf fetches)
print(f"  effective pJ/step with leaf fetches: {STEP_MEAS:.1f}")
def scene_power(paths, step_pj, cores_awake):
    trav = STEPS_PER_PATH * step_pj
    _, res, ira = per_path_pj(1)
    dyn = paths * (trav + res + ira) + 2.4e6 * BLOCK * du_pj(1) * max(1, paths / PATHS_REF) + SOURCES * 7 * bdu_pj(1)
    dyn_mw = dyn * 1e-12 / BLOCK * 1e3 * 1.3
    leak = cores_awake * CORE_MM2 * LEAK_MW_MM2[1] + 0.2 + 0.5
    return dyn_mw + leak
per_die_c = 6144 * 76
per_die_a = 6144 * 33
print(f"  Core 500 die: {per_die_c:,} paths/block; Atom die: {per_die_a:,}")
print(f"  reference scene, Core 500, measured locality: {scene_power(PATHS_REF, STEP_MEAS, 1):.2f} mW")
atom_step = 210e-3 / (per_die_a * 42 / BLOCK) * 1e12
print(f"  Atom effective pJ/step at 33x: {atom_step:.0f}; reference scene on Atom: {scene_power(PATHS_REF, atom_step, 1):.2f} mW")

print("\n== R5: per-tier SoRT power by workload (mid, measured locality) ==")
tiers = [("Core 500", 1, per_die_c, STEP_MEAS), ("Atom / Atom Ultra", 2, per_die_a, atom_step), ("Core i500 / Core Ultra", 2, per_die_c, STEP_MEAS), ("Xeon / X9", 4, per_die_c, STEP_MEAS)]
loads = [("V1 reference 6,144", 6144), ("256 src x 32 x 3 = 24,576", 24576), ("100,000", 100000)]
for name, dies, cap, step in tiers:
    row = []
    for lname, p in loads:
        if p > dies * cap: row.append("  n/a"); continue
        steps_s = p * 42 / BLOCK
        cores = max(1, math.ceil(steps_s / (GSTEPS_PER_DIE / 32 * 76 / 85)))
        row.append(f"{scene_power(p, step, cores):6.1f}")
    print(f"  {name:24s} " + "  ".join(f"{lname[:10]:>10s}:{v} mW" for (lname, _), v in zip(loads, row)) + f"   peak {dies*346} mW")

print("\n== R5: Tier-Invariant ceiling with Atom as the lowest tier ==")
atom_pkg, core_pkg = 2 * per_die_a, per_die_c
low = min(atom_pkg, core_pkg)
print(f"  Atom package {atom_pkg:,} vs Core 500 {core_pkg:,} -> lowest {low:,}; with 23% guard band: {int(0.77*low):,} paths")
atom_rate = atom_pkg * 42 / BLOCK
t = int(0.77 * low) * 42 / atom_rate
print(f"  worst Race trace at that budget on Atom: {t*1e3:.2f} ms -> K = {math.ceil(t/SHORT)} partitions")

print("\n== R5: occlusion callback and zone data ==")
for n in (64, 1024, 4096):
    print(f"  {n:5d} sources x 20 B occlusion record per block: {n*20/1024:6.1f} KB/block, {n*20/BLOCK/1e6:6.2f} MB/s")
print(f"  64 zones x 32 B (8-band RT60 + level, 16-bit) per block: {64*32/1024:.1f} KB/block")

# ---------------- Round 8 additions ----------------
print("\n== R8: SoRT round 4 locality (T7 SAH acoustic BLAS, bake-time): ~125x worst scene, Atom ~36x worst ==")
LOC_C, LOC_A = 125.0, 36.0
STEP_R8 = 26.0 * 85.0 / LOC_C           # same TE power basis, more steps per joule
atom_step8 = 210e-3 / (6144 * LOC_A * 42 / BLOCK) * 1e12
pd_c8, pd_a8 = int(6144 * LOC_C), int(6144 * LOC_A)
print(f"  effective pJ/step: Core {STEP_R8:.1f}, Atom {atom_step8:.0f}")
print(f"  Core 500 die: {pd_c8:,} paths/block; Atom package (2 dies): {2*pd_a8:,}; X9: {4*pd_c8:,}")
print(f"  behind the IR (8-frame history): Core 500 {8*pd_c8/1e6:.1f} M, X9 {32*pd_c8/1e6:.1f} M")
print(f"  reference scene: Core 500 {scene_power(PATHS_REF, STEP_R8, 1):.2f} mW, Atom {scene_power(PATHS_REF, atom_step8, 1):.2f} mW")
print(f"  with 1,024 sources clustered to ~256 voices (+25% ray energy, SoRT S6): rooms scene ~{145/1.25:.0f}x")
low8 = min(2 * pd_a8, pd_c8)
inv8 = int(0.77 * low8)
t8 = inv8 * 42 / (2 * pd_a8 * 42 / BLOCK)
print(f"  Tier-Invariant ceiling: lowest {low8:,} -> {inv8:,} paths (23% guard); Race trace {t8*1e3:.2f} ms -> K = {math.ceil(t8/SHORT)}")
print(f"  K = 1 holds up to ~{int(SHORT / BLOCK * 2 * pd_a8):,} paths on Atom")
print("  Without T7 (round-3 tree), worst scene ~59x: per die ~362k. 36 lanes cap rooms scene at ~134x.")

# ---------------- Round 9 additions ----------------
print("\n== R9: per-tier SoRT power at SoRT round 4 locality (Core 125x, Atom 36x, T7) ==")
tiers9 = [("Core 500", 1, pd_c8, STEP_R8, LOC_C), ("Atom / Atom Ultra", 2, pd_a8, atom_step8, LOC_A),
          ("Core i500 / Core Ultra", 2, pd_c8, STEP_R8, LOC_C), ("Xeon / X9", 4, pd_c8, STEP_R8, LOC_C)]
loads9 = loads + [("400,000", 400000), ("1,000,000", 1000000)]
for name, dies, cap, step, loc in tiers9:
    row = []
    for lname, p in loads9:
        if p > dies * cap: row.append("   n/a"); continue
        steps_s = p * 42 / BLOCK
        cores = max(1, math.ceil(steps_s / (GSTEPS_PER_DIE / 32 * loc / 85)))
        row.append(f"{scene_power(p, step, cores):6.1f}")
    print(f"  {name:24s} " + " ".join(f"{lname[:9]:>9s}:{v}" for (lname, _), v in zip(loads9, row)) + f" mW  (cap {dies*cap:,})")

print("\n== R9: X28 zone streaming (.ablx, S5 / Atom store) ==")
ROOM_TRIS, B_PER_TRI, ZAM_GBS = 8400, 33, 5.5
room_b = ROOM_TRIS * B_PER_TRI
print(f"  one room: {room_b/1024:.0f} KB; refill one room at {ZAM_GBS} GB/s: {room_b/ZAM_GBS/1e3:.0f} us")
for store, mb in (("S5 4 MB", 4), ("Atom 1 MB", 1)):
    rooms = mb * 1024 * 1024 / room_b
    print(f"  {store}: {rooms:.1f} rooms resident")
for v in (1.5, 6, 30, 80):   # walk, sprint, car, fast vehicle (m/s)
    t_cross = 5.0 / v
    print(f"  listener {v:4.1f} m/s crosses a 5 m room in {t_cross*1e3:6.0f} ms = {t_cross/BLOCK:6.1f} blocks; refill fits {t_cross/(room_b/ZAM_GBS/1e9):,.0f}x over")
PJ_BIT_ZAM = 1.0   # off-die read, estimate
for rate in (1, 10):
    print(f"  {rate} room swaps/s: {rate*room_b*8*PJ_BIT_ZAM*1e-12*1e6:.1f} uW")
print(f"  Horizon Tail record per non-resident zone: 64 B (X25 prior); 1,000 zones = {1000*64/1024:.0f} KB always resident")

# ---------------- Round 12 additions ----------------
print("\n== R12: Horizon Tail on SoRT (portal proxies, per-portal accumulators) ==")
HIT_PJ = 8 * 0.1 + 36 * 8 * 0.05 + 2.0   # 8 band adds + 36 B accumulator RMW + compare/control (estimate)
print(f"  energy per portal hit: ~{HIT_PJ:.0f} pJ")
for leak in (0.01, 0.05, 0.10, 0.25):
    hits = pd_c8 * leak
    mw = hits * HIT_PJ * 1e-12 / BLOCK * 1e3
    saved_steps = hits * STEPS_PER_PATH * 0.5          # a leaked path would have spent ~half its steps beyond the portal
    saved_mw = saved_steps * STEP_R8 * 1e-12 / BLOCK * 1e3
    print(f"  {leak*100:4.0f}% of 768k paths leave the resident set: {mw:5.2f} mW for accumulation, ~{saved_mw:5.1f} mW of traversal not spent")
for portals in (64, 256):
    print(f"  {portals} portals x 36 B accumulators: {portals*36/1024:.1f} KB SRAM")
print(f"  Horizon record per zone per listener: 40 B; 64 zones x 4 listeners: {64*4*40/1024:.0f} KB/block, {64*4*40/BLOCK/1e6:.1f} MB/s")
# coupled-room return fraction: eta = S / (S + A_z), Sabine A = 0.161 V / T
for S, V, T in ((2.0, 100, 1.0), (2.0, 2000, 2.5), (10.0, 500, 1.5)):
    A = 0.161 * V / T
    print(f"  portal {S:4.1f} m2 into {V:5.0f} m3, T60 {T} s: A = {A:6.1f} m2, return fraction {S/(S+A):.3f}")

# ---------------- Round 12b: SoRT round 5 (five scenes; T7 + T8 foliage volumes) ----------------
print("\n== R12b: worst of five scenes: Core 121x, Atom 32x (T7+T8); 80x / 11x without T8 ==")
for lc, la in ((121.0, 32.0), (80.0, 11.0)):
    st = 26.0 * 85.0 / lc
    ast = 210e-3 / (6144 * la * 42 / BLOCK) * 1e12
    pdc, pa = int(6144 * lc), int(2 * 6144 * la)
    print(f"  {lc:.0f}x/{la:.0f}x: die {pdc:,}, X9 {4*pdc:,}, Atom pkg {pa:,}; ref {scene_power(PATHS_REF, st, 1):.2f} mW, Atom {scene_power(PATHS_REF, ast, 1):.2f} mW; invariant {int(0.77*min(pa, pdc)):,}, K=1 to {pa//2:,}")

# ---------------- Report review additions (Dec 18) ----------------
print("\n== REPORT: itemised reference scene (Core 500 121x, Atom 32x; mid values) ==")
def itemise(step_pj, label):
    trav = STEPS_PER_PATH * step_pj
    _, res, ira = per_path_pj(1)
    du = 2.4e6 * BLOCK * du_pj(1)
    bdu = SOURCES * 7 * bdu_pj(1)
    parts = {"traversal": PATHS_REF * trav, "resolvers": PATHS_REF * res, "IR assembly": PATHS_REF * ira,
             "diffraction (DU)": du, "binaural fork (BDU)": bdu}
    tomw = lambda pj: pj * 1e-12 / BLOCK * 1e3
    dyn = sum(parts.values())
    print(f"  {label}")
    for k, v in parts.items():
        print(f"    {k:22s} {tomw(v):5.2f} mW")
    print(f"    {'overhead (30% of dyn.)':22s} {tomw(dyn)*0.3:5.2f} mW")
    leak = CORE_MM2 * LEAK_MW_MM2[1]
    print(f"    {'leakage, 1 core awake':22s} {leak:5.2f} mW")
    print(f"    {'always-on (ctl + SRAM)':22s} {0.7:5.2f} mW")
    print(f"    {'TOTAL':22s} {tomw(dyn)*1.3 + leak + 0.7:5.2f} mW")
itemise(26.0 * 85.0 / 121.0, "Core 500, 121x (step %.1f pJ)" % (26.0 * 85.0 / 121.0))
itemise(210e-3 / (6144 * 32 * 42 / BLOCK) * 1e12, "Atom, 32x (step %.0f pJ)" % (210e-3 / (6144 * 32 * 42 / BLOCK) * 1e12))

print("\n== REPORT: teleport worst case ==")
for store, mb in (("S5 4 MB", 4), ("Atom 1 MB", 1)):
    print(f"  {store}: own room 50 us; whole store {mb*1048576/5.5e9*1e3:.2f} ms (block 2.67 ms)")
print(f"  IR history restarts: 1 of 8 frames in block 1 -> energy noise x{8**0.5:.1f}, back to 8/8 in 8 blocks = {8*BLOCK*1e3:.0f} ms")
