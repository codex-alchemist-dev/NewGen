#!/usr/bin/env python3
"""2,000 W docked power delivery into the B6c package (58.4 x 71.3 mm, decided layout).
Compare: (a) board VRs deliver core rails (~0.75 V) through package balls; (b) on-package integrated VRs (FIVR lineage) fed at 12 V / 48 V."""
P=2000; area=58.4*71.3
pitch=0.65  # mm BGA pitch (A); ~1 A per ball continuous (A, typical BGA ball current rating)
balls_total=int(area/(pitch**2))
for label,V,eff in [("core rails 0.75 V from board VRs",0.75,1.0),("IVR input 1.8 V (Haswell-FIVR style)",1.8,0.90),("IVR input 12 V",12,0.88),("IVR input 48 V (data-centre style)",48,0.85)]:
    I=P/eff/V
    balls=2*I/1.0   # supply + return
    print(f"{label:38s}: {I:7.0f} A  -> {balls:6.0f} power balls = {100*balls/balls_total:5.1f}% of ~{balls_total} balls")
# IR loss in 1 mOhm-class laptop board path at core current
for I in (2667,1235,190):
    print(f"board path loss at {I} A over 50 uOhm: {I*I*50e-6:6.1f} W")
