# 04A new items: estimates and exploration (Dec 15, coordinator request)

Internal working notes behind roster items 33–35. Assumptions are labelled. Roster text is in TECH-ROSTER.md.

## 1. Frame-Time Lanes (roster 33): area and leakage

Lane cells are added on top of the core's logic cells, on the P-core critical paths only (game main and draw-call threads).

Assumptions: lane cells are 5% of the core's cell count (added); each lane cell is 1.2× the area of a standard cell (Dirac source plus gate stack); the rest of the core is unchanged.

| Lane leakage per cell (vs standard cell) | Core logic area added | Core leakage added |
|---|---|---|
| 1× (iso-leakage with the core, steep slope lets Vt drop without leakage cost) | +6% | +5% |
| 3× (ultra-low-Vt, the tighter-bound case) | +6% | +15% |

Read: the lanes cost about 6% area, and the leakage share is 5% to 15% of core leakage, not whole-core. The steep slope is what keeps the iso-leakage case near 5%.

## 2. Recovered-Energy Clock Mesh (roster 35): clock-power saving at 6.5 GHz

Precedent (verified): AMD Piledriver with Cyclos resonant clock mesh, which cut clock-distribution power by 24% and total chip power by about 5–10% (source: [Tom's Hardware, Piledriver Cyclos](https://www.tomshardware.com/news/amd-piledriver-cyclos-clock-mesh-kers,14766.html)). That implies a clock tree share of roughly 20–40% of Piledriver's power.

Estimate for 04A at 6.5 GHz (assumption): clock-tree share of core dynamic power is 35–45% at 6.5 GHz, because clock power scales with frequency. Saving = 24% × 35–45% = **about 8–11% of core dynamic power**. This assumes the mesh keeps its Q at 6.5 GHz, which is the main risk: the 24% is measured at about 4 GHz.

## 3. Inter-Tier Heat Channels (roster 34): exploration

Source of ΔT: the stacking study (`docs/v2/intel/eventide/packaging/floorplan-x9/out/stacking/README.md`, round 11a, HotSpot 7). Its tier-bond sensitivity (BEOL-limited k = 5 against the k = 60 bond) gives the bond's share. The 2 kW numbers in that study are relative only, because the dock cases are void; the absolute 2 kW numbers need a re-run on the valid dock.

Bond ΔT scales as 1/k. From the study: S3 (CPU, 2 tiers) +3.7 C between k = 5 and k = 60, so the bond term is about 20 C·(W/mK) ÷ k. S4 (E1080, 2 tiers) +1.4 C.

| Option | Effective bond k (W/mK) | CPU 2-tier, bond ΔT | E1080 2-tier, bond ΔT | Recovered vs BEOL k = 5 |
|---|---|---|---|---|
| None (BEOL-limited bond) | 5 | 4.0 C | 1.5 C | — |
| Baseline bond | 60 | 0.3 C | 0.1 C | 3.7 C / 1.4 C (bond restored) |
| A: Diamond thermal vias, 10% fill (CVD diamond k ≈ 1,500) | ≈ 204 | 0.1 C | 0.04 C | 3.9 C / 1.5 C |
| A: Diamond thermal vias, 20% fill | ≈ 348 | 0.06 C | 0.02 C | 3.9 C / 1.5 C |
| B: Carbon-nanotube pillar heat pipes, 5% fill (assumed k_eff ≈ 150) | ≈ 150 | 0.14 C | 0.05 C | 3.9 C / 1.5 C |
| C: Interlayer coolant (already in study) | — | removes f = 0.27 (130 W, ~150 W/cm²) at dock B; f = 0.68 (324 W, ~380 W/cm²) at dock A | removes f = 0.45 (495 W, ~81 W/cm²) at dock A | — |

What this says: at the study's load, inter-tier channels recover about 3.9 C for the CPU 2-tier and 1.5 C for the E1080 2-tier, against the BEOL-limited bond. Option C is only needed if the channels cannot take the flux.

**Open check (blocks a firm number):** a 1-D estimate of the bond, with a 1 µm bond at 5.6 W/mm² (CPU, 2 tiers), gives tens of kelvin, far above the study's 3–4 C. The study's linear sensitivity implies that the bond is a small term. The difference is the bond thickness and lateral spreading, which the floorplan thread's HotSpot model has and this estimate does not. The floorplan thread should confirm the bond term before any channel number is quoted.

## Items needing a ruling

- Name collision: 06E already has "Resonant clock mesh" (V1 Lunar Eclipse). 04A's item is named "Recovered-Energy Clock Mesh" in the roster so the two stay distinct.
- Whether item 33 should be named "Frame-Time Lanes" (proposed).
