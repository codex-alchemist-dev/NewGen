# Round 192: A7 second pass (vision & XR pose unit: kHz IMU/VIO)

> **Update (round 246):** Third pass: Play For Dream's Dream X (Jun 2026) runs Qualcomm Snapdragon Reality Elite, so the reach caveat is now G. A7 reach = Eventide laptops/handhelds driving tethered CRT-VR, plus any first-party Atom headset. No re-rank. See round246/276-A7-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 46, value 0.70, conf 0.7. Status N. r137 estimate: 4-8 mm2 on 06E (A, no published block area).

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for IMU, VIO, SLAM, 6DoF, head pose and visual-inertial. **Zero hits** (count printed in this round's run). r137 stands: V1 has head-motion **consumers** (BionzXR VRV2 predictive interpolation, XeLL Pro+ hardware frame warp) but no block that **measures** pose. G.

## New evidence: Navion (G)
"Navion: A 2mW Fully Integrated Real-Time Visual-Inertial Odometry Accelerator" (Suleiman, Zhang, Carlone, Karaman, Sze; MIT; JSSC 2019; arXiv 1809.05780):
- 65 nm CMOS, **2 M NAND2-equivalent gates**, **854 kB on-chip SRAM** (cut 4.1x from 3.47 MB).
- Stereo VIO at 752x480. **2 mW** average at 20 fps; **24 mW** at peak (up to 171 fps).
- **IMU up to 52 kHz**.
- Trajectory error 0.28 % vs 0.22 % for Xeon software.

## Scaling to Eventide (A, my arithmetic)
- Logic: 2 M gates at a modern-node ~0.05 µm2/gate is **~0.1 mm2**. SRAM: ~7 Mbit at ~0.03 µm2/bit with overhead is **~0.3-0.4 mm2**. So one Navion-class engine is ~0.5 mm2.
- XR needs more than a drone: 4-6 tracking cameras at ~1-2 MP and higher rates, i.e. roughly 4-10x the pixel throughput. That gives **~2-5 mm2**, inside r137's 4-8 mm2 and possibly below it.
- Power: 2-24 mW at 65 nm scales to **single-digit mW** on 06E. That means A7 can run always-on in a headset without touching the HNPU.
- A kHz IMU (r137 A) is grounded as feasible: Navion's front end takes up to 52 kHz.

## What it changes
- The area and power assumptions move from pure A to **A anchored on a G silicon datapoint**. The cost line (2.0) looks pessimistic, but I keep it because XR camera count and resolution are not set and r137's reach caveat (headset makers choose their own SoC) still dominates.
- **No re-rank.** Value is limited by reach, not by cost.

## Rule (proposed, unchanged in scope)
- A7 = head/world pose + depth only (no eye tracking, no passthrough MR: project rule).
- Navion-class front end (feature detect/track) plus a small back end (sliding-window optimiser) on 06E beside IPU/LPNPU.
- It feeds V1's VRV2 interpolation and XeLL Pro+ warp, and is power-gated on laptops and phones.

## Still open
- XR tracking camera count and resolution (sets the 2-5 mm2 range).
- Whether a CRT-VR customer (ShallXR, Play For Dream) would use Eventide.
