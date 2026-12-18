# SoRT V2 round 12 (rev 3.3): listener positions, A5 cost and 5× scale, A3 in the totals

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

**Status: Proposed. Francis decides.** Written Dec 18 2026 in answer to the coordinator's three follow-ups on [round 11](round-11.md). Commands: [`tools/locality/run_round11.sh`](tools/locality/run_round11.sh) (round 12 section).

**Two corrections to round 11.**
- Round 11 §a tested one listener position per scene and fitted the tail on that same position. With five positions, its "inside JND on all five scenes" does not hold (§1).
- Round 11 §b's 3× urban run had the listener **inside a building**: the default point (351, 351) falls in a block at 17 × 17 blocks. With the listener on a street (372, 372), 3× urban is **106×** at N = 15 (0.81% of fetches to memory), not 70×. The 216× "A5" line becomes 302× at N = 4, and N = 4 has the accuracy limits in §1.

## 1. Far-zone check from five listener positions per scene

Five positions per scene ([`echo_pos/positions.txt`](tools/locality/echo_pos/positions.txt)): p1 is the round 11 point; **p2 is 0.3–0.5 m from a zone boundary or doorway**; **p3 is the scene's far corner** (the far end of urban is p3 at (414, 414)); p4 and p5 are spread across the scene. 16 bounces, full traversal, every arrival tagged inside or outside the resident set. Raw: [`round12_positions.out`](tools/locality/round12_positions.out). Script: [`hz_pos.py`](tools/locality/hz_pos.py).

Three ways to fill what A1 does not trace:
- **None**: the inside arrivals only.
- **Baked per scene**: one gain, one RT60 and one onset ratio per scene, fitted over all five positions (the best a bake can do without knowing where the listener stands).
- **A6, probe-calibrated (new):** 1 in 64 listener rays ignores the bound and traces the whole scene. From those probes SoRT measures, at the listener's actual position, how much energy comes back from beyond the resident set and when. It sets the Horizon Tail's gain and onset from that, and the RT60 stays baked.

| N = 15, 25 positions | Inside JND on T30, EDT, C50 and C80 | Worst T30 | Worst EDT | Worst C80 |
|---|---|---|---|---|
| None | 12 / 25 | 19.6% | 40.2% | 1.31 dB |
| Baked per scene | 16 / 25 | 12.2% | 10.5% | 1.12 dB |
| **A6 probe-calibrated** | **20 / 25** | **6.2%** | **9.2%** | **1.27 dB** |

| N = 4, 25 positions | Inside JND | Worst T30 | Worst EDT | Worst C80 |
|---|---|---|---|---|
| None | 1 / 25 | 38.4% | 56.8% | 6.23 dB |
| Baked per scene | 6 / 25 | 20.4% | 22.9% | 3.00 dB |
| A6 probe-calibrated | 12 / 25 | 16.4% | 19.5% | 2.75 dB |

**Answer: the baked onset does not hold across positions.** The return gain varies with where the listener stands. In rooms the probe-measured gain ranges from 0.006 to 0.40 across the five positions, a 60× spread that no per-scene or per-portal constant can follow. So the correction has to be per position, and A6 makes it at runtime rather than per position at bake.

Where A6 still misses (5 of 25 at N = 15):
- **Two EDT failures where the "far" energy is early.** Rooms p3 sits by a doorway to the unzoned space outside the building, with 10% of listener energy beyond the set (EDT −9.2%, C80 +1.27 dB). Museum p5 has a large hall just outside the set (EDT −6.9%). A tail cannot create early reflections. Only tracing them can.
- **Three T30 misses at 5.7–6.2%** (office p1, p2, forest p2), just over the 5% JND.

**A7, probe-driven resident set (proposed, untested).** A6's probes also say *which* outside zones return energy before 80 ms. A7 promotes those zones into the resident set in place of resident zones that return nothing, so the set follows the acoustics instead of distance alone. It targets exactly the two EDT failures. Not simulated in this round.

**N = 4 is not a quality-neutral option.** Even with A6, only 12 of 25 positions pass. N = 4 stays limited to where A6's probes measure far energy under ~3% at the listener (urban and forest positions pass; rooms do not).

**A6 cost.** Probe rays are 1 in 128 of all paths (half the paths start at the listener) at full-trace cost. On Atom's worst 1× scene that is 1.34 nJ instead of 0.68 nJ for 1/128 of paths: **+0.8% energy (135× → ~134×)**. No new hardware: probes are ordinary paths with the zone clip turned off, plus three per-block accumulators (outside energy, crossing energy, crossing time).

Limits: geometric echograms (diffuse rain, α = 0.12, no directivity); probes counted over 2 blocks here (in hardware they average over hundreds, so this is pessimistic); the zone grid does not cover space outside the scene's bounds (that is what makes rooms p3 and museum p3 "far").

## 2. A5 Fit-to-S5 resident set: cost and the worst case at 5×

**Cost.**

| Item | Cost |
|---|---|
| Bytes | One 32-bit subtree size per zone in the `.ablx` zone directory (X28 already stores zone offsets, so the size is the next offset minus this one; at most 4 B per zone if stored explicitly: 289 zones = 1.2 KB) |
| Area | **0 mm²**: the driver picks the set; SoRT only sees the clip mask it already has |
| Driver time | Sort the ~50 nearest zones by distance and sum sizes until 4 MB: microseconds per zone crossing on the CPU |
| Bake time | **~0**: subtree sizes fall out of the BLAS build (a prefix sum per zone). A6 replaces any bake-time far-energy test |

**Worst case at 5× scale** (rooms 36 × 27 = 972 rooms, museum 13 × 9 = 117 halls, urban 22 × 22 = 484 blocks; raw: [`round12_scale.out`](tools/locality/round12_scale.out)):

| Scene, 5× | Resident set | S5 miss rate | Share of fetches to memory | Atom gain at 3.75 / **5** / 10 pJ/bit |
|---|---|---|---|---|
| Rooms | N = 15 | 2.8% | 0.06% | 204 / **199** / 181× |
| Museum | N = 15 | 9.1% | 0.39% | 117 / **105** / 74× |
| Urban | N = 15 | 7.9% | 0.35% | 171 / **154** / 111× |
| Rooms | N = 4 | 1.6% | 0.02% | 293 / **290** / 280× |
| Museum | N = 4 | 2.4% | 0.07% | 195 / **190** / 170× |
| Urban | N = 4 | 3.0% | 0.08% | 317 / **307** / 271× |
| *3× urban, street (corrected)* | *N = 15* | *15.3%* | *0.81%* | *124 / **106** / 66×* |

- **Worst case at 5×: museum at N = 15, ~105× at 5 pJ/bit (74× at 10).** The worst of all scales tested is 3× urban at ~106×, within noise of it. Neither falls below round 9's 89× floor at 5 pJ/bit.
- With N = 15 held for accuracy, the S5 miss rate grows slowly with scale (museum 6.0% → 9.3% → 9.1%) because the resident set does not grow; only the upper tree levels do. A5 shrinking to N = 4 would roughly double the gain, but it is only allowed where A6 shows the far energy is small (§1). **A5 is therefore a power option, not the accuracy default.**

## 3. Is A3 (4 rays per lane, 6.9 KB per die) in Atom's area and leakage?

**No. It was missing from both.** The area table (V2-REPORT §4.2) itemises S5, the L0s, the LUT and the lane logic, and the itemised power model (`pipeline_model.py`) takes leakage from lane-logic area only. Neither counts ray-state registers. Added now:

| A3 ray state | Figure (estimate) |
|---|---|
| Size | 36 lanes × 3 extra slots × 64 B = 6.9 KB per die (round 9's 2-ray version was 2.3 KB) |
| Area | register-file cells at ~5× the 04A SRAM bitcell, ×2 periphery: **~0.004 mm²** |
| Leakage | 0.004 mm² × 5–20 mW/mm² (the model's awake-logic range): **~0.02–0.08 mW** |
| Atom whole die, V1 reference scene | 4.1 → **~4.15 mW** (A6 probes add ~0.01 mW more) |
| Die additions total | ~0.9–1.4 mm² unchanged at two significant figures |

## Summary

| Item | Round 11 | Round 12 (proposed) |
|---|---|---|
| A1 accuracy across positions | "inside JND, 5 scenes" (one position) | **20 / 25 positions with A6**; 12 / 25 untailed; baked-only 16 / 25 |
| Horizon Tail gain and onset | baked per portal | **set at runtime by A6 probes** (1 in 64 listener rays, +0.8% energy); RT60 stays baked |
| Early far energy (2 positions) | not seen | **A7** probe-driven resident set (untested) |
| 3× urban | 70× (listener inside a building) | **106×** on a street |
| Worst at 5× | — | **~105×** (museum, N = 15) at 5 pJ/bit, 74× at 10 |
| A5 | accuracy-neutral | power option only where A6 shows far energy under ~3% |
| A3 in totals | no | **+0.004 mm², +0.02–0.08 mW** |
