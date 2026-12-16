# Round 266: kept-decision reconciliation, next 5 (A7, CAM5, C7, C4, H2)

Research only. Read-only check against origin/v2-docs. All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| A7 vision & XR pose unit (kHz IMU/VIO) | Kept late-warp engine on the display tile (Elementalist api-feature-audit l.56) | Pose estimation that feeds the kept warp. Warp is already stripped from A7 | none |
| CAM5 per-pixel night-video denoise | V1 IPU Per-Scene Denoising; kept IPU 8.2 on 06E | Per-pixel raw video denoise on top of the V1 per-scene stage | none |
| C7 NV flop state for non-06E tiles | Kept ferroelectric NV flops on 06E (Dec 15 22:32; 06E DECISIONS l.54); 04A RELIABILITY.md l.82 says "Ferroelectric NV flops: not used on 04A" | Extending the 06E NV flops to 04A and 14A-E tiles. Because 04A explicitly does not use them and nodes are LOCKED, this is a post-lock change that needs Francis's go-ahead. Wording: HZO (r248), not MRAM | none |
| C4 = tile-tech IO3 | Merged (r41) | Handled in tile-tech IO3 | n/a |
| H2 LPDDR6-PIM in the MC | Kept one MC tile on 14A-E (2 ZAM ctrls + DDR ctrl); V1 Atom LPDDR6X | PIM command support in the kept DDR controller (Atom/LPDDR SKUs) | none |

## Result
- No re-scores. Top 10 unchanged.
- C7 is now a node-lock question for Francis (04A docs state NV flops are 06E-only). Display title kept for traceability; the mechanism is HZO, per r248.
