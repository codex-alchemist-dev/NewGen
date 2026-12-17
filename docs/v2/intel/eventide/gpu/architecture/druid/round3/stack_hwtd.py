"""D14 Stacked Islands against HWTD power-cut and DVFS (estimates). Run: python3 stack_hwtd.py > stack_hwtd.txt"""
ALPHA, VT = 1.3, 0.12
g = lambda V: (V - VT) ** ALPHA / V
K = 2.0 / g(0.30); f_of = lambda V: K * g(V)
def v_for(f, lo=0.1201, hi=1.5):
    for _ in range(200):
        m=(lo+hi)/2; lo,hi=(m,hi) if f_of(m)<f else (lo,m)
    return (lo+hi)/2
P, V, L = 22.0, v_for(1.68), 4
I = P / (L * V)
print(f"Stack: {L} layers x 5 cores, {V*1000:.0f} mV per layer, {L*V:.2f} V rail, {I:.1f} A stack current\n")

print("1. WORST CASE: one layer cut, three busy, no bypass")
RATE = 0.20                      # [A] recycler rated for 20% of layer current (normal imbalance)
ETA_R = 0.90                     # [A] recycler conversion efficiency
dens = 10.0                      # [S] C2VR 10 A/mm2
shuttle = I * V
print(f"  Recycler must carry the full layer current {I:.1f} A, moving {shuttle:.1f} W, loss {shuttle*(1-ETA_R):.2f} W")
print(f"  Recycler area, 3 internal nodes: {3*I/dens:.1f} mm2 at full rating vs {3*I*RATE/dens:.2f} mm2 at 20% rating "
      f"(+{3*I*(1-RATE)/dens:.1f} mm2)")
C_layer = 3.7e-6 / L             # [C] round3.py rail C split per layer
for droop in (0.05,):
    t = C_layer * V * droop / (I * (1 - RATE))
    print(f"  Transient: if one layer drops to zero load, decap holds {droop*100:.0f}% droop for {t*1e9:.0f} ns "
          f"-> too fast for HWTD (<100 ns, V1): balance must be held by the wave dispatcher every clock, with a per-layer clock-stretch clamp")

print("\n2. POLICY (proposed)")
print("  a) Whole-stack power-cut only (D15 cuts all 4 layers together; 2D Kanvas case).")
print("  b) Whole-stack DVFS: HWTD steps the 1.05 V rail; per-layer only mV trims (within the 20% rating).")
print("  c) Partial load: gate cores in sets of 4 (one per layer): 20/16/12/8/4 active.")
print("  d) Per-layer bypass switch: shorts a cut layer; rail re-targets to (layers-1) x V. Allows 15/10/5 active.")
R_BYP = 1.0e-3                   # [A] bypass switch on-resistance, ohm
print(f"  Bypass conduction loss at full stack current: {I*I*R_BYP*1000:.0f} mW per bypassed layer")
print(f"  Bypass area at {dens} A/mm2-class switch density: ~{I/dens:.1f} mm2 per layer, {L*I/dens:.1f} mm2 total")
print(f"  Re-target time of the top rail: ~1-2 us [A]; bypass used only for long low-load stretches, not per frame.")

print("\n3. POWER CURVE, Cyberpunk 2077 1080p Ultra (worst-title chain, no Kache), best stack configuration per watt")
def curve(n, fps_per_core_ghz, leak=0.10, vfloor=0.20, Ptop=22.0, ntop=20, ftop=1.68):
    vtop = v_for(ftop)
    kd = Ptop*(1-leak)/(ntop*ftop*vtop**2); kl = Ptop*leak/(ntop*vtop)
    pts=[]; Vx=vfloor
    while Vx <= v_for(2.4)+1e-9:
        f=f_of(Vx); pts.append((n*(kd*f*Vx*Vx+kl*Vx), fps_per_core_ghz*n*f)); Vx+=0.002
    ff=f_of(vfloor)
    for s in [x/20 for x in range(1,20)]:
        f=ff*s; pts.append((n*(kd*f*vfloor**2+kl*vfloor), fps_per_core_ghz*n*f))
    return pts
k = 98.5/(20*1.68)
def best(W, ns):
    out=(0,0)
    for n in ns:
        for p,fps in curve(n,k):
            if p<=W and fps>out[0]: out=(fps,n)
    return out
sym=[4,8,12,16,20]; byp=sym+[5,10,15]
# V1: 14 cores, same per-core model, anchored at 42.5 fps @22W at 2.4 GHz
def v1(W):
    vt=v_for(2.4); kd=22*0.9/(2.4*vt**2); kl=22*0.1/vt; b=0
    Vx=0.20
    while Vx<=vt+1e-9:
        f=f_of(Vx); p=kd*f*Vx*Vx+kl*Vx
        if p<=W: b=max(b,42.5*f/2.4)
        Vx+=0.002
    ff=f_of(0.20)
    for s in [x/20 for x in range(1,20)]:
        f=ff*s; p=kd*f*0.04+kl*0.2
        if p<=W: b=max(b,42.5*f/2.4)
    return b
print("   W   V2 sets-of-4   V2 +bypass   V1 D390   V2/V1")
for W in (3,5,8,10,12,15,18,22):
    a,na=best(W,sym); b,nb=best(W,byp); c=v1(W)
    print(f"  {W:>3}  {a:6.1f} ({na:>2}c)  {b:6.1f} ({nb:>2}c)  {c:6.1f}   {b/c:.2f}x")
