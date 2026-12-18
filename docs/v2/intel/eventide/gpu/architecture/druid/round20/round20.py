"""Druid V2 round 20: answers to the round 19 challenges (Atom 3 W, D390 vs D360, LPDDR6X).
Run: python3 round20.py > results.txt
Tags: [C] carried from earlier rounds, [A] assumption. Same 06E fit and constants as round13.py."""
ALPHA, VT = 1.3, 0.12
g = lambda V: (V - VT) ** ALPHA / V
K = 2.0 / g(0.30); f_of = lambda V: K * g(V)
def v_for(f, lo=0.1201, hi=1.5):
    for _ in range(200):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f_of(m) < f else (lo, m)
    return (lo + hi) / 2
P22, N22, F22, LEAK = 22.0, 20, 1.68, 0.10
V22 = v_for(F22)
KD = P22 * (1 - LEAK) / (N22 * F22 * V22 ** 2); KL = P22 * LEAK / (N22 * V22)
FPS22 = 47.7 * 4.03 * 22 / 39; WORK = N22 * F22 / FPS22          # core-GHz-s per Cyberpunk Ultra frame
VF, VMAX = 0.20, v_for(2.4); RESID20, WAKE, UNC = 3.7e-3, 0.5e-6, 0.04
p_core = lambda f, V: KD * f * V * V + KL * V
FF = f_of(VF); PC = p_core(FF, VF)
GB_FRAME = 222 / FPS22                                             # [C] round 18: 222 GB/s at 22 W -> GB per frame
BUS = {"LPDDR6X-9800": 58.8, "LPDDR6X-10400": 62.4}; USE = 0.80     # [A] usable share of the bus for Druid
DIES = {"D390": 20, "D360": 16}

def best(n, W):
    b = (0, None)
    for m in range(4, n + 1, 4):
        V = VF
        while V <= VMAX + 1e-9:
            f = f_of(V); P = m * p_core(f, V) + UNC
            if P <= W and m * f > b[0]: b = (m * f, ("dvfs", m, f, V))
            V += 0.0005
    Pn = n * PC + UNC; d = min(1, (W - RESID20 * n / 20) / (Pn - RESID20 * n / 20))
    if n * FF * d > b[0]: b = (n * FF * d, ("floor-then-cut", n, FF, VF, d))
    return b

print("(a) OPERATING POINT AT 3 W, Cyberpunk Ultra 1080p class")
print(f"   floor {VF*1000:.0f} mV = {FF:.2f} GHz; per core at floor {PC*1000:.0f} mW "
      f"(leakage {KL*VF*1000:.0f} mW = {KL*VF/PC*100:.0f}%); energy/op {PC/FF*1000:.1f} mW/GHz on any die")
for d, n in DIES.items():
    cg, c = best(n, 3.0); knee = n * PC + UNC
    t = WORK / (n * FF)
    print(f"   {d} ({n}c): {c[0]}, {c[1]} cores at {c[3]*1000:.0f} mV / {c[2]:.2f} GHz, duty {c[4]*100:.0f}% -> "
          f"{cg/WORK:.1f} fps; compute-only render {t*1000:.1f} ms; floor knee {knee:.1f} W")
print("   Below its knee neither die can go lower than the 0.20 V floor, so both run the same V/f point; the")
print("   wider die only finishes sooner and is cut longer. Energy per frame differs only by cut residual:")
for d, n in DIES.items():
    t = WORK / (n * FF); T = 1 / 22.7
    print(f"   {d}: cut {(T-t)*1000:.1f} ms x {RESID20*n/20*1000:.2f} mW = {(T-t)*RESID20*n/20*1e6:.0f} uJ per frame "
          f"(of {3.0*T*1e3:.0f} mJ)")
print("   Payoff budget, D390 over D360 (same title):")
for W in (5, 6, 7, 7.5, 8, 9, 10, 12, 15, 22):
    a, b = best(20, W)[0], best(16, W)[0]
    print(f"     {W:>4} W: D390 {a/WORK:5.1f} fps, D360 {b/WORK:5.1f} fps, D390 +{(a/b-1)*100:4.1f}%")
print("   Below 3.0 W with an 8-core floor the 0.20 V minimum is reached by both dies; extra-core leakage is")
print("   paid only while running and per op it is identical (leak/core x more cores x shorter time).")
print()

print("(b)+(d) IS THE 3 W FRAME SET BY POWER, RENDER OR MEMORY? (Atom, no Kache: L2 is the last cache)")
print(f"   DRAM traffic per Cyberpunk-class frame: {GB_FRAME:.2f} GB (round 18)")
for d, n in DIES.items():
    t = WORK / (n * FF)
    for bn, bw in BUS.items():
        print(f"   {d} floor burst over {t*1000:.1f} ms: {GB_FRAME/t:5.0f} GB/s vs {bn} {bw} GB/s ({USE*100:.0f}% usable {bw*USE:.1f})")
for bn, bw in BUS.items():
    fcap = bw * USE / GB_FRAME
    print(f"   {bn}: memory cap {fcap:.1f} fps; power cap at 3 W 22.7 fps")
print("   -> Floor-then-cut on Atom is memory-bound, not compute-bound: the render cannot finish in 15-19 ms.")
print("   Render time = max(compute time, traffic / usable bus). Cores waiting on DRAM are clock-gated but still leak")
print(f"   ({KL*VF*1000:.0f} mW per core at the floor). Find the fps where GPU energy fits 3 W:")
EDYN = KD * VF * VF                                   # J per core-GHz-s of work (dynamic) at the floor... per GHz*s
def frame_W(m, fps, bw):
    T = 1 / fps; tc = WORK / (m * FF); tm = GB_FRAME / (bw * USE); t = max(tc, tm)
    if t > T: return None, t
    E = WORK * EDYN * 1.0 + m * KL * VF * t + UNC * t + (T - t) * RESID20 * m / 20 + WAKE
    return E / T, t
def best_fps(m, bw):
    lo, hi = 1.0, 60.0
    for _ in range(60):
        mid = (lo + hi) / 2; W, t = frame_W(m, mid, bw)
        lo, hi = (mid, hi) if (W is not None and W <= 3.0) else (lo, mid)
    return lo, frame_W(m, lo, bw)
for bn, bw in BUS.items():
    for d, n in DIES.items():
        f, (W, t) = best_fps(n, bw)
        print(f"   {bn} {d} all {n} cores (naive floor-then-cut): {f:5.1f} fps, render {t*1000:.1f} ms (stalled), {W:.2f} W")
    for m in (4, 8, 12):
        f, (W, t) = best_fps(m, bw)
        print(f"   {bn} any die, {m:>2} cores (D30 bandwidth-matched): {f:5.1f} fps, render {t*1000:.1f} ms, {W:.2f} W")
print("   D30 (proposed): HWTD picks the core count from the DRAM-traffic counter so the render just fills the")
print("   bus. On Atom both dies then run the same 8 cores: die width does not matter for heavy titles at 3 W.")
print()

print("(d) LIGHTER TITLES ON ATOM (traffic scales with work per frame) [A]")
LOADS = {"browser WebGL": 0.01, "light 3D": 0.03, "mobile-class 3D": 0.08, "older AAA low": 0.15, "Cyberpunk Ultra": 1.0}
for name, c in LOADS.items():
    for fps in (30, 60):
        avg = c * GB_FRAME * fps
        print(f"   {name:16s} {fps:>3} fps: {avg:5.1f} GB/s average ({avg/58.8*100:4.0f}% of 58.8)")
print(f"   D390 at its floor knee (8.9 W) would need: {GB_FRAME * best(20, 8.9)[0]/WORK:.0f} GB/s: LPDDR6X caps Druid long before the die does.")
