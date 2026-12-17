"""Druid V2 round 13: the low end (8 W and below), casual 3D at 3-5 W (estimates, proposed).
Run: python3 round13.py > results.txt
Tags: [S] sourced, [C] carried from earlier rounds, [A] assumption."""
ALPHA, VT = 1.3, 0.12                                   # [C] 06E alpha-power fit (ELECTRICAL.md 7h)
g = lambda V: (V - VT) ** ALPHA / V
K = 2.0 / g(0.30); f_of = lambda V: K * g(V)            # GHz
def v_for(f, lo=0.1201, hi=1.5):
    for _ in range(200):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f_of(m) < f else (lo, m)
    return (lo + hi) / 2
P22, N22, F22, LEAK = 22.0, 20, 1.68, 0.10              # [C] D390 V2 top point, 10% planning leakage
V22 = v_for(F22)
KD = P22 * (1 - LEAK) / (N22 * F22 * V22 ** 2)          # W per core per GHz per V^2
KL = P22 * LEAK / (N22 * V22)                           # W per core per V (leakage)
FPS22 = 47.7 * 4.03 * 22 / 39                           # [C] Cyberpunk Ultra 1080p, median band, 22 W
CG22 = N22 * F22                                        # core-GHz at 22 W
WORK_CP = CG22 / FPS22                                  # core-GHz-seconds per Cyberpunk Ultra frame
VFLOOR, VMAX = 0.20, v_for(2.4)                         # [C] D16 floor; V1 2.4 GHz ceiling
WAKE_J, RESID_W = 0.5e-6, 3.7e-3                        # [C] D15 warm-cut wake energy and residual
UNCORE_W = 0.04                                         # [A] L2 retention + fabric port + HWTD telemetry while awake (per die)

def p_core(f, V): return KD * f * V * V + KL * V

def best_dvfs(n, W):
    """highest core-GHz inside W using sets of 4 cores (D14) and V from floor to max"""
    best = (0, None)
    for m in range(4, n + 1, 4):
        V = VFLOOR
        while V <= VMAX + 1e-9:
            f = f_of(V); P = m * p_core(f, V) + UNCORE_W
            if P <= W and m * f > best[0]: best = (m * f, (m, f, V, P))
            V += 0.001
    # D16 floor-then-cut: all n cores at the 0.20 V floor for part of each frame, stack cut for the rest
    ff = f_of(VFLOOR); Pn = n * p_core(ff, VFLOOR) + UNCORE_W
    if W > RESID_W:
        d = min(1.0, (W - RESID_W) / (Pn - RESID_W))
        if n * ff * d > best[0]: best = (n * ff * d, (n, ff * d, VFLOOR, W))
    return best

def casual(n, work, fps):
    """average power and finish time for one frame of `work` core-GHz-s at `fps`.
    Options: (a) stretch: lowest V that finishes inside the frame (cores in sets of 4);
             (b) floor-then-cut (D16): all n cores at the floor, then HWTD cuts the stack."""
    T = 1 / fps; opts = []
    for m in range(4, n + 1, 4):
        V = VFLOOR
        while V <= VMAX + 1e-9:
            f = f_of(V); t = work / (m * f)
            if t <= T:
                opts.append(("stretch", m, f, V, m * p_core(f, V) + UNCORE_W, t)); break
            V += 0.001
    ff = f_of(VFLOOR); t = work / (n * ff)
    if t <= T:
        E = t * (n * p_core(ff, VFLOOR) + UNCORE_W) + WAKE_J + (T - t) * RESID_W
        opts.append(("floor-then-cut", n, ff, VFLOOR, E / T, t))
    return min(opts, key=lambda o: o[4]) if opts else None

DIES = {"D390": 20, "D360": 16, "D330": 12, "D310": 8}  # [A] V1 generator 14/12/10/7 x 20/14, rounded to D14 sets of 4
print(f"Model: D390 V2 {N22} cores {F22} GHz @ {V22*1000:.0f} mV = 22 W; Cyberpunk Ultra 1080p {FPS22:.0f} fps (median band)")
print(f"Floor {VFLOOR*1000:.0f} mV = {f_of(VFLOOR):.2f} GHz; per-core power at floor {p_core(f_of(VFLOOR),VFLOOR)*1000:.0f} mW; "
      f"energy/op at floor vs 262 mV: {(p_core(f_of(VFLOOR),VFLOOR)/f_of(VFLOOR))/(p_core(F22,V22)/F22):.2f}x")
# minimum-energy point
best_e = min(((p_core(f_of(v/1000), v/1000) / f_of(v/1000), v) for v in range(140, 400)), key=lambda x: x[0])
print(f"Minimum energy per op at {best_e[1]} mV ({f_of(best_e[1]/1000):.2f} GHz); the 200 mV floor is "
      f"{(p_core(f_of(.2),.2)/f_of(.2))/best_e[0]:.3f}x of it\n")

print("1. LOW-END POWER CURVE: Cyberpunk 2077 Ultra 1080p fps (median band) by die and GPU watts")
print("   W     " + "   ".join(f"{d}({n}c)" for d, n in DIES.items()))
for W in (0.5, 1, 1.5, 2, 3, 4, 5, 6, 8):
    row = []
    for d, n in DIES.items():
        cg, cfg = best_dvfs(n, W)
        row.append(f"{cg/WORK_CP:6.1f} ({cfg[0]:>2}c {cfg[1]:.2f})")
    print(f"  {W:>4}  " + "  ".join(row))
print("   (fps; in brackets: active cores and GHz; where the GHz is below 1.05 it is the frame-average of D16 floor-then-cut)")
for W in (2, 5, 8, 22):
    cg = best_dvfs(20, W)[0] if W < 22 else CG22
    print(f"   D390 fps per watt at {W:>2} W: {cg/WORK_CP/W:.2f}")
print()

print("2. CASUAL 3D at 1080p, D390 V2, power to hold the frame rate (Lunar rule: frame finishes well inside its slot)")
LOADS = {"browser WebGL / 2.5D UI": 0.01, "light 3D (indie, esports at low)": 0.03,
         "mobile-class 3D (medium)": 0.08, "older AAA at low": 0.15}        # [A] work per frame vs a Cyberpunk Ultra frame
for name, c in LOADS.items():
    for fps in (60, 120):
        o = casual(20, c * WORK_CP, fps)
        print(f"   {name:34s} {fps:>3} fps: {o[4]:5.2f} W via {o[0]:14s} ({o[1]:>2}c {o[2]:.2f} GHz {o[3]*1000:.0f} mV), "
              f"frame done in {o[5]*1000:5.2f} ms of {1000/fps:.1f}")
        fr = f_of(VMAX); tr = c * WORK_CP / (20 * fr); T = 1 / fps
        Er = tr * (20 * p_core(fr, VMAX) + UNCORE_W) + WAKE_J + (T - tr) * RESID_W
        print(f"   {'':34s}          race at 2.4 GHz instead: {Er/T:5.2f} W, done in {tr*1000:5.2f} ms")
print()

print("3. SAME LOADS ON EACH DIE at 60 fps (W)")
for name, c in LOADS.items():
    print(f"   {name:34s} " + "  ".join(f"{d} {casual(n, c*WORK_CP, 60)[4]:.2f}" for d, n in DIES.items()))
print()

print("4. V1 D390 (14 cores, 42.5 fps at 2.4 GHz / 357 mV / 22 W; V1 per-EU gating; same 0.20 V floor and duty cycling)")
KD1 = 22 * (1 - LEAK) / (14 * 2.4 * VMAX ** 2); KL1 = 22 * LEAK / (14 * VMAX); FPC1 = 42.5 / (14 * 2.4)
def v1_best(W):
    b = 0; ff = f_of(VFLOOR)
    for m in range(1, 15):
        V = VFLOOR
        while V <= VMAX + 1e-9:
            f = f_of(V)
            if m * (KD1 * f * V * V + KL1 * V) + UNCORE_W <= W: b = max(b, m * f)
            V += 0.001
    if b == 0:
        b = ff * (W - RESID_W) / (KD1 * ff * VFLOOR ** 2 + KL1 * VFLOOR + UNCORE_W)
    return b * FPC1
for W in (1, 2, 3, 5, 8, 15, 22):
    v2 = (best_dvfs(20, W)[0] if W < 22 else CG22) / WORK_CP; v1 = v1_best(W)
    print(f"   {W:>2} W: V2 {v2:6.1f} fps vs V1 {v1:5.1f} fps ({v2/v1:.2f}x)")
print()

print("5. PHONE / ATOM BATTERY, casual 3D session (D390 V2 in Atom Ultra P7/P9; display + SoC rest assumed)")
REST = {"display 1080p phone": 0.9, "CPU (LPE) + modem idle + other": 0.8}      # [A] W
for name, c in LOADS.items():
    o = casual(20, c * WORK_CP, 60); tot = o[4] + sum(REST.values())
    print(f"   {name:34s} 60 fps: GPU {o[4]:.2f} W, platform {tot:.2f} W -> 5,000 mAh (19.4 Wh): {19.4/tot:4.1f} h")
