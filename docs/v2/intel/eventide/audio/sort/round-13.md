# SoRT V2 round 13 (rev 3.4): 25 of 25 listener positions inside JND at N = 15

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

**Status: Proposed. Francis decides.** Written Dec 18 2026 for the coordinator's follow-up on [round 12](round-12.md): implement and test A7, fix the three T30 misses, and aim for 25 / 25 within JND at N = 15. Commands: [`tools/locality/run_round11.sh`](tools/locality/run_round11.sh) (round 13 section). Tracer: [`trace5.c`](tools/locality/trace5.c) with `A7`, `A7COST` and `PROBE`.

## Result

| N = 15, 5 scenes × 5 listener positions | Inside JND (T30, EDT, C50, C80) | Worst T30 | Worst EDT | Worst C80 |
|---|---|---|---|---|
| Round 12: distance set, A6 tail (probes over 2 blocks) | 20 / 25 | 6.2% | 9.2% | 1.27 dB |
| A7 set, A6 tail, probes over 2 blocks | 22 / 25 | 6.6% | 0.4% | 0.06 dB |
| A7 set, A6 tail, probes over 16 blocks | 24 / 25 | 5.2% | 0.6% | 0.03 dB |
| **A7 set, A6 tail, probes over 32 blocks (85 ms)** | **25 / 25** | **2.9%** | **0.1%** | **0.01 dB** |

Raw: [`round13_a7_tails.out`](tools/locality/round13_a7_tails.out), [`round13_probe_window.out`](tools/locality/round13_probe_window.out). JND (ISO 3382-1): T30 and EDT 5%, C50 and C80 1 dB. For reference, two seeds of the full-traversal reference differ by 0.3–1.4% in T30.

## 1. A7, probe-driven resident set: implemented and tested

**How it works.** A6's probe rays (1 in 64 listener rays, traced without the zone bound) remember every zone they pass through (up to 16 zone ids per ray). When a probe delivers energy to the listener before 80 ms, that energy is added to the score of every zone on its way. The resident set is the 15 highest-scoring zones; if fewer than 15 zones score, it is filled with the nearest. Zones outside the scene's bounds (open space beyond a doorway) now have their own ids, so they can be chosen too.

**The two opening misses are fixed.**

| Position | Far energy at the listener, distance set → A7 set | Early (0–80 ms) far energy | EDT, round 12 → A7 | C80, round 12 → A7 |
|---|---|---|---|---|
| Rooms p3 (by a doorway to the outside) | 10.04% → **0.00%** | 7.99% → 0.00% | −9.2% → **−0.0%** | +1.27 → **+0.00 dB** |
| Museum p5 (a large hall just outside the set) | 3.02% → **0.00%** | 0.05% → 0.00% | −6.9% → **+0.0%** | +0.10 → **−0.00 dB** |

Across all 25 positions with A7, EDT stays within 0.6% and C80 within 0.06 dB. A7 removed every early-energy error.

**Traversal cost of the A7 set** (clean cache statistics, `A7COST=1`; [`round13_a7_cost.out`](tools/locality/round13_a7_cost.out)):

| Position | Distance set: nodes/path, share of fetches to memory | A7 set | Atom gain at 5 pJ/bit |
|---|---|---|---|
| Urban p1 (Atom's worst scene) | 28.9, 0.59% | 28.9, 0.60% | 135× → **134×** |
| Rooms p1 | 30.2, 0.08% | 30.6, 0.09% | 235× → 227× |
| Rooms p3 | 26.2, 0.04% | 26.9, 0.04% | 290× → 282× |
| Museum p5 | 31.2, 0.11% | 31.6, 0.10% | 208× → 209× |

The A7 set is still 15 zones, and it fits S5 as the distance set does. Paths that used to end at the boundary now trace on, so rooms costs up to 3% more energy. Atom's worst case moves by 1%.

**Hardware for A7 (estimate):**

| Item | Cost |
|---|---|
| Zone list per ray slot (16 × 16-bit ids = 32 B, only used by probes) | 36 lanes × 4 slots × 32 B = 4.6 KB per die, ~0.003 mm² |
| Zone score table (256 zones × 32-bit, SRAM) | 1 KB per die, ~0.0005 mm² |
| Leakage | ~0.02–0.06 mW |
| Driver | reads the score table every 32 blocks (85 ms), rewrites the 64-bit zone mask it already writes for X28 |

## 2. The three T30 misses: probe averaging, not tail shape

Four tail shapes were tried, all set from probes only (`hz_tail.py`):
- **gk**: gain and onset (round 12's A6);
- **gkt**: gain, onset and a probe-fitted decay slope;
- **env**: play the probes' measured far-return envelope directly (15 ms smoothing);
- **env + x**: the envelope, continued as an exponential once it falls into the noise.

| Probe averaging (1 in 64 rays) | gk | gkt (fitted slope) | env | env + x |
|---|---|---|---|---|
| 2 blocks (5 ms) | 22 / 25, 6.6% | 22 / 25, 6.9% | 21 / 25, 10.0% | 21 / 25, 10.1% |
| 16 blocks (43 ms) | 24 / 25, 5.2% | 24 / 25, 5.5% | 24 / 25, 5.1% | 24 / 25, 5.1% |
| **32 blocks (85 ms)** | **25 / 25, 2.9%** | 25 / 25, 2.9% | 25 / 25, 2.5% | 25 / 25, 2.6% |

(entries: positions inside JND, worst T30 error)

- **A fitted decay slope does not help** (gkt is no better than gk). The misses were sampling noise. Two blocks of probes is only ~780 probe rays, and T30 reads the energy 25–35 dB down, where few probe arrivals land.
- **Averaging the probes over 32 blocks (85 ms) fixes all three.** With gk, forest p2 goes from −6.2% to +2.9%, office p1 from −6.0% to −1.0%, and office p2 from +6.6% to +2.4%.
- **Proposed default: gk** (three numbers per block: gain, onset, and the baked RT60), with probe statistics as a running average over 32 blocks. **env** is equally accurate but needs an envelope buffer, so it stays an option.

**Method note.** The simulation does not run 32 blocks. It raises the probe share to match the sample count (1 in 4 probe rays over 2 blocks has the same sample count as 1 in 64 over 32 blocks), with a static listener. In hardware the probe rate stays 1 in 64, so the energy cost stays +0.8%.

**What 85 ms means in play.** A listener walking at 1.4 m/s moves 12 cm in 85 ms, well inside a zone. After a teleport or scene cut, the first 85 ms fall back to the baked per-scene tail (16 / 25 quality, round 12) while probes refill. That is too short to hear as a decay error, because the T30 tail itself lasts 0.4–1.4 s.

## 3. Costs, all of rev 3.4 on Atom

| Item | Energy | Area | Leakage |
|---|---|---|---|
| A6 probes, 1 in 64 listener rays | +0.8% | 0 (a flag bit) | — |
| A7 resident set | +0–3% by scene; +1% on the worst scene | ~0.0035 mm² | ~0.02–0.06 mW |
| Probe averaging (3 running sums × 32 blocks) | — | registers, <0.0001 mm² | — |
| **Atom worst of five, 5 pJ/bit** | **135× → ~133×** | | |
| Atom whole die, V1 reference scene | | | **~4.2 mW** |

## Limits

- Geometric echograms: diffuse rain, α = 0.12, no source directivity.
- Static listener. The 32-block average is emulated through sample count.
- One A7 scoring pass (block 0) per run; in hardware the scores are a running average over 32 blocks like the tail.
- Five positions per scene; the zone grid extends outside each scene's bounds only for scoring and tagging (exterior zones hold no geometry).
