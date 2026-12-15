# Ring-resonator thermal tuning budget for a ~1 Pbps on-package fabric (FOveros 2.0 V1 448 Tbps / decided ~1 Pbps)
lam=1310e-9; dndT=1.86e-4; ng=4.2
drift_pm_K=lam*dndT/ng*1e12*0.9   # ~0.9 confinement
print(f"Si ring drift ~{drift_pm_K:.0f} pm/K")
for agg_tbps in (448,1000):
  for lane_gbps in (32,64,112):
    lanes=agg_tbps*1e3/lane_gbps
    rings=lanes*2   # mod + drop filter
    for name,mw in [("heater per ring, typical 3.4 mW",3.4),("undercut heater 0.5 mW",0.5),("bank-locked comb + 0.05 mW trim",0.05),("athermal TiO2 clad + NV trim ~0.005",0.005)]:
        W=rings*mw/1e3
        fj=W/(agg_tbps*1e12)*1e15
        print(f"{agg_tbps} Tbps @ {lane_gbps} G/lane: {int(lanes)} lanes, {int(rings)} rings | {name}: {W:.1f} W = {fj:.1f} fJ/bit")
# window: package 40->105 C
dT=65; print(f"drift across 40-105 C: {drift_pm_K*dT/1000:.2f} nm; DWDM 200 GHz spacing at 1310 ~1.14 nm")
