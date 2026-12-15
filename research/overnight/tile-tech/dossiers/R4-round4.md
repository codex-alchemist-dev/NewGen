# Round 4: second-tool checks and refinements

## R4-1 · V8 Redline holds in the HotSpot grid model (C14)
- The grid model gives +6.7 K overshoot at 1 ms against +6.8 K in the block model. The firing order changes peak temperature by at most 0.8 K. Nothing changes from round 2.

## R4-2 · Kache compression in two levels (refines K6, check C15)
- **Hot SRAM tier:** BDI + zero-value bitmap per 64 B line, at single-cycle decode. Mixed data gives ~1.2–1.5×, and the gain comes mostly from index and sparse buffers.
- **IGZO tiers:** 1 KB-block LZ-class compression, since the cold tiers already pay extra latency. Mixed data gives ~2.8×: code ~1.6×, heaps ~3×, index ~4.7×, sparse buffers ≫10×. Blocks line up with the 2 KB sector pages of K1.
- **Effective capacity:** for compressible game and OS data, the 4 GB looks like ~8–10 GB (indicative). Quantized AI weights stay ~1.0×.
- **Verdict: PROPOSED (refined).** Precedent: BDI (PACT 2012), ZVC, and IBM z15 / Apple memory compression.

## R4-3 · Whisper NTV energy (check C17)
- McPAT shows energy per cycle halves by 0.6 V (0.48×). Below that the tool stops, and Intel's own Claremont NTV core (~4.7×) is the precedent.
- **Refinement:** Whisper NTV is for always-on Darkmont background work that doesn't care about latency, at ~0.4 V and a few hundred MHz.
  - The HWTD moves a thread back to the nominal V/f within µs when it becomes latency-critical (decided director-core path).
  - Inversa (06E) is the reason the low-clock leakage penalty stays small.
- **Verdict: PROPOSED.** The scale of the gain (~2–5×) is backed by a tool trend plus real silicon.

## R4-4 · Supersaver floor vs 2 TB ZAM (check C18)
- **The problem:** V1 says even the X9 "can AFFINITY down to 0.5–5 W", and gives 0.8 W for "reading on the train". The decided ZAM is 2 TB and never gated (Francis). At the floorplan's 0.161 W per stack in self-refresh, ZAM alone would draw 1.29 W.
- **Proposed route (keeps every V1 and decided number):**
  1. **Retention spec for 06E-M:** require ≥10× JEDEC retention at ≤45 °C. A laptop on battery is cool, and 06E-M is already defined as the low-leakage DRAM variant. ZAM self-refresh then falls to ~0.13 W.
  2. **Temperature-compensated self-refresh** on top (standard in LPDDR).
  3. **Still Kache:** in Supersaver the live working set sits in Kache's IGZO tiers, whose retention costs ~µW. ZAM then sees no traffic and stays in its deepest self-refresh.
  4. **HWTD Supersaver mode:** only the root director core stays on, at Whisper NTV. V1's "~2–3 W typical" is the busy figure.
- **Result:** ≈0.34 W SoC floor with ~0.16 W of margin.
- **For Francis/coordinator:** the 06E-M retention target. This is a requirement, not a change.

## R4-5 · Bus-to-Die IVR: on-package regulation fed at battery-bus voltage (check C20)
- **The gap:** V1 has PowerVia 2.0/1.5 backside PDN on the dies and a "Cooling + power-delivery dock". It is silent on the package layer between them. At 2 kW and ~0.75 V, sending core current from the board needs ~2,700 A, more than half the package balls, and loses ~350 W in the board.
- **Proposal:**
  - Integrated voltage regulators on the package, either an IVR chiplet per compute/GPU tile or in the package substrate.
  - They take **12–20 V straight from the system bus**, the same input on battery (a 4S Li-ion pack is 12–16.8 V) and on the dock (dock supplies ~20 V; its own HV conversion stays in the dock).
  - Each tile's PowerVia PDN then sees short, local rails. This also gives per-tile fast DVFS steps, which V8 Redline's sub-ms slots and Crossplane Power (R2-CPU-1) need.
- **Precedent:**
  - Intel FIVR (Haswell; real Intel lineage).
  - 48 V vertical power delivery in data-centre accelerators (Vicor/Google).
  - GaN or stacked-capacitor IVR research (ISSCC).
- **Numbers:** at 12 V the package carries ~190 A (3.8% of balls, ~2 W path loss).
- **Heat check (C21, HotSpot on locked B6c, canon VC-fin dock):** regulator loss is real package heat, so it was simulated.
  - Loss is defined as P_in − P_out on the full 2 kW (C21b): 273 W at 88%, 353 W at 85%.
  - A single stage at 88% peaks at **103.4 °C** against 94.7 °C base, inside Tj 105.
  - At 85% it peaks at 106.0 °C, which is over.
  - **Upside (C21c):** at 92% (GaN 48 V stage, Intel DrGaN, from the missing-tiles research) the peak is 100.3 °C. At 95% it is 98.1 °C. The fit is about 0.034 K per W of regulator loss.
  - (The first C21 run regulated only the ~1.66 kW tile load: 227 W, 102.0 °C.)
  - Two-stage (package 12→1.8 V plus on-die FIVR) at the same load reaches 106.8 °C. Its lower combined efficiency and hot spots in the gap regulators make it worse.
  - The board-VR alternative would dump ~350 W into the laptop board instead (C20), where the dock doesn't reach.
- **Refined proposal:** single-stage on-package IVR, efficiency target ≥88%. HWTD counts regulator heat inside the 2 kW package envelope. Two-stage only with that cap (96.6 °C at ~1.68 kW of silicon load).
- **Verdict: PROPOSED (strong).** It fills a layer V1 doesn't specify. It doesn't change any V1 line.
