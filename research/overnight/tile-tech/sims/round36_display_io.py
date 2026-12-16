# Round 36: Display + I/O against physical limits (proposed, research only)
def W(bps,pj): return bps*pj*1e-12
cases={"16K@1200Hz 96-bit (V1 max)":(16384*9600,1200,96),
       "8K@240Hz 30-bit (internal laptop-class)":(7680*4320,240,30),
       "4K@120Hz 30-bit (battery panel)":(3840*2160,120,30)}
print("Scan-out read + link, raw vs 6:1 compressed (ZAM 1.2 pJ/bit; Kache SRAM ~0.1; copper PCIe6 PHY ~5 pJ/bit; CPO optical ~1.5 pJ/bit; assumptions)")
for n,(px,hz,b) in cases.items():
    raw=px*hz*b
    for cr,lab in ((1,"raw"),(6,"6:1")):
        bits=raw/cr
        print(f" {n:40s} {lab:4s} {bits/1e12:6.2f} Tbps | read ZAM {W(bits,1.2):6.2f} W  Kache {W(bits,0.1):5.2f} W | link Cu {W(bits,5):6.2f} W  optical {W(bits,1.5):5.2f} W")
# VRV2 encode/decode on the display tile if frames arrive raw
gpx=16384*9600*1200/1e9
print(f"\n16K1200 pixel rate {gpx:.0f} Gpx/s; encoder at ~10 pJ/px (assumption) = {gpx*1e9*10e-12:.1f} W; decode similar")
print(f"TB6 4 ports x 240 Gbps boost x 5 pJ/bit = {W(4*240e9,5):.1f} W; x 1.5 pJ optical = {W(4*240e9,1.5):.1f} W")
