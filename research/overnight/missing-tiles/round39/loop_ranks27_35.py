"""Round 39 numbers (A = assumption)."""
L=["# Round 39 numbers\n"]
for mp,fps in ((24,30),(61,30),(201,5)):
    bayer=mp*1e6*2*fps; hexa=bayer*6
    L.append(f"XB4 {mp} MP @ {fps} fps, 16-bit: Bayer {bayer/1e9:.2f} GB/s, Hexa RAW 6-ch {hexa/1e9:.2f} GB/s vs V1 USB tunnel ~2.5 GB/s / tile-tech I1 PCIe tunnel ~8 GB/s (TB5) -> {'USB ok' if hexa<=2.5e9 else ('needs I1' if hexa<=8e9 else 'needs CAM1/TB6-class')}")
open('round39/loop_ranks27_35.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
