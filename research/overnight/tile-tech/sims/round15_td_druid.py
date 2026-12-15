# Round 15: HWTD + Druid lines of the Efficiency ledger. V1 baselines: TD "Real-Time Power Draw ~2-3W Typical"; hub Druid "3W floor"/"no shutdown" vs TD page "Druid all power-cut" in Supersaver.
v1_td=(2.0,3.0); n_dir=8   # decided V2: ~8 director cores on X9, one root
per=(v1_td[0]/n_dir, v1_td[1]/n_dir)
print(f"V1 2-3 W spread over 8 director cores (decided V2 structure) = {per[0]*1e3:.0f}-{per[1]*1e3:.0f} mW per director when fully clocked")
# light load: events/s (A) 100k across the active LP Island; C23 service <=60 ns
ev=1e5; svc=60e-9; util=ev*svc
print(f"Efficiency event load {ev:.0e}/s x {svc*1e9:.0f} ns = {util*100:.1f}% of one director")
for leak in (0.05,0.10):
    root=per[1]*leak + per[1]*util + 0.010   # leakage share when clock-gated between events + dynamic + 10 mW telemetry ingress (A)
    print(f"  root director event-driven (leak {leak*100:.0f}% of active): {root*1e3:.0f} mW; root + 1 tile director: {2*root*1e3:.0f} mW; other 6 in retention ~1 mW each")
print("  wake from clock-gate = a few cycles (<2 ns), inside the <100 ns decision budget")
print("Route: V1 2-3 W (all directors clocked) -> 0.3 W (one director clocked) -> ~60-100 mW (root + 1 tile director event-driven, rest retained; root alone 31-50 mW) ; hub research condition 'TD root <= ~50 mW' met")
print("\nDruid in Efficiency mode (2DKR composites the desktop):")
for n,w in (("hub '3W floor', no shutdown",3.0),("ledger assumption",0.4),("retention idle, 2DKR composites (A)",0.05),("TD page: power-cut",0.0)):
    print(f"  {n:38s}: {w:.2f} W")
base=3.04-0.3-0.4
for td in (0.09,):
    for dr,lab in ((0.05,"Druid retention"),(3.0,"hub 3 W floor")):
        print(f"Efficiency ledger with TD {td} W and {lab}: {base+td+dr:.2f} W (V1 5.7 W)")
