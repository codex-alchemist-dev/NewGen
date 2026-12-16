# Round 137: A7 assumption audit (vision & XR pose unit: kHz IMU/VIO; warp already kept)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: A7 (01-CATEGORY-A line 62, narrowed later), rank 46: a small vision unit on 06E beside IPU and LPNPU that fuses kHz IMU with camera VIO to produce head pose and depth, feeding the warp stages V1 already has. Estimate 4-8 mm2 (A).
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** for IMU, VIO, SLAM, 6DoF, head pose, reprojection: **no hits** ("pose" hits are "purpose"). G.
- V1 already has two **consumers** of head pose:
  - Tile/BionzXR: "VRV2 adds predictive frame interpolation for head motion compensation, reducing perceived motion-to-photon latency even further" (8K120 stereo, encode <6 ms @1080p120). G (verbatim).
  - Hub: "XeLL Pro+ ... Anti-latency system with hardware frame warp. Reads mouse and controller input at the hardware level, shifts the completed frame". G (verbatim).
  - Elementalist: "VR stereo BVH caching". G.
- Consequence: V1 predicts and compensates head motion but names no block that **measures** it. A7 is the missing source for those consumers. Extension, not re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Apple Vision Pro R1: "12-millisecond photon-to-photon latency", 256 GB/s memory bandwidth, paired with the M5 chip | G | apple.com Vision Pro specs |
| Qualcomm XR2 Gen 2: 10 concurrent cameras; "12ms video see through latency"; "dedicated XR acceleration blocks" for hand/head/controller tracking, depth, 3D reconstruction | G | qualcomm.com XR2 Gen 2 |
| Intel's own lineage: Movidius Myriad X (stereo depth, SHAVE vector cores), RealSense D4 vision processor | G (round 1) | round 1 |

Both shipping XR leaders put tracking in a **dedicated block**, not the big NPU or GPU. That supports A7's premise.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| kHz IMU rate | A | Typical XR IMUs run ~1 kHz (A, not re-fetched) |
| 4-8 mm2 on 06E | A | No R1/XR2 block area published |
| Doing SLAM on HNPU "wastes the big NPU and adds latency" | A | Consistent with Apple/Qualcomm choosing dedicated blocks (G), not measured |
| Reach: tethered or integrated headsets with CRT-VR panels (ShallXR, Play For Dream are customers) | G (memory: customers) / A (they'd use Eventide) | Headset makers choose their own SoC |

## 4. Trade-offs (up front)
- Reach is narrow unless headset makers pick Eventide; for laptops/phones the unit is idle silicon (power-gated). A.
- Scope discipline: CRT-VR is panel tech only and eye tracking gets its own future page; A7 must stay **head/world pose + depth**, not eye tracking and not passthrough MR features. G (project rule).
- Overlap with A2 (sensor I/O, batching into GNA, audited r109): A2 handles low-rate sensors; A7 is the kHz pose path. Keep them separate. A.

## 5. Ranking
Kept at **0.70** (rank 46). Precedent supports a dedicated block (0.7 confidence holds); reach depends on headset makers. No change to rank_all.py.

> **Update (round 192):** Navion (MIT, JSSC 2019): 65 nm, 2 M gates + 854 kB SRAM, 2-24 mW stereo VIO, IMU up to 52 kHz. Scaled, that is ~0.5 mm2 per engine and ~2-5 mm2 for XR camera counts (A), at single-digit mW. No re-rank (reach-limited). See round192/203-A7-SECOND-PASS.md.
