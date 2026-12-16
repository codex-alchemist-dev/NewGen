# Round 19: V1 Balanced 55 W (on the adapter)

Status: check only; all items PROPOSED earlier. HotSpot B6c (laptop VC cooling, grid 32, r8 176 W mix scaled to 55 W; sims/r19_hotspot/). Script sims/round19_balanced55.py. A = assumption.

- **Thermal:** peak **51.7 °C** (ZAM 50.7). That leaves ~53 K of headroom to 105 °C, so Balanced is limited by power, not heat. Every watt saved goes straight to compute.
- **IVR (R4-5):** an always-in-path IVR loses 7.5 W at 88% (14% of the budget) or 1.7 W at 97%, while the board path at ~73 A loses ~0.3 W. **The bypass (C39) matters here as much as on battery.** Its threshold (~300 W) sits well above Balanced.
- **ZAM (R10-1):** at ~0.5 TB/s (A), dynamic power is 4.8 W. Idle is 6.4 W without power-down, or 3.8 W with fast power-down at ~50% residency between bursts (A). That saves **2.6 W**.
- **Fabric:** ~4.5 Tbps is ~4.5% of the battery rung, ~40 λ, against ~893 lit at the rung (1 W). The proposed Lane Dimmer, lighting on demand, needs ~0.09 W plus the comb pump (~0.3 W, A). That saves ~0.6 W. The decided ladder already sits at its lowest rung here; this is the space below it (R13).
- **Total:** against a worst-case baseline (88% IVR in path, no ZAM power-down, full rung), **~10.7 W (19% of 55 W) is freed for compute.** IVR bypass, R10-1 and Lane Dimmer are the three items that matter in Balanced.

**Case-tag update:** R10-1 changes from "battery" to "battery + Balanced" (both off-dock modes). R4-5's bypass is confirmed for every mode under ~300 W.
