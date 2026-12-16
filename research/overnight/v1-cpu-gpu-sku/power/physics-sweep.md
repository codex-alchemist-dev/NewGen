# Physics sanity sweep: stated clocks and core counts vs stated power, all 107 SKUs

Research only, not V2. Reference numbers only, no rulings: the physics call is the coordinator's. Script: `physics-sweep.js.txt` (read-only `require` of the SKU model). Per-SKU table at real-node constants: `physics-sweep-real-node.tsv`.

## Model and assumptions (all stated, all adjustable)

- **Per core:** P = C × f × V(f)², with V(f) = 0.6 + 0.1·f V (f in GHz). That gives 1.1 V at 5 GHz and 0.68 V at 0.8 GHz, a typical modern DVFS line.
- **C per class (W per GHz·V²), anchored on real ~3 nm-class cores:**

  | Class | C | Real anchor |
  |---|---|---|
  | UHP | 3.64 | Lion Cove-class, ~22 W at 5 GHz |
  | DP | 4.0 | wider; same family |
  | SPE | 0.8 | Skymont-class, ~2.7 W at 3.6 GHz |
  | UHE | 2.0 | between P and E |
  | LPE | 0.5 | LP-E class, ~1.2 W at 2.9 GHz |

- **GPU:** an Xe2/Xe3 iGPU core (128 lanes) is ~2.3 W at 2.5 GHz (Arc 140V / B390 class). An Xe5 core (512 lanes) is 4× that, and a Druid Xe4E core (256 lanes) is 2×. Both scale with f·V².
- **Uncore:** 4 W + 3 W per Compute Tile; 1.5 W on parts without a Compute Tile.
- **V1 power numbers:**
  - Processor Base Power (PBP) = `tdp.balanced`.
  - Maximum Turbo Power (MTP) = `tdp.performance`.
  - Unleashed = the dock figure.
- **Node factor:** the decided canon is ~10–15× energy efficiency vs a real node. That is the coordinator's SM-2 ruling: Dirac-source 04A + Inversa 06E ~3–4× in V², × 04A energy, × wide-slow cores. Results are shown at **1× (real node), 10× and 15×**. The same factor is applied to the GPU.
- **Tests:**
  - **T1 (strict, Intel's definition):** all CPU cores at their base clocks must fit PBP.
  - **T2:** the GPU at its stated boost must fit MTP.
  - **T3:** all cores at max turbo plus the GPUs at boost, compared with the dock figure.
  - **T4:** form-factor thermal reality: phone sustained ~3–6 W with peaks ~10–15 W; thin laptop 15–30 W; HX laptop 55–175 W.

## Flags, ranked by severity

| Rank | Flag | At 10× | At 15× | SKUs |
|---|---|---|---|---|
| **1 (High)** | **T2: undocked Elementalist SKUs can't hold the stated GPU boost inside MTP**, even before the CPU draws anything. | GPU alone = 2.9–4.9× MTP | 1.9–3.2× MTP | U3/U5/U7/U9-x5HX, X7-577HX, X9-597HX (no dock figure at all); the 4 dock-capable X parts also exceed MTP undocked (2.0–4.5×) but fit their dock |
| 2 (Medium) | **T1: base clocks on all cores exceed PBP** on many-core, low-PBP parts | 9 SKUs over by 8–54%: X9-597HX 1.54, U9-597V 1.48, X9-598HK 1.34, U5-557V 1.33, U7-577V 1.24, U9-593U 1.18, X9-599HKX 1.15, U5-553U 1.11, U7-573U 1.08 | only X9-597HX (1.02) | Core Ultra U/V carry 18–36 SPE + 4–8 UHP in a 5–10 W PBP; X9 has 376 cores in 41–55 W |
| 3 (Medium, form factor) | **Druid at stated boost vs phone MTP** | D390/D360/D330 alone exceed the Atom MTP: A9 4.1 W vs 3, A7 3.4 vs 3, A5 2.7 vs 2 | fits (A9 2.8 vs 3) | 24 Atom SKUs. Separately, the D390 card states "3W – 22W (adaptive)". 22 W is beyond any phone's sustained budget, yet D390 ships on A9/P7/P9 phones |
| 4 (Low, informational) | **All-core max turbo exceeds MTP** on Core Ultra U/V | 2.4–3.2× | 1.6–2.1× | 6 SKUs. Normal for real chips too: all-core turbo sits well below single-core max turbo at PL2 |

## What holds (Backed)

- **Dock cases fit.** All cores at max turbo plus every GPU tile at boost use 0.43–0.52 of the Unleashed figure at 10×, and 0.29–0.35 at 15× (X7/X9 HK/HKX).
- **Single-core turbo is easy.** UHP at 6.0 GHz is ~31 W on a real node and ~2–3 W at canon factors.
- **Phone and foldable MTPs are realistic.** 2–12 W per SKU is within real phone thermal reality, with peaks up to ~15 W. P9-599HF (foldable) is 10 W.
- **Laptop classes fit their chassis** (power/tdp-vs-chassis.md, TS).

## Cross-checks and caveats

- **GPU per-tile power vs the coordinator's basis.** This model gives ~196 W per E1080 tile at 2.45 GHz at 10× (131 W at 15×). The coordinator's V2 basis is ~300–375 W per tile at 2.5 GHz. The ~1.5–2.9× gap comes from the anchors (iGPU-class W/core, not dGPU-class). The coordinator owns which basis stands.
- Flag 1 restates GX-2 and DK-1 in watts. It is the same finding seen from the power side: stated GPU boost clocks are dock clocks, or need the CPU near idle.
- Flag 2 is sensitive to where in the decided 10–15× band the node lands. Every T1 flag clears at ~15.4× (X9-597HX is the binding case), and all but X9-597HX clear at 15×. The steep-slope V² gain is already inside the 10–15× factor, so it isn't added again here.
- None of this rules anything: these are the numbers to hand Francis if he asks whether the SKU power rows are physically consistent.

Related: power/tdp-vs-chassis.md, cpu/12-st-mt-vs-real.md (SM-2), gpu/14-sku-gpu-vs-rtx50-laptop.md (GX-2), decisions/Q2 (DK-1).
