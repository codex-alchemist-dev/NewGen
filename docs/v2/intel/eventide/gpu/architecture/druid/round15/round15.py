"""Druid V2 round 15: cold wake, fully cut -> first rendered frame (estimates, proposed).
Run: python3 round15.py > results.txt.  Tags: [C] carried from earlier rounds, [A] assumed, [S] sourced."""
FRAME120 = 1 / 120
# ---- carried figures
RAMP_NS, RESTORE_NS, HWTD_NS = 49, 5, 50          # [C] round 3 s5: staged rail ramp at 20 A, NV-flop restore, HWTD sequencing
PLL_LOCK_US = 1.5                                  # [C] fast-lock PLL (deep-cut)
E_RAIL_STATE = 0.5e-6                              # [C] rail recharge 0.28 + state save 0.20 + restore 0.02 uJ
E_WARM_CORE, N = 39e-9, 20                         # [C] 5b shader warm per core (L2 hit)
L2_MB, ZAM_BURST_GBS, ZAM_PJ_BIT = 16, 400, 1.2    # [C] L2 size, Druid ZAM burst allocation, V1 ZAM ~1.2 pJ/bit
RES = {"warm-cut": 3.7e-3, "deep-cut": 1.7e-3, "full cut": 0.05e-3}       # [C]/[A] residual at 85 C
RES25 = {"warm-cut": 3.0e-3, "deep-cut": 1.0e-3, "full cut": 0.02e-3}     # [C]/[A] at 25 C
IDLE_GATED = 0.2                                   # [C] clock-gated, powered, hot
# ---- assumed
TLB_US = 2.0          # [A] first-frame page walks for a cold GPU TLB (a few hundred walks, overlapped)
SHADER_ZAM_KB = 12    # [C] per-core shader code/constants/descriptors (2DKR round 13); fetched from ZAM when L2 is cold
HOT = {"WebGL canvas frame": 1.0, "light game frame": 4.0, "AAA frame (whole L2)": 16.0}   # [A] MB of L2 the first frame touches

def ms(x): return f"{x*1e3:7.3f} ms"
def us(x): return f"{x*1e6:8.2f} us"

def zam_fill(mb):
    b = mb * 2**20
    return b / (ZAM_BURST_GBS * 1e9), b * 8 * ZAM_PJ_BIT * 1e-12

print("1. WAKE LADDER: latency to the first instruction, then to a warm first frame")
stages = [
    ("rail ramp (D14 stack, staged at 20 A)", RAMP_NS * 1e-9, 0.28e-6),
    ("HWTD sequencing", HWTD_NS * 1e-9, 0.0),
    ("state restore from GPU Blink NV flops (on-die, ~2 Mbit)", RESTORE_NS * 1e-9, 0.22e-6),
]
t_warm = sum(s[1] for s in stages); e_warm = sum(s[2] for s in stages)
print("   Warm-cut wake (PLL locked, L2 retained):")
for n, t, e in stages: print(f"      {n:58s} {us(t)}  {e*1e6:5.2f} uJ")
print(f"      {'shader warm from retained L2 (20 cores)':58s} {us(0.2e-6)}  {N*E_WARM_CORE*1e6:5.2f} uJ")
print(f"      TOTAL {us(t_warm+0.2e-6)}, {(e_warm+N*E_WARM_CORE)*1e6:.2f} uJ")
print(f"   Deep-cut adds the PLL lock: {us(PLL_LOCK_US*1e-6)} -> total {us(t_warm+0.2e-6+PLL_LOCK_US*1e-6)}")
print("   Full cut (L2 dropped) adds the refill of what the first frame touches, plus cold shader fetch and TLB:")
for name, mb in HOT.items():
    tf, ef = zam_fill(mb)
    tsh, esh = zam_fill(N * SHADER_ZAM_KB / 1024)
    tot = t_warm + PLL_LOCK_US * 1e-6 + tf + tsh + TLB_US * 1e-6
    print(f"      {name:24s} refill {mb:4.1f} MB {us(tf)} {ef*1e3:6.3f} mJ; total cold wake {us(tot)} = {tot/FRAME120*100:4.2f}% of a 120 Hz frame")
print()

print("2. BREAK-EVEN GAPS (stay in the shallower state below the gap, go deeper above it)")
tf16, ef16 = zam_fill(16)
for label, r in (("85 C", RES), ("25 C", RES25)):
    g1 = E_RAIL_STATE / (IDLE_GATED - r["warm-cut"])
    g2 = (2e-3 * PLL_LOCK_US * 1e-6) / (r["warm-cut"] - r["deep-cut"])
    print(f"   {label}: clock-gated -> warm-cut after {us(g1)}; warm -> deep after {us(g2)}")
    for name, mb in HOT.items():
        tf, ef = zam_fill(mb)
        g3 = ef / (r["deep-cut"] - r["full cut"])
        print(f"        deep -> full cut ({name}, refill {ef*1e3:.3f} mJ) after {g3:6.3f} s")
print("   Druid is never kept on: the only 'stay' states are cut states; clock-gated idle lasts at most ~2.5 us.\n")

print("3. OVER-ENGINEERED COLD WAKE (full cut -> first frame ready)")
FASTCLK_US = 0.1          # [A] D24: ADPLL restarted from its stored DCO code, frequency-locked in ~100 ns
DEMAND_GBS = 160          # [A] cold demand misses: ~100 ns ZAM latency x limited outstanding misses
KACHE_GBS, KACHE_PJ = 1000, 0.3   # [A] D25: hot lines parked in Kache Kore at cut; refill bandwidth and energy
for name, mb in HOT.items():
    b_ = mb * 2**20
    fixed = t_warm + 0.2e-6 + TLB_US * 1e-6
    naive = fixed + PLL_LOCK_US * 1e-6 + b_ / (DEMAND_GBS * 1e9)
    d23 = max(b_ / (ZAM_BURST_GBS * 1e9), t_warm + PLL_LOCK_US * 1e-6) + 0.2e-6 + 0.2e-6   # bulk stream overlaps clock start; TLB snapshot replayed
    d24 = max(b_ / (ZAM_BURST_GBS * 1e9), t_warm + FASTCLK_US * 1e-6) + 0.4e-6
    d25 = max(b_ / (KACHE_GBS * 1e9), t_warm + FASTCLK_US * 1e-6) + 0.4e-6
    print(f"   {name:24s} demand-fill {us(naive)} | D23 hot-set stream {us(d23)} | +D24 fast clock {us(d24)} | +D25 Kache parking {us(d25)} "
          f"| started early by V1 TD prediction: 0 on the critical path")
print()
print("4. ENERGY PER COLD WAKE (full cut -> first frame), and what it buys")
for name, mb in HOT.items():
    tf, ef = zam_fill(mb)
    e = E_RAIL_STATE + N * E_WARM_CORE + ef + zam_fill(N * SHADER_ZAM_KB / 1024)[1]
    ek = E_RAIL_STATE + N * E_WARM_CORE + mb * 2**20 * 8 * KACHE_PJ * 1e-12 + zam_fill(N * SHADER_ZAM_KB / 1024)[1]
    print(f"   {name:24s} from ZAM {e*1e3:6.3f} mJ (= deep-cut residual for {e/RES['deep-cut']:6.3f} s at 85 C); with D25 from Kache {ek*1e3:6.3f} mJ, break-even {ek/(RES['deep-cut']-RES['full cut']):6.3f} s")
