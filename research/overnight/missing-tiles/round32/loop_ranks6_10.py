"""Round 32 small numbers (A = assumption)."""
L=["# Round 32 numbers\n"]
# TH1: guard band recovered -> watts at the CPU block (round 23/floorplan: 119 W block, ~45 K rise over dock base at 176 W case)
theta=45/119   # K/W for the CPU block (A, from the r23 / floorplan order of magnitude)
for gb in (3,6):
    w=gb/theta; L.append(f"TH1: recovering {gb} K of between-sensor guard band = ~{w:.0f} W more on a 119 W CPU block ({w/119*100:.0f} %), ~{w/119*100/3:.0f}-{w/119*100/2:.0f} % clock at P~f^2-3 (A).")
# ST4: inline AES-XTS energy vs CPU
for rate,label in ((24e9,'X9 PCIe 6.0 x4 ~24 GB/s'),(4.6e9,'phone UFS 5.0 ~4.6 GB/s (A)')):
    hw=rate*3e-12; cpu=rate*60e-12
    L.append(f"ST4 {label}: fixed-function AES-XTS at ~3 pJ/B (A) = {hw:.3f} W; CPU AES-NI at ~60 pJ/B (A) = {cpu:.2f} W.")
# ST5 crypto-erase time vs overwrite
L.append(f"ST5: crypto-erase = drop one 256-bit key (<1 ms); overwriting 4 TB at 24 GB/s takes {4e12/24e9/60:.1f} min.")
open('loop_ranks6_10.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
