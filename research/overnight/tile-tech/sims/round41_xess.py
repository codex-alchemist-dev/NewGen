# Round 41: XeSS/XeFG memory traffic + time budget (proposed, research only). Bytes per pixel are assumptions.
for name,px,hz,render in (("4K@240 from 60",8.3e6,240,60),("4K@1200 from 120",8.3e6,1200,120),("16K@1200 from 120",157e6,1200,120)):
    gen=hz-render
    per_gen=px*(2*8+4+8)    # read 2 FP16 frames + motion/depth 4 B + write FP16 output
    bw=gen*per_gen
    print(f"{name:20s}: {gen:5d} gen/s, {bw/1e9:7.0f} GB/s -> ZAM {bw*8*1.2e-12:5.1f} W, Kache {bw*8*0.1e-12:5.2f} W; slot per generated frame {1e3/hz:.2f} ms")
print("V1 XeSS on HNPU '~0.5-1.2 ms per frame' fits a 120 fps render (8.3 ms) easily; at 1200 Hz the per-output slot is 0.83 ms, so generation must be pipelined on XMX5 (kept), not on the HNPU.")
