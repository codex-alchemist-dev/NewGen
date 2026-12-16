# Round 19: V1 Balanced 55 W (adapter). HotSpot B6c laptop VC: peak 51.7 C (r19_b55) -> power-capped, not thermal-capped. Every W saved = more compute W.
P=55.0
print("Thermal: HotSpot peak 51.7 C at ~55-60 W (headroom ~53 K to 105 C): Balanced is power-limited only")
# IVR
for eta in (0.88,0.97):
    print(f"IVR always in path at {eta*100:.0f}%: {P/eta-P:.1f} W lost ({(P/eta-P)/P*100:.0f}% of budget); board path at ~73 A: ~0.3 W -> bypass (C39) applies here too")
# ZAM at ~0.5 TB/s
tb=0.5; dyn=1.2e-12*tb*8e12
for res,lab in ((0.0,"no power-down (floorplan idle)"),(0.5,"R10-1, 50% PD residency between bursts (A)")):
    idle=8*(0.8*(1-res)+0.155*res)
    print(f"ZAM {tb} TB/s: dynamic {dyn:.1f} W + idle {idle:.1f} W [{lab}]")
# fabric
traffic=tb*8+0.5  # Tbps, ZAM + other (A)
lam=traffic*1e12/112e9
print(f"Fabric: ~{traffic:.1f} Tbps = {traffic/100*100:.1f}% of the battery rung; ~{lam:.0f} lambdas needed vs ~893 lit at the rung (1 W). Lane Dimmer (A2) lit-on-demand: ~{(lam*1.5+80)*0.67e-3:.2f} W + comb pump (A 0.3 W)")
saved=(P/0.88-P)+ (8*(0.8)-8*(0.8*0.5+0.155*0.5)) + (1.0-((lam*1.5+80)*0.67e-3+0.3))
print(f"Total freed for compute vs worst baseline (88% IVR in path, no ZAM PD, full rung): ~{saved:.1f} W = {saved/P*100:.0f}% of 55 W")
