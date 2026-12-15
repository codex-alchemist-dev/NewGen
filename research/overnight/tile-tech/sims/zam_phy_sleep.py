# Per-channel PHY sleep inside ZAM fast power-down (A: PHY 0.15 W/stack active idle; 16 channels/stack; PD keeps 30%)
phy=0.15; ch=16
pd_phy=phy*0.30
# Option A: lane drivers off on idle channels, shared stack clock/DLL kept (forwarded clock, no CDR relock): channel at 10% of active PHY share, exit ~20-50 ns (A)
optA=phy*(0.30/ch + 0.10*(ch-1)/ch)
# Option B: full channel bias off except one: 8%, exit ~0.5 us
optB=phy*(0.30/ch + 0.08*(ch-1)/ch)
base_pd=0.155
for n,v,ex in (("fast PD (C66)",pd_phy,"~18 ns"),("A: drivers off, clock kept",optA,"~20-50 ns"),("B: bias off",optB,"~0.5 us")):
    st=base_pd-pd_phy+v
    print(f"{n:28s}: PHY {v*1e3:5.1f} mW/stack, stack {st*1e3:5.1f} mW, x8 {8*st:.2f} W, exit {ex}")
# Efficiency-mode ZAM (C66 model: 90% PD residency, 8-stack interleave)
for n,v in (("C66",pd_phy),("A",optA)):
    pd=base_pd-pd_phy+v; w=8*(0.8*0.1+pd*0.9); print(f"Efficiency ZAM with {n}: {w:.2f} W")
