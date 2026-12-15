# IPU 8.2 (Intel 14A-E in V1, 06E in V2): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "201 Megapixels. Zero Compromise."
- "Professional image acquisition, AI-assisted scene classification, and native Sony integration in a single tile."
- Badges: "201 MP Max Resolution", "Thunderbolt 5", "Native Sony TB5", "8 Stages ISP Pipeline Depth", "AI-Assisted LPNPU Scene AI", "Intel × Sony Semiconductor"
- "Eight-stage photographic processing pipeline optimized for Sony α-series native workflows."
- "Sub-100ms End-to-End" / "Raw frame ingestion to processed output: <85 ms for 24 MP at full quality."
- "Manufacturing Node: Intel 14A-E (Lunar Lake / Meteor Lake era)"

## Kept decisions
- IPU is 06E, beside BionzXR. V1 says 14A-E. Kept decision wins (see OPEN-QUESTIONS Q2).

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| I1 | Node "Intel 14A-E (Lunar Lake / Meteor Lake era)" | CHANGED | 06E kept. Also "Lunar Lake / Meteor Lake era" is a historical label, drop it |
| I2 | "201 MP" max sensor, 16-bit RAW | PROPOSED (awaiting Francis) | Verify against Sony's published sensor list before it appears on a page |
| I3 | "1 GB eSRAM (LUT storage, AI models)" on die | PROPOSED (awaiting Francis) | At SRAM density 1 GB is on the order of 100+ mm2 on its own. Does not fit a 06E tile. Move LUTs and models to ZAM |
| I4 | "256 MB SRAM (frame buffers)" | PROPOSED (awaiting Francis) | 256 MB frame buffer on die is also large. Check against tile area |
| I5 | "8.5 W active / 0.3 W standby" | KEEP (S) | |
| I6 | "<40 ms" LPNPU scene inference; "<85 ms" 24 MP, "<120 ms" 201 MP | KEEP (S) | Latency budgets need a test |
| I7 | "Thunderbolt 5 native; USB 3.2 Gen 2x2 (20 Gbps) tunneling" | KEEP | Electrical at the package edge (rule 1 in tile-mosaic.md) |
| I8 | "Sony FCI" metadata protocol | PROPOSED (awaiting Francis) | Confirm name and licence with Sony before publishing |
| I9 | "α1 II, α1R, FX3, FX6 MK II, α8R" tether list | PROPOSED (awaiting Francis) | Confirm each model name before publishing |
| I10 | "Sony and Intel co-optimize these models annually" | KEEP (S) | |
| I11 | "Output: H.265, VP9" encode | KEEP | BionzXR codec path overlaps. Make IPU the ISP, BionzXR the encoder |
| I12 | "Sub-40 ms video pipeline latency" | KEEP (S) | |

## Surpass list
1. 8-stage ISP on one tile with LPNPU scene AI in the loop (G as a design; S as a product).
2. Sony lineage: BIONZ-family imaging heritage, one tile for ISP and tether (G for the lineage, S for the tile).
3. Photonic link from IPU to BionzXR encoder, so raw frames skip the package bus (S).
4. Per-lens profile learning stored locally (G-style: lens profile databases exist in Sony and third-party software).

## Open items
- I3 changes the IPU area story. Coordinator needs the 06E IPU area to re-check the floorplan.

## V1 verbatim additions (audit item 4)
- Lens support: "Sony E-mount, RF-mount, PL-mount via LUT; 200+ factory profiles included".
## Record
- V1 canon: "1 GB eSRAM (LUT storage, AI models)" stands as the record. The proposed move to ZAM awaits Francis (Q21). The 06E kept decision is unchanged.
