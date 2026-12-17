"""Single per-technology PPW table, worst title, overlap removed, leakage as its own term. Run: python3 gain_table.py"""
ALPHA, VT = 1.3, 0.12
g = lambda V: (V - VT) ** ALPHA / V
K = 2.0 / g(0.30); f_of = lambda V: K * g(V)
def v_for(f, lo=0.1201, hi=1.5):
    for _ in range(200):
        m=(lo+hi)/2; lo,hi=(m,hi) if f_of(m)<f else (lo,m)
    return (lo+hi)/2
def wide(n, leak):
    fn=2.4*14/n; v1,vn=v_for(2.4),v_for(fn)
    return 1/((1-leak)*(n*fn*vn**2)/(14*2.4*v1**2)+leak*(n/14)*(vn/v1))
d10_dyn = wide(20, 0.0); d10_lk = wide(20, 0.10) / d10_dyn
TGT = (77.5/22) / (47.7/39)
rows = [("V1 D390 baseline (+58%, V1 claim)", 1.58),
        ("D1 16 MB L2 (memory traffic -30%)", 1.08),
        ("D4 binning, worst-title floor", 1.03),
        ("D2 lane-group gating (beyond V1 per-EU gating)", 1.01),
        ("06E micro-voltage steps (voltage margin only)", 1.12),
        ("D14 Stacked Islands (conversion loss only)", 0.923/0.85),
        ("D10 20 cores wide-and-slow, dynamic energy only", d10_dyn),
        ("Leakage on +43% area (10% share, own term)", d10_lk),
        ("RT compression into Kache (not on Atom)", 1.03),
        ("D17 + D18 RF cache + uniform detection (overlap removed)", 1.07)]
m = 1
print(f"target {TGT:.2f}x B390; +10% bar {TGT*1.1:.2f}x")
for n, x in rows:
    m *= x
    print(f"| {n} | x{x:.3f} | {m:.2f}x | {m*47.7/39*22:.1f} | {(m/TGT-1)*100:+.0f}% | {'yes' if m >= TGT*1.1 else 'no'} |")
