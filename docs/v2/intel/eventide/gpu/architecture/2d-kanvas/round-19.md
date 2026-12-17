# 2D Kanvas V2 round 19: the external-monitor desktop day

> **File status (Dec 17):** current.

All items are PROPOSED. Arithmetic: `round-19-calc.py` (run with `python3 -I`).

**Inputs.**
- Compositor models are round 17's.
- Display side is from the Display tile's round 8 (E1–E4, its own estimates): DSC at 8 bpp from 30-bit, display memory reads at 5 pJ/bit, and the PHY at the trained DSC link for the mode (E2): 4K144 ≈ 40 mW, 8K60 ≈ 60 mW.
- DSC encode of damaged slices is 3 pJ/px (estimate).

**What "system" means here.** The SoC side only: compositor, display memory, DSC encode and PHY. The monitor's own panel power is mains power and the same for every path, so it is left out.

**Day mix**, as in rounds 12 and 17: browse 3 h (4 layers, 120 Hz, 8% damage), office 3 h (40 Hz, 1%), video 2 h (48 Hz, 50%). The 8K60 monitor caps browsing at 60 Hz.

## 1. The answer

**Yes, but only on a monitor with Panel Replay.** There, 2DKR beats Druid by **6.4× (4K) and 6.9× (8K)** on the system path, provided 2DKR composes straight into the DSC encoder.

On a monitor **without** Panel Replay it cannot reach 5×. The DP/HDMI link runs at its trained rate the whole time (Display E1), and a frame must be re-sent at least at the monitor's VRR floor. That PHY floor alone is 0.32 Wh per day at 4K144 and 0.48 Wh at 8K60, and every compositor pays it. The best fair ratio there is 2.0–2.7×.

## 2. Desktop day, 8 h

| Path | 4K144 VRR monitor | 8K60 monitor |
|---|---|---|
| Druid, display as today (30-bit scan-out buffer re-read every refresh) | 1.50 Wh | 3.87 Wh |
| Druid + Compressed Hold (E3) | 0.96 | 2.34 |
| **2DKR + Compressed Hold** | **0.57** | **1.18** |
| Druid + Compressed Hold in Kache | 0.77 | 1.83 |
| **2DKR + Compressed Hold in Kache** | **0.38** | **0.67** |
| Druid + Panel Replay (E4) | 0.49 | 1.45 |
| 2DKR + Panel Replay | 0.10 | 0.30 |
| **2DKR + Panel Replay + inline DSC** | **0.077** | **0.21** |
| Compositor only: Druid / 2DKR | 0.434 / 0.046 (9.5×) | 1.30 / 0.14 (9.3×) |

**Ratios on the system path.**

| Comparison | 4K144 | 8K60 |
|---|---|---|
| 2DKR + Hold vs Druid as today | 2.6× | 3.3× |
| 2DKR + Hold vs Druid + Hold (fair) | 1.7× | 2.0× |
| Both with Hold in Kache (fair) | 2.0× | 2.7× |
| Both with Panel Replay (fair) | 4.8× | 4.9× |
| **2DKR + Panel Replay + inline DSC vs Druid + Panel Replay** | **6.4×** | **6.9×** |
| 2DKR + Panel Replay + inline DSC vs Druid as today | 19.6× | 18.4× |

**Display's note on X10 (accepted).** With Compressed Hold on, each damaged slice is still written once, compressed, into the hold copy. That is about 4× fewer bits than raw, and nothing is read back. The write adds 0.026 Wh per day at 4K and 0.084 Wh at 8K from memory, or 0.002 / 0.007 Wh with the hold in Kache, to every Hold row (both compositors). The fair ratios barely move: with Hold, 1.65× (4K) and 1.9× (8K); with the hold in Kache, still 2.0× and 2.7×. The Panel Replay rows keep no hold copy, so they don't change, and 6.4× / 6.9× stands.

## 3. The levers

- **Compressed Hold in Kache (shared).** Keep the held DSC frame in Kache: 8.3 MB at 4K, 33 MB at 8K. Re-reads then cost 0.4 instead of 5 pJ/bit. The static re-read at 48 Hz falls from 16 to 1.3 mW at 4K and from 64 to 5 mW at 8K. It helps every compositor; it is a Display/Kache item.
- **Inline DSC (2DKR only).** 2DKR already composes inline on scan-out (K6). It can feed the damaged slices straight to the DSC encoder, so they are never written to memory and read back. Druid has to write a render target first. This is what lifts the Panel Replay ratio from 4.9× to 6.4–6.9×. Needs Display's DSC encoder to accept the 2DKR stream per slice (a new cross-tile item, X10).
- **What can't be beaten.** Without Panel Replay, the PHY runs all day. At 4K144 it is 0.32 Wh of 2DKR's 0.38 Wh. Only the monitor can remove it, by offering Panel Replay (DP 2.0 and later) so the link parks. That matches Display's E4 ("Panel Replay first") and its suggestion that an Xe-sync Certified tier should require Panel Replay.

## 4. What must come true

- The monitor supports Panel Replay with selective update (DP 2.0+). Without it, 2.0–2.7× is the ceiling.
- Display's DSC encoder takes 2DKR's inline stream per slice (X10).
- Kache holds 8–33 MB for Compressed Hold while an external monitor is attached.
