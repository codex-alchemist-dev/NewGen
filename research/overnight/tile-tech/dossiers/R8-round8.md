# Round 8: top 10 on the undocked case (176 W, Tj max 105 °C, V1)

Status: all items PROPOSED (Francis decides). Same top 10 as INDEX, re-scored off the dock.
Inputs: B6c floorplan existing 176 W results (round13 thermal.json, laptop VC cooling):
perf175_cpu 167.5 W -> peak 89.1 °C; perf175_gaming 166.7 W -> peak 83.5 °C. Headroom to 105 °C = 15.9 K (CPU) / 21.5 K (gaming).
Analytic: sims/round8_battery.py (+ .out.txt). HotSpot r8_g175_* runs were still going at write time; numbers below use the
floorplan baseline plus ~0.28 K/W (49 K rise per 175 W) for added heat. Marked (est) where so.

| # | Item | Off-dock value | Case tag |
|---|------|----------------|----------|
| 1 | R4-5 on-package regulator (IVR) | At 175 W the board path is only 233 A, 2.7 W loss. An 88% IVR would ADD 23.9 W (+6.7 K est, peak ~95.8 °C); 97% adds 5.4 W (+1.5 K). Off-dock it only buys fast per-tile DVFS. New sub-proposal: **IVR bypass** below ~300 W (board VR feeds tiles directly, IVR idles). | dock |
| 2 | R4-4 Supersaver floor (06E-M retention) | Core of the 0.5-5 W V1 Supersaver promise: 8 stacks SR 1.29 W -> ~0.34 W with ≥10x retention. Irrelevant at 2 kW. | battery |
| 3 | R2-ZAM-1 refresh scheduling | ZAM runs cool undocked (no 42 TB/s peak), refresh loss ~10% band only; value appears at hot ZAM. | dock |
| 4 | F1 Wavelength Follow + Still Rings | Keeping 31,250 rings parked for µs wake: heaters 106 W, undercut 15.6 W, athermal+NV trim 0.06 W. Without it the fabric cannot stay "warm" on battery at all. | both (battery-critical) |
| 5 | A1 V8 Redline firing order | V1: V8 HyperBOOST "requires external PSU + cooler". No off-dock use. | dock |
| 6 | N2 Draft & Verify (tree) | 8B INT4 assistant: 4.8 -> 1.0 mJ/token from Kache, 38.4 -> 8.1 from ZAM. Matters most on battery (energy), also lifts dock throughput (C38). | both (battery-led) |
| 7 | T2/R5-2 Ledger fast path | Latency under bursts holds at any power; small energy win from fewer director wakes. | both |
| 8 | S1 Wave Lane + Schroeder | ARD Wave Lane ~28 mW at 500 Hz: fits battery audio budget; same on dock. | both |
| 9 | R5-1 Event Overlay | Display-direct update path (22-38 mW at 4K60 decode, C25) lets the GPU stay asleep for cursor/text changes: biggest on battery. | both (battery-led) |
| 10 | R2-IPU-1 eSRAM as IGZO | 1.25 GB SRAM idles at 1.3-12.8 W vs ~µW IGZO; camera-on video calls on battery. | battery |

## Findings
1. **Only three of the top 10 are dock-only** (IVR, ZAM refresh scheduling, V8 Redline). Four are battery-led (Supersaver floor, rings, Draft & Verify, IPU IGZO); the rest help both.
2. **New conflict:** an always-in-path IVR costs 5-24 W and 1.5-6.7 K undocked where the board VRs are already fine. Proposed fix: IVR bypass mode under ~300 W, so the dock gain stays and the laptop pays nothing. Check: needs a bypass switch per tile rail (series R ≤ ~0.05 mΩ to beat the IVR loss at 233 A).
3. 176 W headroom (15.9 K at the CPU-heavy case) is large enough that none of the battery-led items are thermally gated; they are energy items.
4. Observation only (not my file): the floorplan's battery15 scenario gates ZAM to 1 stack, which conflicts with Francis's never-gate rule; R4-4 (retention) is the route that keeps all 8 stacks in self-refresh.

## HotSpot confirmation (B6c, laptop VC cooling, grid 32; sims/r8_hotspot/*.json)
| Case | Total W | Peak °C | Compute | GPU | ZAM |
|---|---|---|---|---|---|
| r8_g175_base (board VRs) | 169.1 | 82.9 | 82.8 | 82.0 | 79.2 |
| r8_g175_88 (IVR 88%) | 194.1 | **90.3 (+7.4 K)** | 90.1 | 89.3 | 85.7 |
| r8_g175_97 (IVR 97%) | 174.7 | **84.6 (+1.7 K)** | 84.4 | 83.7 | 80.7 |

These confirm the estimates (+6.7 K / +1.5 K). All three cases stay under 105 °C, so the IVR off the dock is an energy and battery-life cost (5.6-25 W), not a thermal limit. The IVR-bypass proposal stands. Grid 32 vs the floorplan's grid 64 baseline (83.5 °C gaming) agrees within ~0.6 K.
