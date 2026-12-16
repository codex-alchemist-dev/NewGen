# Round 37: IPU / BionzXR / MFX against physical limits (proposed, research only). Literature ranges = assumptions.
def gpx(w,h,f): return w*h*f/1e9
b=gpx(7680,4320,240); print(f"BionzXR AV1/AV2 8K240 encode: {b:.2f} Gpx/s; V1 18 W peak -> {18/b:.2f} nJ/px (real HW encoders ~0.4-2 nJ/px at 4K60-class; AV2 tools heavier) -> holds")
ref=b*1e9*15*8   # ~15 B/px reference + source traffic (motion search over refs, 10-bit 4:2:0)
print(f"  reference traffic ~{ref/8/1e9:.0f} GB/s: ZAM {ref*1.2e-12:.2f} W, with 2x lossless ref compression {ref*1.2e-12/2:.2f} W, from Kache SRAM tier {ref*0.1e-12:.2f} W")
i=201e6*8/0.12/1e9; print(f"IPU 201 MP, 8-frame HDR in <120 ms: {i:.1f} Gpx/s; V1 8.5 W -> {8.5/i:.2f} nJ/px (ISP ~0.1-0.5 nJ/px per stage set) -> holds")
m=gpx(7680,4320,120); print(f"MFX 8K120 decode: {m:.2f} Gpx/s; V1 0.6-1.2 W -> {0.6/m:.2f}-{1.2/m:.2f} nJ/px (real decoders ~0.1-0.3) -> holds")
s=b*1e9*15; print(f"IPU->BionzXR 8K240 10-bit 4:2:0 stream: {s/1e9:.0f} Gbps -> on FOveros 2.0 at 10 fJ/bit = {s*10e-15*1e3:.1f} mW; copper ~1 pJ/bit = {s*1e-12*1e3:.0f} mW")
