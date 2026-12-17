# Sonoral™ V2 round 2: the whole pipeline, priced and pushed

**Status: Proposed, round 2 (Dec 17 2026).** Nothing here is Kept. Francis decides. Builds on round 1 ([sonoral.md](sonoral.md)) and on the SoRT thread's hardware (PR 476). The SoRT treelet cache (S5) and the ~85× route (R4) are **favoured by Francis, proposed**. Every number comes from [`tools/sonoral_model.py`](tools/sonoral_model.py) (output in [`tools/sonoral_model.out`](tools/sonoral_model.out)) unless it is quoted from V1 or SoRT. Model constants are estimates for 04A, with low / mid / high ranges.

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

Round 1 held DU, BDU and IRA at V1's 136 mW as an upper bound. Round 2 prices every block per ray-path.

Per ray-path at mid values (pJ): traversal 1,092 (42 steps × 26 pJ, SoRT case E) + resolvers 52 (distance, material ×3 bounces, Doppler, 3rd-order directivity, HOA encode) + IRA 10 (one 20 B tap read-modify-write plus decay) = **1,155 pJ**. Per block for the reference scene: plus V1's DU rate (6,400 evaluations at 37 pJ) and 448 binaural forks at 10 pJ. Plus 30% for clock tree and control. Plus leakage for one awake sound core, the S5 banks that hold one room, and the shared IRA.

| Case | Dynamic | Leakage | Whole SoRT | vs V1 118 mW |
|---|---|---|---|---|
| Low | 2.9 mW | 1.4 mW | 4.3 mW | 28× lower |
| **Mid** | **3.6 mW** | **2.1 mW** | **5.6 mW** | **21× lower** |
| High | 5.0 mW | 3.4 mW | 8.4 mW | 14× lower |

Energy per ray-path on the same scene (V1 columns from V1's own power figures):

| Path | nJ per ray-path |
|---|---|
| CPU software | 799 |
| GPU compute | 486 |
| GPU RTU-shared | 278 |
| SoRT V1 | 51 |
| **SoRT V2** | **2.4** (1.8–3.7) |

The reference scene takes 1.0 ms of one sound core's 2.67 ms block, so the deadline has 2.7× headroom on a single core. HWTD's deadline clocking (round 1 P2) can spend that headroom as lower voltage. That saving is **not** counted above, so 5.6 mW is the figure before deadline clocking.

Must come true: SoRT case E (hit rates 80 / 19 / 1%, still owed a locality trace); leakage density 5–20 mW/mm² for awake 04A logic at 0.25–0.35 V (estimate).

## R2. Cross-check against SoRT

Same per-path energy, solved for the most ray-paths a die can run inside its 346 mW peak (32 cores awake, 46 mW leakage mid): **533,000 per block** (336,000 high, 701,000 low). SoRT's own model says 522,466. The two models agree within 2%, so the 85× route holds when the non-traversal blocks are included.

## R3. Ray-paths behind every impulse response

V1's IR Assembler keeps an "8-frame history" with exponential decay. Every IR therefore carries eight blocks of rays. V1: 6,144 × 8 = 49,152. V2 per tier:

| Tier | V1 | V2 |
|---|---|---|
| Core 500 (1 die) | 49,152 | 4.18 M |
| Atom, Atom Ultra, Core i500, Core Ultra (2 dies) | 98,304 | 8.36 M |
| Xeon / X9 (4 dies) | 196,608 | 16.7 M |

V1 check: no new mechanism. This is V1's own history depth applied to V2's ray count.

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

- **What.** One Diffraction Unit per sound core, 8 M UTD evaluations/s each: **256 M/s per die** (V1: 2.4 M/s per cluster, 107×). Paths may bend round up to 3 edges.
- **Sizing.** 1,024 sources × 64 diffracted paths × 3 edges per 2.67 ms block = 73.7 M/s, so the spec has 3.5× margin. At full rate the DUs draw about 9.4 mW (mid).
- **V1 check.** V1's DU, flags and UTD math are unchanged. Edges are still flagged at bake and "evaluated only where flagged".
- **Precedent.** Schissler, Mehra and Manocha, high-order diffraction for interactive sound propagation (SIGGRAPH 2014).

## R9. 7th-order Ambisonics on every tier

- **What.** The HOA resolver encodes to 7th order (64 channels) on every tier, for the codec bridge and the HOA bed handed to Klangkerne.
- **Cost.** 38 pJ more per ray-path than 3rd order: **3.3% of path energy**.
- **V1 check.** V1 names the resolver ("Direction to spherical-harmonic weights: a fixed matrix multiply") without an order. Same resolver, order stated. Feature-uniform: every tier gets 7th order.

## R10. V2 tier sheet (all features on every tier; quantities scale)

| | Core 500 | Atom, Atom Ultra, Core i500, Core Ultra | Xeon / X9 |
|---|---|---|---|
| SoRT dies | 1 | 2 | 4 |
| Ray-paths per block | 522,000 | 1.04 M | 2.09 M |
| Behind every IR | 4.2 M | 8.4 M | 16.7 M |
| Sources (SoRT S6) | 1,024 | 2,048 | 4,096 |
| Listener slots | 4 | 8 | 16 |
| UTD evaluations/s | 256 M | 512 M | 1.02 G |
| Diffraction order | 3 | 3 | 3 |
| HOA order | 7 | 7 | 7 |
| Early-IR reach | 171 ms | 171 ms | 171 ms |
| Delay-tap resolution | 1/64 sample | 1/64 sample | 1/64 sample |
| Head-turn latency | 2.3 ms | 2.3 ms | 2.3 ms |

## R11. Benchmark column, round 2 (proposed)

| Row | CPU software | GPU compute | GPU RTU-shared | SoRT V1 | **SoRT V2** |
|---|---|---|---|---|---|
| Power (audio workload) | 1,840 mW | 1,120 mW | 640 mW | 118 mW | **5.6 mW** |
| Motion-to-ear | 62 ms | 41 ms | 18 ms | 6.4 ms | **6.4 ms default · 4.4 ms Race · 2.3 ms head turn** |
| Frame impact | −4.1% | −7.8% | −11.2% | 0.0% | **0.0%** |
| Diffraction fidelity | none / faked | none | none | full UTD | **full UTD, 3rd order, plus transmission** |
| Max sources at deadline | 24 | 48 | 96 | 64 / 128 / 256 | **1,024 / 2,048 / 4,096** |

The first three columns are V1's and stay as V1 measured them.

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
