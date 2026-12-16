# Round 42: CPU-core hotspot density at V1 turbos (proposed, research only). Assumptions marked (A).
import math
area_n3b=4.4; area=area_n3b*13/85*1.25   # Solar Eclipse logic on 04A (fp.py shrink) + 25% overhead
print(f"Solar Eclipse core on 04A: ~{area:.2f} mm2 (fp.py: 4.4 mm2 N3B x 13/85 x 1.25)")
p_ref=30.0   # (A) Lion-Cove-class single core at ~5.7 GHz on N3B, W
for f,V in ((6.0,1.15),(6.5,1.20),(10.0,1.40)):   # (A) V/f points; 10 GHz = V8 burst clock
    p=p_ref*0.08/0.33*(f/5.7)*(V/1.10)**2
    dens=p/area
    a=math.sqrt(area)*1e-3
    for k,lab in ((120,"Si"),(1500,"CVD diamond spreader")):
        R=1/(math.sqrt(math.pi)*k*a)
        print(f"  {f:4.1f} GHz @{V} V: {p:5.1f} W, {dens:5.1f} W/mm2; spreading rise through {lab:22s} {p*R:5.1f} K")
tau=(math.sqrt(area)*1e-3)**2/7.3e-5
print(f"Hotspot thermal time constant (a^2/alpha, Si): {tau*1e3:.0f} ms  vs V1 V8 burst window 8-40 ms")
