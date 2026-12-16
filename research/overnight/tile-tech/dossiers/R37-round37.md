# Round 37: IPU + BionzXR + MFX against physical limits (proposed, research only; not V2)

V1 read first (Tile/IPU, Tile/BionzXR, Tile/MFX; baselines in 13-14). I1-I4, B1+ and R2-IPU-1 (eSRAM as IGZO tiers, already top 10) are not re-proposed. Media, background work and always-on sensing are V1, so none are proposed here.

## Checks (C95, sims/round37_media.*); per-pixel ranges are literature-class assumptions
| Block | V1 figure | Pixel rate | Energy | Verdict |
|---|---|---|---|---|
| BionzXR AV1/AV2 8K240 encode | 18 W peak | 7.96 Gpx/s | 2.26 nJ/px | Holds (real encoders ~0.4-2 nJ/px; AV2 tools heavier) |
| IPU 201 MP, 8-frame HDR, <120 ms | 8.5 W | 13.4 Gpx/s | 0.63 nJ/px | Holds |
| MFX 8K120 decode | 0.6-1.2 W | 3.98 Gpx/s | 0.15-0.30 nJ/px | Holds, but the 0.6 W end sits at the best real decoders |
| IPU->BionzXR 8K240 stream | "direct copper connections" | 119 Gbps | 1.2 mW photonic / ~119 mW copper | Holds |

- Encoder reference traffic is the biggest movable cost: ~119 GB/s, 1.15 W from ZAM.
- MFX's 0.6 W floor at 8K120 is the tightest figure in this group. It needs a decoder at ~0.15 nJ/px, which is the best real silicon today; the 1.2 W end has 2x slack. MFX is on 14A-E (Boltzmann-limited, decided), so the 0.6 W end leans on the decoder design, not the node.

## Items (proposed; each with what must come true)
**R37-1 · Reference frames in Kache, compressed.** BionzXR keeps its reference frames losslessly compressed (standard encoder practice, ~2x) and, during heavy 8K240 encodes, in Kache's SRAM tier: 1.15 W -> ~0.1 W of reference traffic, about 6% of the 18 W peak back for the cores. Must come true: Kache grants ~100-200 MB to the encoder during capture (fits V2 tiers; competes with R34-1/R36-2 residency, so the HWTD arbitrates).
**R37-2 · MFX decode floor route (sizing).** To keep V1's 0.6 W at 8K120: decode straight into the R36-1 compressed scan-out format (no decoded-frame write + re-read). Saves the ~4 Gpx/s × ~2 B write and read (~0.15 W from ZAM), which is the slack the 0.6 W end needs. Must come true: R36-1's VRV2 slice format is accepted as a decoder output target.

## Wording flag (for whoever writes the page; not a product issue)
- V1 BionzXR says "direct copper connections to the IPU 8.2 L3". Under the kept rule that all tile-to-tile data is photonic (copper only for control + power), this link is FOveros 2.0. The numbers favour it (1.2 mW vs ~119 mW). Francis decides the wording.
