# Round 13: FOveros 2.0 below/between the decided rungs (battery ~0.1 Pbps ~1 W; LP-only dark mode). Build on proposed A2 Lane Dimmer, F1 rings, F5 seed.
# A: per-lambda rate 112 Gbps; decided 10 fJ/bit all-in at full use -> 1.12 mW/lambda; static share 60% (laser comb line + driver bias + servo)
rate=112e9; e=10e-15; lam_full=rate*e; stat=0.6
print(f"per lambda at full use {lam_full*1e3:.2f} mW; static if lit {lam_full*stat*1e3:.2f} mW")
# Efficiency-mode traffic (A): CPU<->Kache/ZAM 10 GB/s, display scanout 4K60 10-bit 1.9 GB/s, GPU compositing 3 GB/s, I/O/radio 0.2 GB/s, control 0.1
tr={"CPU<->Kache/ZAM":10e9,"display scan-out 4K60":1.9e9,"Druid/2DKR compositing":3e9,"I/O + radios":0.2e9,"control (HWTD etc.)":0.1e9}
bits=sum(tr.values())*8; print(f"light-load traffic {bits/1e12:.2f} Tbps = {bits/1e15*1e3:.2f} per-mille of the 0.1 Pbps battery rung")
print(f"  dynamic at 10 fJ/bit: {bits*e*0.4*1e3:.1f} mW (non-static share)")
# X9 tiles 20; full mesh-ish links (A): 40 bidirectional tile links, rung keeps ~ 0.1 Pbps/112G = lambdas lit
rung_lam=0.1e15/rate; print(f"battery rung lights ~{rung_lam:.0f} lambdas -> {rung_lam*lam_full:.2f} W")
links=40
# Lane Dimmer only (A2): >=1 lambda per direction on every link
ld=links*2; print(f"A2 Lane Dimmer floor: {ld} lambdas (1/dir/link) -> static {ld*lam_full*stat*1e3:.0f} mW")
# Skeleton Fabric: light only a spanning tree through Kache hub (19 links for 20 tiles), plus enough lambdas for traffic on busiest edge
tree=19; need_busy=max(1,round(10e9*8/rate+0.5))
sk=(tree-1)*2+need_busy*2; print(f"Skeleton Fabric: spanning tree {tree} links, busiest edge {need_busy} lambda/dir -> {sk} lambdas, static {sk*lam_full*stat*1e3:.0f} mW; extra hop latency +27.5 ps F + 0.5 ns packet router per hop")
# Burst Light: bulk flows (display, compositing, I/O) batched in 50 us windows onto lanes lit only ~duty; latency-critical stays on skeleton
bulk=(1.9e9+3e9+0.2e9)*8; duty=bulk/rate/ (2*4)  # spread over 4 bulk lambdas/dir? compute duty of one lambda pair
print(f"Burst Light: bulk {bulk/1e9:.0f} Gbps on one lambda pair at {bulk/rate*100:.0f}% duty; relight via parked ring (F1) + seed comb (F5) ~ns-us (A); buffering 50 us = {bulk/8*50e-6/1e3:.0f} KB (fits Kache hot tier); saves only ~1 mW once the skeleton is lit -> drop")
for n,mw in (("battery rung",rung_lam*lam_full*1e3),("A2 Lane Dimmer floor",ld*lam_full*stat*1e3),("Skeleton Fabric",sk*lam_full*stat*1e3)):
    print(f"  Efficiency ledger fabric line: {n:22s} {mw/1e3:.3f} W -> package {4.61-1.0+mw/1e3:.2f} W")

print("== comb pump floor (the per-lambda static model hides it) ==")
for pump in (0.3,):
    print(f"  A: comb pump ~{pump*1e3:.0f} mW wall-plug inside the 1 W rung; does not fall with lit-lambda count")
for n,src in (("comb at full pump",0.3),("comb near threshold (high-Q SiN, sub-mW..few mW optical; A 20 mW wall)",0.02),("38 discrete DFB lines at 1.5 mW wall (A)",38*1.5e-3)):
    tot=src+sk*lam_full*stat*0.5  # A: half the per-lambda static was the laser share, now replaced by the source term
    print(f"  Skeleton + {n}: {tot*1e3:.0f} mW")
