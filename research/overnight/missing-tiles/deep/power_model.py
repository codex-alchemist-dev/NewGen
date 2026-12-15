# A4 power-delivery sizing model (order-of-magnitude). Loads from floorplan thread round 8 Unleashed split.
loads = {  # W, V (assumed rail voltage)
 'GPU E1080 x4': (4*275, 0.75),
 'CPU blocks x4': (4*119, 1.05),
 'ZAM + controller': (192+20, 1.1),
 'Kache Kore': (60, 0.75),
 'HNPU+LPNPU': (45, 0.75),
 'LP Island+Druid': (30, 0.8),
 'I/O, display, media, misc': (87, 0.9),
}
tot_p=sum(p for p,v in loads.values()); tot_i=sum(p/v for p,v in loads.values())
print(f"Total load {tot_p:.0f} W, total core-rail current {tot_i:.0f} A")
for k,(p,v) in loads.items(): print(f"  {k:28s} {p:6.0f} W @ {v} V -> {p/v:6.0f} A")
# Ball/bump budget: ~1 A per package ball sustained (power+ground pair needed => 2 balls per A path)
for vin in (0.8,12,48):
    i=tot_p/vin; print(f"Feed at {vin:>4} V: {i:7.0f} A -> ~{2*i:7.0f} power+ground balls at 1 A/ball")
# Vertical regulator area at current densities seen in IVR/vertical modules
for dens in (1,2,4):
    print(f"Final-stage VR area at {dens} A/mm2: {tot_i/dens:6.0f} mm2 (package B3 = 4,179 mm2)")
for eff in (0.90,0.93,0.95,0.97):
    loss=tot_p*(1/eff-1); print(f"Conversion eff {eff:.0%}: {loss:5.0f} W of regulator heat in/under the package")
# Supersaver end: 0.5 W at 0.6 V = 0.83 A. A 2,500 A regulator bank with 0.1% of rated as quiescent = 2.5 A*Vin...
q=0.0005*tot_i*0.8
print(f"Big bank quiescent if left on (0.05% of rated current at 0.8 V): {q:.2f} W vs 0.5 W Supersaver budget -> must be fully gated; LP Island needs its own small regulators")
