"""Round 41: loop on ranks 46-59 (items never looped before). (A) = assumption.
V1 inputs: LPNPU 88 TOPS, <1.4 W peak (Tile_LPNPU); I/O tile 'Intel 2.5GbE, 802.3bz, x1 PCIe Gen 3' (Tile_IO);
IPU 'Per-Scene Denoising' multi-band NR (Tile_IPU); IPU video path 40 ms (tile-tech I4 note)."""
L=["# Round 41 numbers\n"]
# CAM5 per-pixel video denoise on LPNPU-class silicon (round 8 sizing 20-50 kOP/px)
px=3840*2160; fps=60
lp_tops,lp_w=88,1.4
for kop in (20,50):
    tops=px*fps*kop*1e3/1e12
    w=tops/lp_tops*lp_w
    L.append(f"CAM5 4K60 @ {kop} kOP/px: {tops:.1f} TOPS = {tops/lp_tops*100:.0f} % of LPNPU, ~{w:.2f} W at V1 LPNPU efficiency ({lp_tops/lp_w:.0f} TOPS/W)")
frame_ms=1000/fps
L.append(f"CAM5 latency: one pipelined frame = {frame_ms:.1f} ms; fits the 40 ms video path if classic stages stay under {40-frame_ms:.1f} ms (A). Tile-tech I4 (full learned demosaic+denoise) stays stills-only.")
# A8 Ethernet vs V1 2.5GbE
for name,gbps in (("V1 2.5GbE",2.5),("10GbE",10),("100GbE RDMA",100),("400GbE RDMA",400)):
    L.append(f"A8 {name}: {gbps/8:.2f} GB/s; 2 TB ZAM checkpoint over it: {2048/(gbps/8)/60:.1f} min")
# C7 narrowed: flops only (SRAM retention covered by tile-tech L1/K4/R2-IPU-1; 06E has kept Vault Ferro NV flops)
for name,mbit in (("04A CPU tile state (A)",4),("E1080 regs outside GRF (A)",8)):
    L.append(f"C7 {name}: {mbit} Mbit of flop state; at ~1 pJ/bit MRAM write (A) save = {mbit*1e6*1e-12*1e6:.0f} uJ per power-cut")
# H2: Atom has no ZAM (V1), so Z3 never reaches it; H2 is the only near-memory decode route there
L.append("H2: Atom/Atom Ultra and Core i500 have no ZAM (V1 SKU pages), so tile-tech Z3 cannot reach them; H2 stays the only near-memory decode route for those families (r18: Atom 8B 21 -> 42-83 tok/s).")
out="\n".join(L); open('round41/loop_ranks46_59.out','w').write(out+"\n"); print(out)
