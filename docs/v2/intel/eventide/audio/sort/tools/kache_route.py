"""SoRT V2 round 2b: exact figures for the Kache route and Atom (estimates; inputs inline)."""
BLK=128/48000; SPP=42; V1=6144; P=0.210; NODE=80*8; LOGIC=6.0; CAP1=2.44e9
def row(name, pj, cap=None):
    sps=P/(pj*1e-12); capped=min(sps,cap) if cap else sps
    paths=capped*BLK/SPP
    print(f"{name:62s} {pj:7.1f} pJ  {sps/1e9:5.2f} G/s  {paths:9,.0f} paths  {paths/V1:5.1f}x" + (f"  (capped at {cap/1e9:.2f} G/s)" if cap and sps>cap else ""))
    return sps
k=0.4
row("1. Kache only, no L0 (0.4 pJ/bit)", NODE*k+LOGIC)
e=0.8*NODE*0.02+0.2*NODE*k+LOGIC
row("2a. L0 32 KB @80% + Kache, one V1-rate pipeline", e, CAP1)
row("2b. L0 32 KB @80% + Kache, 32 slow lanes (S4)", e)
d=4.0
row("3a. Atom, BLAS in LPDDR (4 pJ/bit), no local store", NODE*d+LOGIC)
e=0.95*NODE*0.03+0.05*NODE*d+LOGIC
row("3b. Atom, 1 MB node store @95% (Atom only)", e, CAP1)
e=0.98*NODE*0.03+0.02*NODE*d+LOGIC
row("3c. Atom, 1 MB store + 1000:1 proxy (4x smaller) @98%, 1 pipeline", e, CAP1)
row("3c'. same, 2 lanes", e)
mb=1; cells=mb*8*1048576*0.0075e-6
print(f"\n1 MB of 04A SRAM: {cells:.3f} mm^2 cells, ~{cells*1.6:.2f} mm^2 with periphery")
