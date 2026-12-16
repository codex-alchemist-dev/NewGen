# 353 · Kept Elementalist docs read for Kept/decided lines (round 317)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

All 23 files under origin/v2-docs gpu/architecture/elementalist/ were scanned for Kept, decided and Francis lines (168 lines), then read in context for the focus rows. Items mapped before (late-warp, overlay planes, latency stamps, MIG partitioning, paged FP4 KV, ZAM base-die logic, GACL formats, Frame-Time Lanes) are skipped. Proposed only; Francis decides.

| Kept item (file:line) | Research row | Effect |
|---|---|---|
| Hardware flip metering on the display tile (api-feature-audit l.51) | D1 | adjacent: flip metering paces frames; D1 picks the panel refresh rate from content velocity for power. Not covered |
| Hardware XeLL: frame scheduling (sleep + VSync alignment) on the display tile (l.60) | D1, DBG1 | D1's governor and XeLL share the display tile's timing; DBG1's Jank Ledger can trigger on XeLL misses. None |
| Direct input path: mouse/controller deltas straight to the display-tile warp unit (l.58) | A7 (XR pose unit) | A7's kHz IMU/VIO pose would feed this same warp path; supports A7's placement, no re-score |
| Frame generation, extrapolation + interpolation, pacing on display tile (l.59) | XB1 | XB1's skip-scan feeder sits after this pacing. None |
| Compressed-resident assets, decompress on L3 fill; engine ~100 GB/s storage + ~1 TB/s per tile (game-compression l.24-28) | ST1b | ST1b reuses this kept engine for Druid-only SKUs; the 1 TB/s on-fill path is Elementalist-sized, so a Druid copy needs only the ~100 GB/s storage path. Supports ST1b's small-area case |
| **Lossless compression on every memory path, ~1.3x** (targets.md l.18; memory NOTES l.22) | **D2** | **partly covered**: if the display tile and 2DKR read through the same compressed path, D2's "one shared compressed-surface format" matters less. **D2 impact 0.3 -> 0.2** (reason on the rank_all.py line) |
| Inline lossless weight decompression for XMX5 (xmx5.md l.17) | C5, C1 | none |
| GRF-L4 backing tier; register-interval prefetch with LPNPU prediction (grf l.7, ipc l.10) | P3 | LPNPU as a GPU predictor is a precedent for HWTD-side NPU scheduling; none |
| Tiered shader compilation; variable wave width; thread compaction | none | none |
| Fabric DVFS ladder capped at 1 Pbps (multi-tile l.15) | DBG1 | timestamp epoch must survive fabric DVFS; consistent, none |
| 8 ZAM stacks with DVFS (targets l.24) | H1, PH1-Z | none beyond r303/r308 |

**Result:** one small re-score (D2 impact 0.3 -> 0.2, bottom of the list). Supports for A7 (kept direct input path to the warp unit) and ST1b (Druid copy needs only the storage-path rate). Top 10 unchanged.
