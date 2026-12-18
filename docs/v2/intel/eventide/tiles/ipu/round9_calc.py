"""Media round 9: global-shutter latency, 18-stop sensor figures, call hours vs hub ledger.
Every number in ROUND9-GLOBAL-SHUTTER-DR.md comes from here."""
import math
LINK = 200e9            # camera link, bit/s (IPU transport line)
BPP = 16                # bits per pixel on the link (256-row stripe = 24.6 Mb)
def gs(mp, isp, tail, conv, half_exp, wait):
    stream = mp*1e6*BPP/LINK*1e3          # ms, whole frame out of the logic layer
    return conv + stream + isp + tail + wait + half_exp, stream
print("== 4K120, 24 MP, global shutter, panel scans whole frame in 0.83 ms ==")
for conv in (0.5, 1.0, 2.0):
    for name, w in (("phase-locked", 0.0), ("avg", 0.42), ("worst", 0.83)):
        t, s = gs(24, 0.32, 0.10+0.11, conv, 0.0, w)
        print(f"conv {conv} ms  {name:12s} last row {t:.2f} ms (+0.5 half exposure {t+0.5:.2f})  stream {s:.2f}")
print("== XR, 9 MP, 4 ms exposure ==")
for conv in (0.5, 1.0):
    for name, w in (("phase-locked", 0.0), ("avg", 0.42), ("worst", 0.83)):
        t, s = gs(9, 0.16, 0.20, conv, 2.0, w)
        print(f"conv {conv} ms  {name:12s} {t:.2f} ms  (2 ms exposure: {t-1:.2f})  stream {s:.2f}")
print("== dynamic range ==")
def stops(fw, rn): return math.log2(fw/rn), 20*math.log10(fw/rn)
fw_gs = 2.66*10**(75.5/20)
print(f"Sony 25.2 MP GS: FWC implied {fw_gs:.0f} e-, {stops(fw_gs,2.66)[0]:.2f} stops")
print("IMX490 120000/0.54: %.2f stops, %.1f dB" % stops(120000, 0.54))
rn = 1.2; fw = 2**14*rn
print(f"IPU base sensor: RN {rn} e- -> FWC >= {fw:.0f} e- for 14 stops")
print(f"3 brackets at 2 EV: {math.log2(fw*16/rn):.1f} stops, {20*math.log10(fw*16/rn):.1f} dB")
print(f"seam SNR (switch at 1/4 full well of shorter frame): {math.sqrt(fw/4):.0f} = {20*math.log10(math.sqrt(fw/4)):.1f} dB")
print(f"GS + 3 brackets: {stops(fw_gs,2.66)[0]+4:.1f}; + 4 brackets: {stops(fw_gs,2.66)[0]+6:.1f}")
print("== call hours, hub round 4h draw ==")
for name, mw, wh in (("16in 70 Wh", 800, 70), ("14in 99 Wh", 695, 99)):   # draws from ACTIVE-LEDGER section 2c
    print(name, f"{wh/mw*1000:.0f} h")
