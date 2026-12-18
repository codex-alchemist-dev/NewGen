"""Druid V2 round 17: review pass (frame-gen latency, cold wake <=5 us, conservative PPW line). All proposed.
Run: python3 round17.py > results.txt.  Tags: [C] carried, [A] assumed, [S] sourced."""
from math import prod
print("1. FRAME GENERATION: can x2/x3/x4 reach native's 10.7 ms game-state latency?")
FIXED, BASE, GEN = 4.61, 6.13, 1.30        # [C] round 7: fixed path ms, XeSS-Q base render ms, ms per generated frame
D19_SAVE = 2.2                             # [C] round 8: band racing on Cyberpunk-class (b~0.6)
native = FIXED + BASE
print(f"   native XeSS Quality: {native:.1f} ms; with D19 {native-D19_SAVE:.1f} ms")
for cpu, title in ((4.0, "Cyberpunk-class, CPU 4 ms [C]"), (2.5, "mid CPU 2.5 ms [A]"), (1.2, "esports, CPU 1.2 ms [A]")):
    print(f"   {title}:")
    for n in (2, 3, 4):
        g = (n - 1) * GEN
        serial = FIXED - 4.0 + cpu + BASE + g                    # round 7 basis: generation queued before the real frame
        jit = FIXED - 4.0 + cpu + BASE + max(0.0, g - cpu)       # D26: generation runs inside the next CPU frame
        print(f"      x{n}: serial {serial:5.1f} ms | D26 just-in-time {jit:5.1f} ms (+{jit-(FIXED-4.0+cpu+BASE):.1f} over native) | +D19 {jit-D19_SAVE:5.1f} ms")
print("   Generated frames are also late-warped from the newest input on the display tile: camera ~0.7 ms in every mode [C].")
print("   Rule (D26): Nmax = 1 + floor(CPU_ms / 1.30). Cyberpunk-class (4 ms): x4 latency-neutral. Esports (1.2 ms): none -> off.\n")

print("2. COLD WAKE, full cut -> first frame running at speed, target <= 5 us")
FIRST_INSTR = 0.049 + 0.050 + 0.005 + 0.10 + 0.20     # [C] ramp + HWTD + NV restore + D24 clock + shader warm, us
KACHE_GBS, ZAM_LAT_EXTRA_NS = 1000, 100               # [A] D25 refill rate; extra latency of a Kache miss over an L2 hit
SLICE_MB = 2.0                                        # D27 retained hot slice
RET_MW_PER_MB = 1.6 / 16                              # [C] deep-cut 1.7 mW with 16 MB retained -> ~0.1 mW/MB at 85 C
FRONT = 10                                            # [A] first microseconds touch lines 10x faster than the frame average
MLP = 256                                             # [A] outstanding misses Druid keeps in flight (20 cores)
for name, mb, frame_ms in (("WebGL canvas", 1.0, 1.0), ("light game", 4.0, 3.0), ("AAA", 16.0, 6.13)):
    old = FIRST_INSTR + mb * 2**20 / (KACHE_GBS * 1e9) * 1e6           # round 15: refill before the frame starts
    rest = max(0.0, mb - SLICE_MB)
    stream_us = rest * 2**20 / (KACHE_GBS * 1e9) * 1e6                 # D28 background stream, hot-set order
    rate = mb * 2**20 / (frame_ms * 1e-3) * FRONT                     # B/s touched early in the frame
    miss_bytes = min(rest * 2**20, rate * stream_us * 1e-6 * (rest / mb if mb else 0))
    stall = miss_bytes / 64 * ZAM_LAT_EXTRA_NS * 1e-3 / MLP           # us of frame extension
    new = FIRST_INSTR + stall
    print(f"   {name:12s} {mb:4.1f} MB: round 15 {old:6.2f} us -> D27+D28 first instruction {FIRST_INSTR:.2f} us, "
          f"stream {stream_us:5.2f} us in background, early misses {miss_bytes/1024:6.1f} KB, stall {stall:5.2f} us => {new:5.2f} us")
print(f"   D27 cost: {SLICE_MB} MB retained = {SLICE_MB*RET_MW_PER_MB:.2f} mW at 85 C (full cut 0.05 -> {0.05+SLICE_MB*RET_MW_PER_MB:.2f} mW)")
print(f"   Worst case (no prediction, everything misses once): {FIRST_INSTR + 14*2**20/64*ZAM_LAT_EXTRA_NS*1e-3/MLP/1e3:.1f} us bound "
      f"if every 14 MB line misses before the stream lands (it cannot: the stream finishes in {14*2**20/1e12*1e6:.1f} us).\n")

print("3. PPW: a derived conservative line, and what lifts it back to 4.0x")
chain = [  # (step, lead, low, what lifts low -> lead)
    ("V1 D390 +58%",            1.58,  1.58, "V1 claim, fixed"),
    ("D1 16 MB L2",             1.08,  1.04, "L2 hit-rate trace on 06E cell timing (Accel-Sim, 3 titles)"),
    ("D4 binning (floor)",      1.03,  1.03, "already the floor"),
    ("D2 lane groups",          1.01,  1.00, "lane-trace already measured; keep"),
    ("06E micro-voltage",       1.12,  1.08, "06E Vmin Ladder silicon point at 0.25 V"),
    ("D14 Stacked Islands",     1.086, 1.06, "stack balance under real titles (88% -> 92.3%)"),
    ("D10 wide and slow",       1.855, 1.72, "06E alpha-power fit held at 0.26 V (Vt 0.12 V)"),
    ("Leakage, +43% area",      0.914, 0.88, "leakage share <=10% hot (bottom-up says 0.9%)"),
    ("RT compression in Kache", 1.03,  1.00, "Kache RT trace"),
    ("D17 + D18",               1.07,  1.04, "RF-cache hit rate on Xe4E traces"),
]
lead, low = prod(c[1] for c in chain), prod(c[2] for c in chain)
print(f"   lead {lead:.2f}x, derived conservative {low:.2f}x (the old 3.40x was round 2's superseded chain)")
gains = sorted(((c[1]/c[2], c) for c in chain if c[1] != c[2]), reverse=True)
cum = low
for g, c in gains:
    cum *= g
    print(f"     prove {c[0]:24s} x{g:.3f} -> {cum:.2f}x   ({c[3]})")
print("   Uncounted levers that raise either line (not in the chain):")
extra = [("resonant clock mesh reserve", 1.05), ("D11 VRS tier 2 where the title uses it", 1.05), ("D12 cross-draw wave packing", 1.02)]
for n, f in extra: print(f"     {n:40s} x{f:.2f}")
x = prod(f for _, f in extra)
print(f"   conservative {low:.2f}x x uncounted {x:.3f} = {low*x:.2f}x; lead x uncounted = {lead*x:.2f}x")

print("\n2b. D27 slice policy: keep the 2 MB slice only while it pays")
park_uj = 2 * 2**20 * 8 * 0.3e-12 * 1e6     # [C] Kache refill energy, 0.3 pJ/bit
print(f"   refill of 2 MB from Kache = {park_uj:.1f} uJ; slice costs 0.2 mW -> park it after {park_uj/0.2:.0f} ms of cut")
mb, fm = 16.0, 6.13
stream = mb * 2**20 / 1e12 * 1e6
miss = min(mb * 2**20, mb * 2**20 / (fm * 1e-3) * 10 * stream * 1e-6)
print(f"   AAA after a long cut (slice parked, D28 only): {0.40 + miss/64*100e-3/256:.1f} us; long-idle residual back to ~0.05 mW")
