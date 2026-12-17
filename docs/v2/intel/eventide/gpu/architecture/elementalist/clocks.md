# Elementalist V2: clocks (Dec 15)

V1 gap: the Elementalist page sets no clock target. The Eventide lineup lists sustained boost 2.5 GHz (E1080, 220 cores/tile) up to 3.3 GHz (E770). Process: Intel 04A (+38% max clock headroom vs 14A per V1).

## Kept (Francis, Dec 15)
- **Clock targets = V1 sustained + burst.** Lineup's 2.5-3.3 GHz stays as sustained boost; HyperBOOST burst and front-end clock targets are added on top. Sustained clocks on a 220-core tile are power-bound.
- **V8 HyperBOOST for Xe5 cores.** In low-occupancy phases (frame tail, barriers, small dispatches) the active cores burst to ~2x boost (E1080 ~5 GHz) in V8 firing order, with Thread Director/LPNPU pre-scheduled burst windows, at the same tile power. Physics: P ~ f*V^2, so ~2x clock costs ~3x per-core power; it fits the budget when about a third or fewer of the cores are busy (CPU-turbo logic). Speculative: Xe pipelines must be deepened to close timing at 5+ GHz.
- **Front-end clock domain.** Command processor, geometry front end and raster setup run in their own ~5-6 GHz domain on 04A (CPU-class), since they are small, serial and gate every core. Research (AMD already decouples front-end clocks).
- **Unleashed clocks are HW Thread Director-governed (Francis, Dec 15; replaces the fixed "+15% per SKU" rule).** No fixed tile count or fixed uplift. The V1 Thread Director tile already does thermal budget allocation and GPU escalation in hardware (<100 ns); V2 applies it to Elementalist clocks the way V1 does for the CPU:
  - Guaranteed floor: all four E1080 tiles at 2.5 GHz in Unleashed (efficiency route, see whole-chip.md).
  - GPU Turbo Boost: HWTD hands each tile, and each Xe5 core slice, its own clock from the live 2,000 W budget. A light CPU (~100 W) leaves ~1.6 kW for the GPU, so four tiles reach ~2.6-2.75 GHz; one or two busy tiles reach ~2.9 GHz+ (small SKUs ~+25%).
  - GPU Thermal Velocity Boost: +1-2 extra bins on any tile or slice running below its temperature threshold.
  - Turbo Boost Max-style favoured cores: the best-binned Xe5 cores on each tile get the top clocks for the heaviest waves.
  - GPU V8 HyperBOOST bursts (~5 GHz on low-occupancy phases) stay on top, pre-scheduled by HWTD like the CPU's V8 octets.
  - Tags: mechanism grounded (Turbo Boost, TVB, Turbo Boost Max, V1 HWTD); per-slice clock islands are now backed by 04A per-island Vmin Ladder, dynamic back gate and per-island regulators (roster 39-41, Dec 16); the clock figures are speculative (depend on the efficiency route).

## Clock spec sheet per SKU (Francis, Dec 15: specs must list every tier; base fixed per coordinator)
Definitions (Intel CPU-style, applied to Elementalist):
- **Base**: guaranteed all-core (and, for E1080, all-four-tile) sustained clock, docked / Unleashed. Equals V1's lineup "boost clock", which Francis kept as sustained. E1080 x4 holds 2.5 GHz via the efficiency route (whole-chip.md).
- **Turbo (all-core)**: HW Thread Director headroom above base from the live budget. E1080 x4 reaches ~2.6-2.75 GHz when the CPU is light. Small SKUs are not power-bound in the dock, so their all-core turbo is set by voltage and timing (~+10%).
- **Max Turbo (favoured cores)**: Turbo Boost Max-style; best-binned Xe5 cores at light occupancy, or one or two busy E1080 tiles. up to ~+25% on small SKUs, capped ~3.8 GHz by 04A timing on the standard pipeline; E1080 flagship bin 4.0 GHz (see flagship rule).
- **TVB**: Thermal Velocity Boost, +200 MHz on top of Max Turbo while the tile is below ~70 C.
- **V8 HyperBOOST burst**: low-occupancy phases only (frame tail, barriers, small dispatches), ~2x base, capped at 6.0 GHz on small SKUs and 6.2 GHz on E1080, below the 6.5 GHz CPU P-core peak (04A node doc moved it from V1's 6.0 GHz).
- **Front-end domain**: command processor, geometry front end and raster setup, ~5-6 GHz on every SKU.
- **Battery base** (separate row): guaranteed clock on battery / default power mode, ~80% of base.

| SKU | Xe5 cores | Battery base | Base (docked) | Turbo (all-core) | Max Turbo | TVB | V8 burst |
|---|---|---|---|---|---|---|---|
| E1080 (per tile, x4) | 220 | see envelope table | 2.5 GHz | 2.75 GHz | 4.0 GHz | 4.2 GHz | 6.2 GHz |
| E770 | 48 | see envelope table | 3.3 GHz | 3.6 GHz | 3.8 GHz | 4.0 GHz | 6.0 GHz |
| E750 | 22 | see envelope table | 3.2 GHz | 3.5 GHz | 3.8 GHz | 4.0 GHz | 6.0 GHz |
| E580 | 18 | see envelope table | 3.1 GHz | 3.45 GHz | 3.8 GHz | 4.0 GHz | 6.0 GHz |
| E560 | 12 | see envelope table | 3.0 GHz | 3.35 GHz | 3.75 GHz | 3.95 GHz | 6.0 GHz |
| E390 | 10 | see envelope table | 2.9 GHz | 3.2 GHz | 3.6 GHz | 3.8 GHz | 5.8 GHz |
| E380 | 8 | see envelope table | 2.8 GHz | 3.1 GHz | 3.5 GHz | 3.7 GHz | 5.6 GHz |
| E310 | 6 | see envelope table | 2.7 GHz | 3.0 GHz | 3.4 GHz | 3.6 GHz | 5.4 GHz |
| E1070 (cut E1080 tile) | 176 | see envelope table | 2.7 GHz | ~2.95 GHz | 3.8 GHz | 4.0 GHz | 5.8 GHz |
| E1060 (cut E1080 tile) | 150 | see envelope table | 2.8 GHz | ~3.05 GHz | 3.7 GHz | 3.9 GHz | 5.6 GHz |

Cut-tile rows (base, Max Turbo, TVB, V8): coordinator ruling (Dec 16), following the i9 rule (flagship lowest base, top peaks). All-core turbo ~base x1.1 is my fill-in (as E1080's 2.75/2.5).

## Docked base vs laptop and battery base (reference envelopes)
The laptop and battery rows are **reference envelopes**, not caps. Every figure is dynamic (Francis): HWTD raises clocks whenever cooling and the power source allow, with AFFINITY as its input. The power-sized battery row replaces the old ~80%-of-base battery column (coordinator, Dec 16).
Francis card (Dec 16 23:34 PH): small dies keep V1 clocks as their docked base, and a laptop row is added. The Base column above is the **docked** base. The laptop and battery rows below are sized to GPU power with the sku-pass.md V/f model (estimates: 04A Ieff ladder, P ~ f·V², E1080 anchor 1.36-1.70 W/core at 2.5 GHz, mid value used). GPU budgets are **assumed placeholders**:
- Small dedicated dies: 35 W laptop (AFFINITY Performance, 55-95 W chip) and 15 W battery (Balanced, 45 W chip cap).
- Cut tiles and the single E1080 on Core Ultra HX (35-53 W chip): 25 W laptop and 15 W battery.
A laptop or battery base never exceeds the docked base.

| SKU | Cores | Docked base | Laptop base (GPU W) | Battery base (15 W) |
|---|---|---|---|---|
| E1080 (1 tile, U9 HX) | 220 | 2.5 GHz | ~0.8 GHz (25 W) | ~0.6 GHz |
| E1070 | 176 | 2.7 GHz | ~0.9 GHz (25 W) | ~0.7 GHz |
| E1060 | 150 | 2.8 GHz | ~1.0 GHz (25 W) | ~0.75 GHz |
| E770 | 48 | 3.3 GHz | ~1.95 GHz (35 W) | ~1.4 GHz |
| E750 | 22 | 3.2 GHz | ~2.5 GHz (35 W) | ~1.9 GHz |
| E580 | 18 | 3.1 GHz | ~2.7 GHz (35 W) | ~2.05 GHz |
| E560 | 12 | 3.0 GHz | ~3.0 GHz (35 W) | ~2.35 GHz |
| E390 | 10 | 2.9 GHz | 2.9 GHz (fits) | ~2.5 GHz |
| E380 | 8 | 2.8 GHz | 2.8 GHz (fits) | ~2.65 GHz |
| E310 | 6 | 2.7 GHz | 2.7 GHz (fits) | 2.7 GHz (fits) |

- Peaks (Max Turbo, TVB, V8) are unchanged in laptop mode. HWTD reaches them on a few cores or in short bursts, as it does on the CPU.
- The old ~80%-of-base battery values (e.g. E1080 at 2.0 GHz) are replaced: 220 cores at 2.0 GHz is about 150-190 W (est.), over the 45 W battery envelope.


**Flagship rule (Francis card, Dec 15: "i9 rule")**: like Intel's i9 vs i5 (lower base, highest max turbo), the E1080 keeps the lowest all-core base (power-bound, 880 cores) but owns the lineup's top peaks. Peaks are set by bin and timing, not core count, and the E1080 gets the top-binned Xe5 cores of the wafer (plus flagship-only high-performance cell variants on the favoured cores): Max Turbo 4.0 GHz, TVB 4.2 GHz, V8 burst 6.2 GHz. One or two busy tiles still run ~2.9 GHz+ all-core. Speculative.

Tags: Base column is V1. Battery base at ~80% follows real GPUs (RTX 5090 base 2.01 / boost 2.41 = 83%). All other figures are speculative and depend on the efficiency route (whole-chip.md) and on deeper pipelines closing timing at 5+ GHz for V8 bursts. Druid D390 (2.4 GHz) belongs to the Druid page.

## Node lock notes (Dec 16; clock figures unchanged, peak-clock question is with Francis)
- 30-year life (≤0.1% cumulative, 04A 1.2 FIT, ageing monitors with no runtime derating): Max Turbo, TVB and V8 peaks are guard-banded at design, since they cannot fade with age.
- Tj ≤105 °C is enforced by HWTD; the TVB threshold (~70 °C) sits inside it.
- Cold start (external −55 °C): HWTD raises the Vmin ladder and back-gate bias until self-heating lifts Tj, so the kept "instant clock ramp" applies after warm-up.

## Frame-Time Lanes on the GPU (Francis card, Dec 16 22:43 PH)
- Peak clocks keep their figures: E1080 V8 burst 6.2 GHz (6.0 GHz small SKUs), front-end domain 5-6 GHz.
- Route: 04A roster item 33 Dirac-source cells (steep-slope, ~40 mV/dec), placed **only** on the Xe5 front end (command processor, geometry front end, raster setup) and the V8 burst critical paths. Same approach the CPU uses for its 6.5 GHz peak (Frame-Time Lanes plus the Solar Eclipse route).
- Cost: about 6% area on those paths only; lane-cell leakage is about 5-15% of the leakage of the logic they sit in (roster 33). The rest of the Xe5 core stays on standard cells.

## HWTD leaf-director load per E1080 (PROPOSED, Dec 17; for Thread Director PR 525)
Asked by the Thread Director thread (two-level director hierarchy: one leaf director per E1080 under a root). Elementalist V2 is locked; this is a sizing note only and changes no Elementalist decision.

Method (same as Thread Director v2-notes P1): count the units HWTD schedules, multiply by the per-unit event rate (steady 10,000/s, burst 100,000/s = 0.1 per µs), and multiply by 100 ns per decision (V1 "<100 ns") to get director-core occupancy. Target ≤50% per director core.

What HWTD schedules on an E1080:
- **V1:** the tile is the unit. V1 lists DVFS pre-scale from predicted load (10–100 ns), full tile power-gate (<1 µs), GPU escalation, frame-end detection, and MESH/BVH dispatch (CPU-side routing). The GPU's own front end dispatches waves, not HWTD.
- **V2 (clocks.md):** HWTD hands each tile and each Xe5 core slice its own clock, plus V8 burst windows. Slice = the 16-core cluster (V1: L0i per 16-core cluster), so 14 slices per tile (13.75 rounded up).

| Granularity | Units | Burst decisions per µs | Director-core occupancy at 100 ns | Note |
|---|---|---|---|---|
| V1 (whole tile) | 1 | ~0.1 | ~1% | |
| **V2 per slice (proposed)** | 14 slices + 1 tile (queues, gating, frame-end) | **~1.5** | **~15%** | fits one leaf director with room for its share of root traffic |
| Per Xe5 core (not proposed) | 220 | ~22 | ~220% (2.2 cores) | would need 5 directors per E1080 at the 50% target |

- MESH/BVH dispatch and frame events add little: even at 1,000 fps with a few BVH refit jobs per frame, that is ~0.01 per µs.
- Steady state (10,000/s per unit): ~0.15 per µs, ~1.5% occupancy.
- X9 (4 tiles): ~6 per µs at burst across the four leaves; the root sees only tile-level escalations (~0.4 per µs).
- Result: **one leaf director per E1080 holds at ~15% burst occupancy** if HWTD clocks per 16-core slice. Per-core HWTD control is the case that breaks the one-leaf rule; per-core fine control stays inside the GPU (Frame-Time Lanes and the front end), not HWTD.
- Assumptions: the 100,000/s burst rate per unit is the TD thread's CPU figure applied to GPU slices; V8 windows on low-occupancy phases are well under one per µs per slice.
