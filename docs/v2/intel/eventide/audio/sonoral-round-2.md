# Sonoral™ V2 round 2: the whole pipeline, priced and pushed

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 2 (Dec 17 2026).** Nothing here is Kept. Francis decides. Builds on round 1 ([sonoral.md](sonoral.md)) and on the SoRT thread's hardware (PR 476). The SoRT treelet cache (S5) and the ~85× route (R4) are **favoured by Francis, proposed**. Every number comes from [`sort/tools/pipeline_model.py`](sort/tools/pipeline_model.py) (output in [`sort/tools/pipeline_model.out`](sort/tools/pipeline_model.out)) unless it is quoted from V1 or SoRT. Model constants are estimates for 04A, with low / mid / high ranges.

> **Superseded figures (round 14 read-back):** 85×, 522,000 paths and 5.6 mW are superseded by measured locality (round 5: 76×) and then SoRT rounds 4–5 (round 12: ~121×, 4.7 mW). The 3.0 ms Timewarp figure is corrected in round 3. Latest values are in [FIGURES.md](FIGURES.md).

V1 purpose kept on every item: fixed-function acoustic ray tracing, one 2.67 ms deadline that "is never allowed to be late", "SoRT never arbitrates", "Seven resolvers. Zero shaders.", "feature-uniform and quantity-scaled".

## Headline figures (proposed)

| Figure | V1 | V2 round 2 | Where it comes from |
|---|---|---|---|
| Whole-SoRT power, V1 reference scene | 118 mW | **5.6 mW** (4.3–8.4) | R1 |
| Energy per ray-path | 51 nJ | **2.4 nJ** (1.8–3.7) | R1 |
| Versus CPU software (799 nJ/path) | 16× less | **~330× less** | R1 |
| Ray-paths per block per die | 6,144 | 522,000 (SoRT case E); this model: 533,000 | R2 |
| Ray-paths behind every impulse response (8-frame history) | 49,152 | **4.2 M** (Core 500) · **16.7 M** (X9) | R3 |
| Head-turn motion-to-ear | 6.4 ms | **2.3 ms** with Klangkerne's low-latency Hallraum profile, 3.2 ms default (corrected in round 3) | R4 |
| Movement motion-to-ear, lowest | 6.4 ms | **4.4 ms worst, 3.7 ms mean** (Race + short block) | R5 |
| Delay-tap resolution | "high-precision path length" | **1/64 sample = 0.11 mm** | R6 |
| Doppler resolution | not stated | **4.2 cm/s per block** (0.2 cents) | R6 |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)**, halls to ~29,000 m³ | R7 |
| Edge diffraction | 2.4 M evals/s, first order | **256 M evals/s per die**, up to 3rd order | R8 |
| Ambisonic order | not stated | **7th order (64 channels)** on every tier | R9 |
| Frame impact | 0.0% | 0.0% | unchanged |

## R1. The whole pipeline, priced (replaces round 1's 139 mW bound)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#r1-the-whole-pipeline-priced-replaces-round-1s-139-mw-bound-from-audiosonoral-round-2md). Sonoral cites it; it does not model hardware.

## R2. Cross-check against SoRT

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#r2-cross-check-against-sort-from-audiosonoral-round-2md). Sonoral cites it; it does not model hardware.

## R3. Ray-paths behind every impulse response

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#r3-ray-paths-behind-every-impulse-response-from-audiosonoral-round-2md). Sonoral cites it; it does not model hardware.

## R4. Acoustic Timewarp™ (head turns at raw-mode latency)

- **What.** The IRA stores the direction of arrival with every forked tap. At the hybrid-bond handoff, the latest head pose is latched and the BDU's per-ear terms (Woodworth ITD, head-shadow ILD) are re-evaluated for that pose. The rotation reaches the ear without waiting for a new trace. Translation still goes through the full trace.
- **Figure (corrected in round 3).** Klangkerne K16 (PR 540) prices the downstream path: pose-to-ear **3.2 ms** with the default Hallraum, **2.3 ms** with the low-latency minimum-phase Hallraum profile. Timewarp therefore runs with that profile. The earlier 3.0 ms (V1 raw path + 0.1 ms) left out pose sensing and transport. See [sonoral-round-3.md](sonoral-round-3.md) T1.
- **Cost.** Re-evaluating up to 512 forks (V1's fork count) at ~10 pJ each: about 5 nJ per block. A direction field per forked tap in IRA SRAM.
- **V1 check.** Runs inside the block at the handoff. No second scheduling domain. "SoRT never arbitrates" holds. BDU math is V1's own.
- **Precedent.** VR asynchronous timewarp (late re-projection of a rendered frame to the latest head pose); predictive head-tracked binaural rendering (US patent 11,202,164); head-tracked Ambisonics, where the soundfield is rotated after rendering.
- **Cross-thread.** The late field leaves SoRT as HOA. Rotating it with the same latched pose belongs to Klangkerne's renderer. Ask for the Klangkerne thread: rotate the HOA bed with the pose latched at the handoff.
- **Must come true.** The headset or device delivers a pose sample at the handoff point (the CRT-VR headset already sends gaze to its panel; pose is a separate stream).

## R5. Race mode (lowest movement latency)

- **What.** By default HWTD clocks SoRT so the IR lands just before the deadline (round 1 P2), which is the lowest-power choice. In Race mode, which a title opts into through AcoustX, HWTD wakes every sound core and finishes the trace at once. The reference scene traces in **31 µs** on 32 cores. The IR is picked up at Klangkerne's next 64-sample partition.
- **Figures** (V1 raw 2.9 ms, V1 full-RT 6.4 ms = raw + 2.67 ms block + 0.83 ms other):

| Mode | Motion-to-ear |
|---|---|
| V1 / V2 default (deadline clocking, 128-sample block) | 6.4 ms |
| V2 short block (64 samples, round 1 P6) | 5.1 ms |
| **V2 Race + 64-sample pickup** | **4.4 ms worst, 3.7 ms mean** |
| **V2 head turn (R4, low-latency Hallraum)** | **2.3 ms** |

- **V1 check.** The deadline and the default are V1's. Race is an opt-in inside the same block; nothing arbitrates.
- **Cost.** The same work at higher voltage; about 2× the dynamic energy of the reference scene (estimate), so about 9 mW instead of 5.6 mW.
- **Must come true.** Klangkerne's convolution can switch IRs at 64-sample partitions (already asked by SoRT S8).

## R6. Delay taps to a sixty-fourth of a sample

- **What.** Path length leaves the TE as a delay with 6 fractional bits: **1/64 sample at 48 kHz = 0.326 µs = 0.11 mm of path**. Doppler is the change in that delay per block, so the smallest velocity Sonoral resolves is **4.2 cm/s**, a pitch ratio of 1.2 × 10⁻⁴ (**0.2 cents**).
- **V1 check.** V1: "high-precision path length (the delay tap is the geometry)" and Doppler as "its time derivative". This states V1's precision as a number.
- **Cost.** A 32-bit delay field in each tap record (inside R7's 20 B record).

## R7. Early-IR reach of 171 ms

- **What.** The IRA staging buffer grows from 2,048 taps (43 ms) to **8,192 sparse taps (171 ms)** per listener. A tap record is 20 B (32-bit delay + 8 bands × 16-bit gain), so 160 KB per listener and 640 KB per die for four listener slots.
- **Why 171 ms.** A common rule puts a room's mixing time near √V milliseconds (V in m³). 171 ms covers rooms up to about **29,000 m³**, the size of a large concert hall, so the early field of even a big hall is traced. After the mixing time, the late tail stays Klangkerne's FDN (V1 boundary) and SoRT S7 supplies its decay envelopes.
- **V1 check.** Same IRA, same handoff, deeper buffer.
- **Cost.** About 0.05 mm² of 04A SRAM cells per die (640 KB at ~0.0075 µm²/bit, SoRT's 04A figure), before periphery.

## R8. Diffraction at 256 M evaluations per second, up to 3rd order

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#r8-diffraction-at-256-m-evaluations-per-second-up-to-3rd-order-from-audiosonoral-round-2md). Sonoral cites it; it does not model hardware.

## R9. 7th-order Ambisonics on every tier

- **What.** The HOA resolver encodes to 7th order (64 channels) on every tier, for the codec bridge and the HOA bed handed to Klangkerne.
- **Cost.** 38 pJ more per ray-path than 3rd order: **3.3% of path energy**.
- **V1 check.** V1 names the resolver ("Direction to spherical-harmonic weights: a fixed matrix multiply") without an order. Same resolver, order stated. Feature-uniform: every tier gets 7th order.

## R10. V2 tier sheet (all features on every tier; quantities scale)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#r10-v2-tier-sheet-all-features-on-every-tier-quantities-scale-from-audiosonoral-round-2md). Sonoral cites it; it does not model hardware.

## R11. Benchmark column, round 2 (proposed)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#r11-benchmark-column-round-2-proposed-from-audiosonoral-round-2md). Sonoral cites it; it does not model hardware.

## Open questions (round 2)

- **Q5. Answered (coordinator, Dec 17).** Relayed; Klangkerne answered with K16 (HOA rotation ~0.3 mW).
- **Q6. Answered (coordinator, Dec 17).** Race stays opt-in, matching V1's opt-in short block.
- **Q7.** Listener slots 4 per die: enough for split-screen and multi-user, or push to 8 (another 640 KB per die, ~0.05 mm²)? Klangkerne (Dec 17): it does not limit this; each extra listener costs it about 2.6 mW (≈10 mW at 4, ≈21 mW at 8). With Francis.

## Sources

- V1: `Technology/Sonoral` (IRA "8-frame history", 2,048 taps, DU 2.4M/s, benchmark), `Tile/Klangkerne` (raw 2.9 ms).
- SoRT V2 (PR 476): case E energy and rays, 346 mW die peak, S4, S6, S7, S8.
- Schissler, Mehra, Manocha, high-order diffraction and diffuse reflections (SIGGRAPH 2014): https://gamma.cs.unc.edu/HIGHDIFF/paper.pdf
- GSound, interactive sound propagation for games (UNC): https://gamma.cs.unc.edu/GSOUND
- Predictive head-tracked binaural audio rendering, US 11,202,164: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11202164
