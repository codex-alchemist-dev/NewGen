"""Druid V2 round 3: closing open items (proposed; estimates, not measurements).
Every input is tagged [S] sourced, [A] assumed, [C] computed. Run: python3 round3.py > results.txt
"""
import math
ALPHA, VT = 1.3, 0.12                      # [S] 06E ELECTRICAL.md alpha-power model
g = lambda V: (V - VT) ** ALPHA / V
K = 2.0 / g(0.30)
f_of = lambda V: K * g(V)
def v_for(f, lo=0.1201, hi=1.5):
    for _ in range(200):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f_of(m) < f else (lo, m)
    return (lo + hi) / 2
V2, F2, P = v_for(1.68), 1.68, 22.0
print(f"Operating point: {F2} GHz at {V2*1000:.0f} mV; Vmin floor 0.20 V -> {f_of(0.20):.2f} GHz\n")

# ---------- 1. Static (leakage) share, bottom-up ----------
print("1. STATIC SHARE (bottom-up)")
NTR   = 22e9     # [A] transistors, D390 V2 (GB206: 21.9e9 for 3,840 shaders + 32 MB L2 + display + media [S])
W_EFF = 0.18     # [A] um effective width per GAA device (3 sheets x 2 x (25+5) nm)
OFF   = 0.5      # [A] share of devices off at any time
LVT   = 0.20     # [A] share of low-Vt devices (critical paths); rest high-Vt (V1: "Multi-Vt (high-Vt dominant)" [S])
I_VT  = 0.3e-6   # [A] A/um at Vgs = Vt (constant-current Vt definition)
SS_H  = 53.3e-3  # [C] V/dec at 85 C with Inversa (ELECTRICAL.md 2)
SS_C  = 44.4e-3  # [C] V/dec at 25 C
for label, hvt_ioff, ss in [("85 C", 75e-12, SS_H), ("25 C", 1e-12, SS_C)]:   # high-Vt Ioff [S]/[C] ELECTRICAL.md 3
    lvt_ioff = I_VT * 10 ** (-VT / ss)
    wtot = NTR * OFF * W_EFF
    i = wtot * (LVT * lvt_ioff + (1 - LVT) * hvt_ioff)
    logic = i * V2
    sram_bits = 300e6   # [A] 16 MB L2 + L1/SLM + register files
    sram = sram_bits * 2 * 0.05 * hvt_ioff * 0.45   # [A] 2 off devices x 0.05 um per bit, 0.45 V rail
    tot = logic + sram
    print(f"  {label}: low-Vt Ioff {lvt_ioff*1e9:.2f} nA/um, logic leak {logic:.3f} W, SRAM {sram*1000:.2f} mW, "
          f"total {tot:.3f} W = {tot/P*100:.1f}% of 22 W")
print("  Planning share: 10% (about 5x the hot bottom-up figure, for gate leakage, analog, always-on and model error).\n")

def wide_gain(n, leak):
    fn = 2.4 * 14 / n; v1, vn = v_for(2.4), v_for(fn)
    dyn = (1 - leak) * (n * fn * vn**2) / (14 * 2.4 * v1**2)
    lk = leak * (n / 14) * (vn / v1)
    return 1 / (dyn + lk)
for s in (0.05, 0.10, 0.20, 0.30):
    print(f"  D10 20 cores at {int(s*100)}% leakage share: x{wide_gain(20, s):.2f}")
print()

# ---------- 2. Regulator efficiency at low voltage ----------
print("2. REGULATOR EFFICIENCY AT LOW VOLTAGE")
ETA_REF, V_REF = 0.90, 0.75   # [S] C2VR ">90%"; [A] taken at a 0.75 V output
# optimally sized switches: conduction ~ I^2/A, switching ~ A -> min loss ~ I -> loss fraction ~ 1/Vout  [C]
for v in (0.75, 0.45, 0.30, V2, 0.20):
    eta = 1 - (1 - ETA_REF) * V_REF / v
    print(f"  single-stage buck at {v*1000:.0f} mV: eta ~ {eta*100:.0f}%  (I = {P/v:.0f} A for 22 W)")
eta_low = 1 - (1 - ETA_REF) * V_REF / V2
BOARD = 0.85  # [A] round 2 board baseline at ~0.75-1.0 V
print(f"  Round 2 counted x{0.90/BOARD:.2f} (90% vs 85%). At {V2*1000:.0f} mV a plain per-island buck gives "
      f"x{eta_low/BOARD:.2f} instead.")
ETA_VS = 0.923  # [S] Zou et al., MICRO 2018 voltage-stacked GPU: 92.3% system PDS efficiency (+12.3 pts vs single layer)
LAYERS = 4
print(f"  D14 Stacked Islands: {LAYERS} layers x {V2*1000:.0f} mV = {LAYERS*V2:.2f} V rail, "
      f"current {P/(LAYERS*V2):.0f} A instead of {P/V2:.0f} A; eta {ETA_VS*100:.1f}% -> x{ETA_VS/BOARD:.2f} vs board.\n")

# ---------- 3. PPW chain, round 3 ----------
print("3. PPW CHAIN (worst title, round 3)")
B = 47.7 / 39.0; TGT = 77.5 / 22 / B
chain = [("V1 D390 (+58%)", 1.58), ("D1 16 MB L2", 1.08), ("D4 floor", 1.03), ("D2 lane-group gating", 1.01),
         ("Micro-voltage steps", 1.12), ("D14 Stacked Islands (replaces plain per-island buck)", round(ETA_VS/BOARD, 3)),
         ("D10 20 cores, 10% leakage share", round(wide_gain(20, 0.10), 3)), ("RT compression into Kache", 1.03)]
m = 1
for n, x in chain:
    m *= x; print(f"  {n:<55} x{x:<6} cum {m:.2f}  {m*B*22:.1f} fps @22 W")
print(f"  => {m:.2f}x B390, {(m/TGT-1)*100:+.0f}% vs 5060 Laptop-class target ({TGT:.2f}x)")
m_plain = m / (ETA_VS/BOARD) * (eta_low/BOARD)
print(f"  Same chain with a plain low-V buck instead of D14: {m_plain:.2f}x ({(m_plain/TGT-1)*100:+.0f}%)\n")

# ---------- 4. ZAM bandwidth ----------
print("4. DRUID ZAM BANDWIDTH")
ref = {"RTX 5060 Laptop": (3328*2*2.5e9, 384e9), "Arc B390": (1536*2*2.5e9, 153.6e9)}  # [S] shaders, clocks, BW
bpf = []
for k, (fl, bw) in ref.items():
    bpf.append(bw / fl * 1000); print(f"  {k}: {fl/1e12:.1f} TFLOPS, {bw/1e9:.0f} GB/s -> {bw/fl*1000:.1f} B per kFLOP")
d_fl = 5120 * 2 * 1.68e9
raw = d_fl * sum(bpf) / len(bpf) / 1000
need = raw * 0.65 * 0.92   # D4 binning -35% [S V1 Kachelraster]; D1 16 MB L2 extra -8% [A] beyond what 5060's 32 MB L2 already saves? conservative
print(f"  D390 V2 {d_fl/1e12:.1f} TFLOPS -> raw-equivalent {raw/1e9:.0f} GB/s; after D4 (-35%) and D1: {need/1e9:.0f} GB/s sustained")
print(f"  Proposed allocation: 256 GB/s sustained, 400 GB/s burst (HWTD sets ZAM DVFS)")
PJ = 1.2e-12  # [S] V1 NewGen ZAM ~1.2 pJ/bit
print(f"  ZAM energy at {need/1e9:.0f} GB/s: {need*8*PJ:.2f} W (V1 1.2 pJ/bit)")
LP = 4.5e-12  # [A] LPDDR5X system energy per bit
print(f"  Same traffic on LPDDR5X-class memory (~4.5 pJ/bit): {need*8*LP:.2f} W")
for name, frac in [("D360 17", 17/20), ("D330 14", 14/20), ("D310 10", 10/20)]:
    print(f"  {name} cores: ~{need*frac/1e9:.0f} GB/s at full clock")
print()

# ---------- 5. Wake energy and time under HWTD power-cut ----------
print("5. WAKE UNDER HWTD POWER-CUT")
dyn = P * 0.9
C_sw = dyn / (V2**2 * F2 * 1e9)
C_tot = C_sw / 0.1 + 2e-6        # [A] activity 0.1; 2 uF on-die MIM decap
E_rail = C_tot * V2**2 / 0.9
I_RAMP = 20.0                    # [A] staged inrush limit, A
t_rail = C_tot * V2 / I_RAMP
STATE_BITS = 2e6                 # [A] config/state flops across 20 cores (GRF not saved at frame boundary)
E_save, E_rest, t_rest = STATE_BITS * 100e-15, STATE_BITS * 10e-15, 5e-9   # [A] NV write 100 fJ/bit, read 10 fJ/bit
t_seq = 50e-9                    # [A] HWTD sequencing, isolation release
E_cycle = E_rail + E_save + E_rest
print(f"  Switched C {C_sw*1e9:.0f} nF, total rail C {C_tot*1e6:.1f} uF")
print(f"  Rail charge {E_rail*1e6:.2f} uJ, state save {E_save*1e6:.2f} uJ, restore {E_rest*1e9:.0f} nJ -> {E_cycle*1e6:.2f} uJ per cut+wake")
print(f"  Warm-cut wake (PLL kept locked): rail {t_rail*1e9:.0f} ns + restore {t_rest*1e9:.0f} ns + sequencing {t_seq*1e9:.0f} ns "
      f"= {(t_rail+t_rest+t_seq)*1e9:.0f} ns (V1 TD path swap: 100-500 ns)")
T_PLL = 1.5e-6                   # [A] fast-lock ADPLL relock
print(f"  Deep-cut wake (PLL off): ~{(t_rail+t_rest+t_seq+T_PLL)*1e6:.1f} us")
P_PLL, P_HWTD = 2e-3, 1e-3       # [A] PLL locked, sensors/isolation
l2_bits = 16 * 8 * 2**20
for label, ioff in [("85 C", 75e-12), ("25 C", 1e-12)]:
    l2_ret = l2_bits * 2 * 0.05 * ioff * 0.45 * 1.5   # x1.5 periphery [A]
    warm = P_PLL + P_HWTD + l2_ret
    E_refill = l2_bits * PJ
    print(f"  {label}: L2 retention {l2_ret*1000:.2f} mW; warm-cut residual {warm*1000:.1f} mW; "
          f"deep-cut residual {(P_HWTD+l2_ret)*1000:.1f} mW; L2 refill {E_refill*1e3:.2f} mJ, "
          f"retain-vs-drop break-even {E_refill/l2_ret:.2f} s")
idle_leak_hot = 0.2              # [C] clock-gated but powered, hot (section 1 order of magnitude)
print(f"  Cut beats clock-gated idle (~{idle_leak_hot} W hot) for gaps over {E_cycle/idle_leak_hot*1e6:.1f} us; "
      f"beats V1 standby (<50 mW) for gaps over {E_cycle/(0.05-0.004)*1e6:.0f} us")
fr = 1/60
print(f"  2D-only frame at 60 Hz (Druid cut, 2DKR running): Druid energy per frame warm {(P_PLL+P_HWTD)*fr*1e6:.0f} uJ + L2, "
      f"one wake if a 3D frame arrives: {E_cycle*1e6:.2f} uJ")
print(f"  Floor-then-cut: below {f_of(0.20):.2f} GHz-equivalent demand per core, voltage can't fall further, so HWTD races at "
      f"the 0.20 V floor and cuts the rest of the frame.")
