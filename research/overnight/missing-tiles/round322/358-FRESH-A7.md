# r322 — Freshness pass, rank 44: A7 (Vision & XR pose unit: kHz IMU fusion + VIO)

**Status:** extension. V2 keeps the late-warp engine on the display tile (re-projects with the newest pose before scan-out) and beam-raced slice warp (elementalist/api-feature-audit.md l.56-57). Neither says where the pose comes from. No V2 decision covers IMU fusion or VIO, so A7 is not a duplicate. Proposed, Francis decides. No re-score (value 0.70).

## Trade-off first
On a laptop with a tethered headset, the headset normally runs its own tracking, so A7 only pays off when Eventide drives the headset directly (CRT-VR customers ShallXR / Play For Dream, or a thin "display-only" headset). The cost is an always-on unit on 06E that wakes for every IMU sample (kHz). It must share sensors and power with the LP Island / ISH-class sensor paths rather than add a second always-on block. Eye-tracking hardware is out of scope here (it gets its own future page).

## What is new (2026)
- Qualcomm announced Snapdragon Reality Elite (June 2026) as its flagship XR platform, the successor to XR2+ Gen 2, with up to about 60% more GPU and about 30% more CPU performance in VR gaming; reported as the chip for a next Samsung Galaxy XR. XR silicon keeps tracking/perception close to the display path, which supports A7's idea of feeding the kept late-warp engine from an on-chip pose unit.
- I did not confirm Reality Elite's tracking-block specifics from these results, so no latency figure is claimed.

## Effect on A7
Unchanged. A7 = the pose source for the kept late-warp and slice-warp engines; pairs with CAM1 (shared CSI-2 PHY note, r319) for VIO camera input.

Sources: https://www.qualcomm.com/xr-vr-ar/products/snapdragon-reality-elite ; https://9to5google.com/2026/06/16/snapdragon-reality-elite/ ; https://pcgamer.com/hardware/vr-hardware/snapdragon-reality-elite-chip-aims-for-up-to-60-percent-higher-gpu-performance-up-to-30-percent-increase-in-cpu-performance-in-vr-gaming/ ; origin/v2-docs gpu/architecture/elementalist/api-feature-audit.md l.56-57.
