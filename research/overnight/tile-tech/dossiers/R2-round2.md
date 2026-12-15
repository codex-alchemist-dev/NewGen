# Round 2 speculation: every tile (sim-checked items marked C#, see sims/CHECKS.md)

## R2-CPU-1 · Crossplane Power (adds to V1 V8 HyperBOOST)
- **Check C6:** the firing order does not change peak temperature (<0.2 K across three orders). The thermal benefit comes from duty and cycle length.
- **So the order can do a second job:** spread current steps across the power-delivery network.
  - Assign bank A (cylinders 1–4) and bank B (5–8) to separate backside power phases or FIVR groups.
  - The Ford Coyote order 1-3-7-2-6-5-4-8 alternates banks on 4 of 7 transitions, which halves consecutive di/dt on any one phase group compared with a same-bank sequence.
- **Payoff:** smaller decap and lower voltage guardband at sub-ms firing (V8 Redline from dossier 01). Each 10 mV of guardband is about 1.5–2% of frequency at the same Vmax.
- **Precedent:** multi-phase VR interleaving, and Intel FIVR per-domain rails.
- **Verdict: PROPOSED.** It also turns V1's Mustang story into real engineering, not just branding.

## R2-CPU-2 · Redline confirmed by a second tool
- HotSpot (C6) agrees with the round-1 finite-volume model. At 1 ms cycles the overshoot is 6.8 K, against 39 K at 8 ms. V8 Redline (firing under 1 ms) stays the main CPU recommendation.

## R2-IPU-1 · "1 GB eSRAM" as stacked gain-cell tiers (check C1)
- 1.25 GB of true SRAM would take ~150–310 mm². Reading V1's "eSRAM" as embedded IGZO 2T0C gain-cell tiers stacked under the IPU fits both the V1 wording and the V2 footprint:
  - This is Francis's chosen Kache tier technology.
  - 4 tiers come to about 20–25 mm².
- The 256 MB hot SRAM becomes one stacked SRAM tier.
- **For Francis** (a reading of V1, not a change to it).

## R2-AUD-1 · Schroeder-adaptive crossover (check C7)
- V1's 180 Hz crossover is the Schroeder frequency of a living room. Make the Tiefton / Wave Lane crossover per reverb zone instead, f_s = 2000·√(T60/V):
  - Car cabins (Ford lineage) need ~330 Hz.
  - Large game halls need <50 Hz.
- **Cost:** Wave Lane cost scales as f³·V and f_s ∝ √(T60/V), so cost ∝ T60^1.5/√V. Big spaces get cheaper. A 3 m³ cabin at 330 Hz is ~1 k cells, which is trivial.
- The bake tool already computes T60 per zone (from the Tiefton FEM), so the input already exists.
- **Verdict: PROPOSED.** Grounded acoustics. No new hardware beyond the Wave Lane.

## R2-DISP-1 · VDC-6P: a six-primary display stream codec (check C8)
- The iDP math needs ~6:1. DSC does ~3:1 and VDC-M ~4:1.
- **Proposal:** a VESA-track codec for 6 × 16-bit Puretone streams:
  - Predict each primary from its hex neighbours (RGB↔MCY correlation is very high, since M ≈ R+B in content).
  - Code the residuals with DSC/VDC-M-style ICH (indexed colour history) and transform modes.
- Precedent: VESA's open AR/VR compression call.
- **Puretone integrity:** the codec has to be exact for single-primary pixels. Pure C must decode to pure C with zero leakage into the neighbours. Add a "pure-tone escape" mode that sends exact codes for pixels where 5 of 6 channels are zero.
- **Verdict: PROPOSED (medium).** The 6:1 figure is plausible but not demonstrated.

## R2-2DKR-1 · Glass Unit must be inline (check C9)
- The compute for frosted glass is tiny (3 mW at full-screen 4K120). Memory traffic decides the power:
  - A separate read-blur-write pass costs ~127 mW.
  - Running it inline costs ~6 mW.
- **Refinement:** the Glass Unit sits inside the 2DKR composition pipeline.
  - It takes taps from the compositor's line buffers (a dual-Kawase pyramid built as lines stream through).
  - It caches the blurred backdrop between frames when the content under the glass is unchanged, using the damage-only composition from dossier 08.
- **Result:** glass is ~free when static and ~6 mW worst case.
- **Verdict: PROPOSED (refined).**

## R2-HWTD-1 · Thermal Twin is cheap (check C10)
- A full-package RC twin needs ~0.4 GFLOP/s, so one director core can run it at 10 µs steps.
- **Extension:** the twin's predicted per-core temperature drives the V8 Redline slot length directly. It shortens slots when the predicted overshoot crosses about 5 K (the overshoot values come from the C6 sweep).
- **Verdict: PROPOSED.**

## R2-ZAM-1 · Ramulator2 confirms the refresh cliff (check C11)
- **Delivered bandwidth vs temperature:** 100% at ≤85 °C. At 95–105 °C only ~60% gets through. At 105–115 °C only ~18% gets through, and read latency is 4.5×.
- **What this means for the locked B6c layout (CORRECTED, C34):** I first read the floorplan's 98.9 °C as the ZAM temperature, but it is the package peak. HotSpot gives ZAM max **88.8 °C** at 42 TB/s, the 85–95 °C band, so ~20% loss (~34 TB/s delivered). The DVFS ~20 TB/s point is cooler still.
- **Proposals:**
  1. **Cool Bank Steering** (refines Z2). The controller tracks per-stack temperature, stripes hot pages onto the coolest stacks, and issues REFpb only to banks with no queued requests (refresh-aware FR-FCFS). Naive per-bank refresh loses 55% at ×4, so the gain has to come from the scheduler.
  2. **Thermal Fence.** HWTD caps ZAM DVFS so the hottest stack stays ≤95 °C. Losing ~20% of bandwidth is better than overrunning into the ~40% band.
  3. **Ask the floorplan owner** whether the dock case can hold ZAM ≤85–95 °C at 42 TB/s.
- **Verdict:** a real constraint for the coordinator and floorplan owner, backed by a sim. It doesn't change any decided number, because 42 TB/s stays a peak. It sets the temperature at which that peak is real.

## R2-NPU-1 · Verify-width arrays + GEMV lane (check C12)
- On a weight-stationary 128×128 array, decode at M=1 reaches 0.2% compute utilisation. Verifying 8 tokens costs about the same cycles as decoding 1 (1.02×).
- **Proposal, part 1:** make Draft & Verify the **default** LLM mode on HNPU:
  - LPNPU drafts with a small EAGLE head.
  - HNPU verifies 8–16 tokens per weight pass.
- **Proposal, part 2:** add an output-stationary **GEMV lane** beside the array for leftover M=1 work (sampling, small heads). It is sized to weight bandwidth, not to MACs, so it is far smaller and cooler than lighting the whole array.
- **Precedent:** EAGLE-3, and Apple/Qualcomm NPUs' separate vector paths.
- **Verdict: PROPOSED (strong).** Sim-backed.
