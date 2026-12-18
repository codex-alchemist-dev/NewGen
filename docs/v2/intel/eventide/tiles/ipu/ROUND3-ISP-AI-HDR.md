# IPU 8.2 · round 3: ISP throughput and energy per pixel, AI denoise, HDR merge · PROPOSED

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

Status: PROPOSED, for coordinator review. Follows V1: the eight-stage pipeline, LPNPU scene AI, 201 MP input and the 8.5 W active figure all stay. Everything here adds figures to V1 stages; nothing changes a stage.

## 1. Anchors used (read this round; abstract or summary level)

| Anchor | Figure | Derived energy per pixel | Source |
|---|---|---|---|
| Industry ISPs | 130–185 mW at 1.2 MP × 45 fps (54 Mpx/s) | 2.4–3.4 nJ/px | arXiv 1705.04352 (citing its ref. 40) |
| Simulated ISP (Hegarty et al.) | 250 mW at 1080p60 (124 Mpx/s) | 2.0 nJ/px | arXiv 1705.04352 |
| ISP stage cost (software profile) | Denoise needs "more than two orders of magnitude more dynamic instructions" than other stages | Denoise dominates | arXiv 1705.04352, Table 2 |
| Image sensor energy | "around 6 - 8 mJ/MP" (3 mJ/MP best) | 3–8 nJ/px (sensor, not ISP) | MobiSys 2013, image sensing energy |
| MIPI CSI-2 link | about 100 pJ per byte | 200 pJ/px at 16-bit | CamJ, arXiv 2304.03320 (citing Liu et al. 2022) |
| Deep RAW denoise on mobile | about 70 ms per megapixel on Snapdragon 855 | n/a | arXiv 2010.06935 |
| Real-time RAW-to-RAW denoise | 4K/8K at 30 fps, < 33 ms per frame, < 250 mA | n/a | CVPR 2026 poster 37087 |

The ISP anchors are older-node parts. They set the order of magnitude (about 2–3 nJ/px), not the 06E figure.

## 2. V1-derived all-in figure

- V1: 8.5 W active. At the IP-1 full-quality rate (201 MP × 10 fps = 2.01 Gpx/s), that is **4.2 nJ/px all-in** (ISP, memory, AI, I/O).
- This is the ceiling the stage budget below has to fit under.

## 3. ISP fixed-function energy per pixel, by stage (IP-10)

Proposed stage budget on 06E. Shares follow the anchor finding that noise reduction is the largest stage.

| V1 stage | Budget (pJ/px) |
|---|---|
| 1 RAW sensor input (black level, defect, linearise) | 20 |
| 2 Demosaic and white balance | 60 |
| 3 Multi-frame HDR tone mapping (per output pixel) | 150 |
| 4 Multi-band noise reduction (fixed function) | 150 |
| 5 Lens distortion correction (warp) | 50 |
| 6 LPNPU scene classification | on LPNPU, see §4 |
| 7 Colour grading and output scaling | 70 |
| 8 Encode and output (write to the BionzXR link) | 100 |
| **Total, fixed function** | **600 pJ/px** |

- 600 pJ/px is 3.3× below the 2.0 nJ/px 1080p60 anchor. Basis: node scaling from older anchors to 06E. That ratio is an assumption, not a measured node factor.
- Power at the budget:

| Load | Pixel rate | ISP power at 600 pJ/px |
|---|---|---|
| 201 MP × 10 fps (full quality) | 2.01 Gpx/s | 1.21 W |
| 24 MP × 30 fps | 0.72 Gpx/s | 0.43 W |
| 4K60 video | 0.50 Gpx/s | 0.30 W |
| One IP-1 lane at full rate | 0.60 Gpx/s | 0.36 W |

- At full quality the fixed-function ISP uses 1.21 W of V1's 8.5 W. That leaves 7.3 W for memory, AI and I/O.

## 4. AI RAW denoise on the LPNPU (IP-11)

V1 stage 4 is "Wavelet and frequency-domain denoising"; V1 also says the pipeline is "AI-assisted". IP-11 adds an AI RAW denoise pass on the LPNPU beside the fixed-function NR. It is an addition, not a replacement.

- LPNPU (V1): 88 TOPS at under 1.4 W → 15.9 fJ per op (1.4 ÷ 88 × 10¹²).
- Network size: **1,000 MAC per pixel (2,000 ops/px)**. This is an assumption for a lightweight RAW denoise network; no per-pixel MAC count was read this round.
- Energy: 2,000 × 15.9 fJ = **32 pJ/px**.

| Load | Ops per second | Share of LPNPU | Power | Per-frame time at full LPNPU |
|---|---|---|---|---|
| 24 MP × 30 fps | 1.44 Tops/s | 1.6% | 23 mW | 0.55 ms |
| 8K60 video (1.99 Gpx/s) | 3.98 Tops/s | 4.5% | 63 mW | 0.75 ms per 33 MP frame |
| 201 MP × 10 fps | 4.02 Tops/s | 4.6% | 64 mW | 4.6 ms per 201 MP frame |

Sensitivity at 10,000 MAC/px (10× larger network): 24 MP × 30 fps 230 mW; 201 MP × 10 fps 640 mW and 46 ms per frame. Both still fit the LPNPU and the 8.5 W.

Reference point: the 2020 mobile result (70 ms per megapixel) would take 1.7 s for a 24 MP frame. The CVPR 2026 work runs 4K/8K at 30 fps under 33 ms per frame within 250 mA. The IP-11 figures sit in the range that recent mobile work reports as real-time.

Data movement: IPU and LPNPU are both on 06E. Frame traffic at 2.01 Gpx/s, 16-bit, in and out, is 8.0 GB/s on-die.

## 5. HDR merge (IP-12)

V1 stage 3: "Alignment and fusion of exposure brackets; local and global tone operators preserve shadow and highlight detail."

- Dynamic range: the V1 BionzXR lineage cites "14-stop dynamic range" for the α1 era. Three brackets at 2 EV spacing add 2 × (3 − 1) = 4 stops. **Merged output: 18 stops.** Two brackets at 2 EV: 16 stops.
- Video throughput (24 MP, 30 fps output):

| Mode | Input pixel rate | Lanes at 0.6 Gpx/s |
|---|---|---|
| 3-exposure HDR | 3 × 0.72 = 2.16 Gpx/s | 4 (3.6 needed) |
| 2-exposure HDR | 2 × 0.72 = 1.44 Gpx/s | 3 (2.4 needed) |

- Energy: 150 pJ per output pixel (stage 3 budget). At 24 MP × 30 fps: 108 mW.
- Capture window: three sub-exposures inside one 33 ms frame need sensor readout at 90 fps or faster. That is a camera-side figure.
- Stills: a 201 MP three-frame bracket is 603 MP of input. At four lanes (2.4 Gpx/s) the merge takes 0.25 s.
- Alignment: motion search on a quarter-scale pyramid, included in the stage 3 budget.

## 6. Open items

1. The 600 pJ/px stage budget rests on an assumed node ratio from older-node anchors. A 06E ISP energy figure would settle it.
2. The 1,000 MAC/px network size is assumed. A read MAC count from a current RAW denoise network would settle it; the sensitivity row shows 10× is still affordable.
3. The 14-stop base comes from the V1 lineage text, not from the camera that is attached.
4. The 90 fps sub-exposure readout is a camera requirement, not an Eventide one.

## Sources

- arXiv 1705.04352, "Reconfiguring the Imaging Pipeline for Computer Vision": https://arxiv.org/pdf/1705.04352
- MobiSys 2013, image sensing energy: https://cse.buffalo.edu/~wenyaoxu/courses/spring2019/mobisys13_image_sensing_energy.pdf
- CamJ, arXiv 2304.03320: https://ar5iv.labs.arxiv.org/html/2304.03320
- Practical Deep Raw Image Denoising on Mobile Devices, arXiv 2010.06935: https://arxiv.org/abs/2010.06935
- CVPR 2026 poster 37087: https://cvpr.thecvf.com/virtual/2026/poster/37087
