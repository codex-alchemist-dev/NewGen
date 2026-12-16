# Round 36: Display + I/O speculation loop against physical limits (proposed, research only; not V2)

V1 read first (Tile/Display, Tile/IO; baselines in dossier 15-16). DS1-DS4 and IO1-IO5 are not re-proposed. This round sizes them and adds what the numbers expose.

## Limits (C94, sims/round36_display_io.*)
Energies are assumptions: ZAM 1.2 pJ/bit (decided), Kache SRAM ~0.1, copper PCIe 6 PHY ~5 pJ/bit, co-packaged optics ~1.5 pJ/bit, codec ~10 pJ/px.
| V1 16K@1200Hz 96-bit | Raw 18.1 Tbps | 6:1 compressed 3.0 Tbps |
|---|---|---|
| Scan-out read from ZAM | 21.7 W | 3.6 W |
| Scan-out read from Kache | 1.8 W | 0.3 W |
| Link on copper (iDP over PCIe 6) | 90.6 W | 15.1 W |
| Link optical (DS4 iDP-O) | 27.2 W | 4.5 W |
| VRV2 encode on the display tile | 1.9 W | n/a |
- Laptop-class panels (8K240, 4K120) are tiny: under 0.3 W raw from ZAM. The V1 maximum is the only hard case, and it is a docked case.
- V1's 16K@1200Hz is reached with: 6:1 VRV2 (already noted in 15-16), DS4 optical link (4.5 W vs 15 W copper), and the frame source in Kache or compressed in ZAM.
- TB6 at 4 × 240 Gbps boost: 4.8 W on copper PHYs, 1.4 W optical.

## Items from this loop (proposed; each with what must come true)
**R36-1 · Compressed-domain scan-out.** The rendering GPU writes its final frame straight in the VRV2 display profile (DS3's slice codec), and the display tile forwards slices to the link without decode/re-encode. This cuts the scan-out read 6x (21.7 -> 3.6 W from ZAM) and removes the ~1.9 W display-tile encoder. Must come true: VRV2 slices are randomly addressable as a render-target format (precedent: Arm AFBC and Intel CCS scan out compressed framebuffers, but only internally, not as the link format). Conflict, stated plainly: kept late-warp / beam-raced slice warp need decoded pixels. When warp is active (VR), the display tile decodes, warps and re-encodes only the slices being warped; that costs the encoder on those slices.
**R36-2 · Scan-out from Kache for the docked maximum.** At 16K@1200Hz, a compressed 16K frame is ~0.4 GB double-buffered; pinning it in Kache (as R34-1 does for 2D layers) drops the read to 0.3 W. Must come true: Kache allocates ~0.8 GB to the display while docked (fits V2 SRAM+IGZO tiers; tight in V1's 4 GB alongside BVH residency).
- I/O note: IO2 Dock Light Port is the route for TB6 boost and iDP together: one photonic port at ~1.5 pJ/bit carries 3 Tbps iDP + 0.96 Tbps TB6 for ~6 W instead of ~20 W on copper.
