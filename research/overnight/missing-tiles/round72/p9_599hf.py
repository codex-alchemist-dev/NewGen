# Round 72: Start-here set on the P9-599HF phone (V1 SKU page: Atom, 9 cores, 28 GB LPDDR6X-9800 on package,
# ~8 MB SRAM, no ZAM, no Kache, 18.5 Wh; Supersaver 0.05 W, Efficiency 0.3 W fanless on battery).
wh=18.5; ss=0.05
# LPDDR6 (JEDEC JESD209-6, per Power Systems Design): BL24 on a 12-bit sub-channel = 288 bits = 256 data + 32 overhead
# ("masking, ECC, and EDC"); the host-usable share of those 32 bits is not public (A).
tag_per_32B=16*32/64
print(f"B1 needs {tag_per_32B:.0f} tag bits per 32 B access; LPDDR6 carries 32 overhead bits per 256 data bits (split not public)")
print(f"fallback: tag carve-out in LPDDR6X = {28*16/512:.2f} GB of 28 GB (3.1 %) + a small on-die tag cache")
bw=9.8e9*96/8*256/288   # (A) 4 x 24-bit channels
print(f"LPDDR6X-9800 (A: 4 x 24-bit): ~{bw/1e9:.0f} GB/s; DBG1 at 1 GB/s = {1e9/bw*100:.1f} %; 256 MB carve-out = {0.25/28*100:.1f} % of memory, armed only")
cs=74*9/372; scans=cs/0.2; e=scans*0.2*1.0   # (A) 1 W per Atom core under IFS stress
print(f"MF1: {cs:.1f} core-s/day, {scans:.0f} scans, {e:.1f} J = {e/3600/wh*100:.4f} % of pack (run while charging)")
print(f"A2 standby 0.05 mW = {0.05e-3/ss*100:.2f} % of Supersaver; Start-here set standby +0.05 mW total (r45/r60)")
print("Kache/IGZO refresh: n/a (no Kache). Q17 chipkill ZAM: n/a (no ZAM). TH2: skin/TIM monitor only, no dock pad, no ping in standby.")
