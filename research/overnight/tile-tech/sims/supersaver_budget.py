#!/usr/bin/env python3
"""Supersaver floor check for the X9 599HKX: can the SoC really sit at V1's 0.5 W (and 0.8 W 'reading on the train')?
Every line is labelled: V1 = from a V1 page, DEC = decided V2 number (project memory), A = my assumption."""
items = [
 ("LPE Darkmont cores, mostly idle (A)",                     0.060),
 ("HWTD: root director only, Whisper-class (A; V1 tile is '~2-3 W typical' when busy)", 0.030),
 ("LPNPU + GNA always-on listening (A)",                      0.025),
 ("2DKR sole renderer, 0 Hz between events (A)",              0.005),
 ("Display tile, refresh-on-demand, panel self-refresh (A)",  0.020),
 ("Kache: SRAM hot tier gated, IGZO tiers in retention (A; 34 Gbit x ~1 fJ/bit/s)", 0.001),
 ("FOveros: links dark, copper wake path (V1/DEC)",           0.002),
 ("PSM/Pluton always-on (A)",                                 0.010),
 ("Klangkerne idle (V1 1.8 mW)",                              0.0018),
 ("Killer S1 Wi-Fi beacon listen (A)",                        0.015),
 ("PMIC/VR quiescent + misc (A)",                             0.040),
]
base = sum(w for _, w in items)
print("\n".join(f"{w*1000:7.1f} mW  {n}" for n, w in items))
print(f"{base*1000:7.1f} mW  subtotal without ZAM")
SR = 0.161  # W per 256 GB stack in self-refresh (DEC floorplan round 14 estimate)
for label, factor in [("8 stacks, JEDEC-rate self-refresh", 1), ("+ temp-compensated SR at <=45 C (2x)", 2),
                      ("+ TCSR 4x", 4), ("+ 06E-M long-retention cells 10x", 10), ("+ 06E-M 20x", 20)]:
    z = 8 * SR / factor
    print(f"ZAM {label:42s}: {z*1000:7.1f} mW -> SoC {1000*(base+z):7.1f} mW  {'fits 0.5 W' if base+z<=0.5 else ('fits 0.8 W' if base+z<=0.8 else 'OVER')}")
