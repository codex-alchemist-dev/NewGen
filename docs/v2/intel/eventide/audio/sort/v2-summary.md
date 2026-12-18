# SoRT V2 · Summary for review (rounds 1–7, Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

> **Superseded (Dec 18 2026).** This summary predates Francis's Dec 18 rejection and its Atom lines use the rejected basis. Current: [V2-REPORT.md](V2-REPORT.md) (rev 3).

> **Dec 18 2026:** Francis rejected all current V2 pitches (many assumed Atom uses ZAM). SoRT re-audited against the V1 SKU table: no SoRT figure assumed ZAM on Atom; Atom = LPDDR6X, no Kache Kore; Core i500 = DDR6 + Kache Kore. Atom ≥50× needs LPDDR6X ≤5 pJ/bit. See [V2-REPORT.md](V2-REPORT.md) §0 (rev 2).

Status: **every item here is Proposed.** Nothing is kept until Francis decides.
- R4 (S5 treelet cache + S4 sound cores + ray sorting) and the Atom 1 MB node store are **favoured by Francis** (card, Dec 17: "Go to ~85×"). Both are still proposed.
- This file only gathers what the rounds already contain, with figures and where to find them. It is not a page plan.
- Each figure's basis, cost and "must come true" are in the file named.

SoRT's V1 purpose is unchanged: a dedicated sound-ray-tracing die on Intel 04A, hybrid-bonded on Klangkerne. V1 ties it to "a single scheduling truth: an impulse-response update is due every 2.67 ms, and it is never allowed to be late." It "never arbitrates", and it draws power by absence. V2 keeps all of that. It makes the die far more efficient per ray and gives it the figures.

## 1. Spec sheet: V1 against V2 proposed (per die)

| Spec | V1 (quoted) | V2 proposed | File |
|---|---|---|---|
| Die | "7.2 mm² SoRT die · Intel 04A" | Same die and node. One cluster per die on every tier (Q1). Xeon = 4 dies as two 2-high stacks (N2) | open-questions Q1 |
| Structure | "Five blocks. One deadline." One fixed pipeline per cluster | S4: 36 slow sound-core lanes (each a V1 pipeline in miniature), near the 0.25–0.30 V floor | round-1 S4, round-2 §7 |
| Rays per block | 6,144 ray-paths (Core 500), 12,288 (laptop), 24,576 (Xeon 500) | Same V1 budget at about 1/125 of the energy, or about 125× the rays per die at V1 power (see efficiency) | round-4 |
| **Efficiency vs V1 (energy per path)** | TE "96M ray-steps/s @ 210 mW peak" ≈ 91 nJ per path | **~121× worst of five scenes, 145–160× best**, Kache tiers (config I + T7 + T8) | round-4, round-5 |
| Efficiency on Atom (no Kache Kore) | V1's own design gives ~0.8× (v1-conflicts #10) | **~32× worst of five scenes, 64–70× best** (1 MB node store, wavefront) | round-3, round-4, round-5 |
| Memory | "One cache. One exception." BLAS in shared bLLC | S5 4 MB treelet cache + 64 KB L0 per lane. Proposed wording: "The world stays in Kache Kore. The neighbourhood stays on the die." | round-2 §9a |
| Measured hit rates | — | L0 93–97% on four of five scenes, 81–91% in a forest. bLLC traffic 0.1–1.7% of fetches | round-4, round-5 |
| Added area | — | ~0.8–1.2 mm² per die (S5 + L0 + lanes, 04A bitcell 0.0075 µm²). Atom store ~0.10 mm² | round-2 §9 |
| Bounces | V1 Sonoral benchmark: 3 | 3 by default. S7 adds 32-bounce late paths at ~7–8 nJ each. 2,048 late paths per block ≈ 6.8 mW | round-4 §4 |
| Sources | 64 / 128 / 256 by tier | S6: 1,024 sources clustered to ~256 voices at 5° / 2 dB. Measured cost +18–34% ray energy | round-4 §3, round-5 §1 |
| Block | 2.67 ms (128 samples at 48 kHz), never late | Kept as default. S8 adds an opt-in 64-sample mode (1.33 ms) through listener.h | round-1 S8 |
| Power | "412 mW Peak combined power" (fits one cluster); "1.8 mW Idle leakage" | Joint table with Klangkerne: SoRT die peak 346 mW (TE 210 + DU/BDU/IRA 136). C 412 / A-P-I-U 758 / X 1,450 mW | round-2 §5 |
| Phone power example | — | V1's Atom ray budget costs ~5 mW of traversal at V2 Atom efficiency (estimate) | round-3 |
| Moving geometry | "Runtime refit covers transforms and visibility; it does not re-decimate." Destruction is stale "until the next bake" | Movers cost 14–17% of gain (doors 118×, 1,024 walkers 105–108×). With doors as portal toggles (R1), rooms are back to ~141×. Leaf refit ≤0.56 ms per block on SBP, top-tree rebuild every ~0.25 s | round-7 §1–2, §4 |
| Destruction accuracy | stale proxy: −39 dB in the next room (measured) | portal toggles + T8 debris volume: within 0.1 dB, next block (R2) | round-7 §3–4 |
| Late reverb | Klangkerne FDN, parametric | S7: geometric per-band decay per listener and zone, handed to the FDN | round-1 S7, round-4 §4 |

## 2. Proposals, one line each

| ID | Name | One line | File |
|---|---|---|---|
| S1 | Deadline clocking | HWTD sets each core's V/f per block so the IR lands just before the 2.67 ms deadline | round-1 |
| S2 | HWTD gating | HWTD gates every core; V1's "absence of a caller" result kept | round-1 |
| S3 | Transmission through walls | per-band transmission loss next to absorption and scattering | round-1 |
| S4 | Sound cores | the die becomes 36 slow traversal lanes | round-1, round-2 §7 |
| S5 | Treelet cache | 4 MB on-die neighbourhood cache; changes "One cache. One exception." (**favoured by Francis**) | round-1, round-2 |
| S6 | Source clustering | deterministic Source Cluster Unit, 1,024 sources → ~256 voices | round-1, round-4 §3, round-5 §1 |
| S7 | Geometric late reverb | 32-bounce paths, decay envelopes to Klangkerne | round-1, round-4 §4 |
| S8 | Short-block mode | opt-in 64-sample blocks; 2.67 ms stays the default | round-1 |
| S9 | Runtime proxy rebuild | a job on V1's Symbiotic BVH Pipeline (RT silicon still never builds trees) | round-1 |
| S10 | Multi-listener and hearing queries | queries traced inside the block, no second scheduling domain | round-1 |
| T1 | Morton + direction-bin ray sort | coherence sort before every bounce | round-3 |
| T2 | Wavefront tracing | trace all rays of a bounce, then the next. HWTD picks wavefront or path-at-a-time per tier | round-3, round-4 |
| T3 | Bounce LOD | direct and first-order paths on V1's 250:1 proxy, bounce ≥ 2 on a 4× coarser proxy. Within one ISO 3382 JND, with a 0.12 m LOD skin | round-3, round-4 §2 |
| T5/T6 | 8-tri leaves / 64 KB L0 | leaf size and L0 options | round-3 |
| T7 | SAH-built acoustic BLAS | bake-time only, no silicon. Worst scene goes from ~59× to ~125× | round-4 §1b |
| T8 | Foliage as scattering volumes | canopies baked as Beer–Lambert media. Forest goes from 80× to 121× (Atom 11× to 32×). Accuracy within forest-to-forest spread | round-5 §2, round-6 §1 |
| K4 | Changed-tap flag | SoRT flags which IR tap range changed, so Klangkerne re-transforms only that | open-questions |
| K8 | Room Fit candidates | SoRT traces candidate rooms only when no AcoustX title holds it | open-questions |
| R1 | Doors as portal toggles | door = static portal quad, τ = angle/90° written per block; within ~1 dB of real door geometry, no refits | round-7 §4 |
| R2 | Destruction as portal toggles | pre-cut breakable walls, τ 0 → 1 when broken, T8 debris volume; answers V1 Design Debt 02 | round-7 §4 |
| R3 | Motion quantum | refit a mover only after it moves 1 cm; 3× fewer refits, no gain change | round-7 §4 |
| R4 | Scoped dirty flag | IR Assembler flushes only taps from paths that hit a mover (2.5–29%), not the whole 8-block history | round-7 §4 |
| T9 | Compressed treelet nodes (round 8) | 48 B 8-wide nodes, 6-bit child planes, reduced-precision box testers: worst of five 120× → 195×, Atom 32× → 60×, ≥139× in every measured case incl. 1,024 unclustered sources | round-8 §1–2, §7 |
| D1/D2 | Carve boxes; openings | arbitrary destruction bridged in the same block until S9 rebuilds; no per-zone limit on openings; toggle-to-ear ≤5.7 ms | round-8 §6 |
| — | Horizon Tail hardware (with Sonoral) | portal = reserved Material LUT entry + 64-bit zone mask; ~17 pJ per ended path | round-6 §2 |

Parked as shifting the tile's point: S11 (wave solver), S12 (room capture; superseded by Klangkerne Room Fit), S13 (radio ray tracing).

## 3. Francis's calls, waiting

1. **S5: break "One cache. One exception."?** Favoured by his "Go to ~85×" card, not yet kept.
2. **T4: all-coarse proxy (changes V1's 250:1).** Measured +8% over config I on R4 in round 3 (102× vs 94×) and lift Atom further. Accuracy is within JND on the hall test, but early-reflection correlation drops to 0.92 (T3: 0.96–0.98).
3. **Strict T3 (first-order segment on the fine proxy too):** better early pattern (correlation 0.978) for 13–16% of the gain. Proposed: default to config I's T3, with strict mode available to a title through listener.h.
4. **Atom tier ×1 or ×2** (Q2).
5. **Headline wording:** with T9 (round 8), "~195× V1 per die, worst of five scenes; ~160× at any source count"; Atom ~60×. Without T9: "~121×".

## 4. V1 conflicts found (all in v1-conflicts.md, 18 items)

Main ones:
- One 7.2 mm² die against ×1/×2/×4 "clusters". This is where N2's "four dies" came from.
- 412 mW peak fits one cluster only.
- The LUT is 1 KB, not 8 KB.
- Atom has no Kache Kore, yet V1 puts the BLAS "in bLLC". V1's own design gives ~0.8× there.
- "~118 mW" is printed on every SKU.
- "World's first" holds: the Hot Chips 29 work was a research poster.

## 5. How the figures were made

All tools are in `tools/` and re-runnable.
- `locality/trace3.c` is a cache and step simulator over five synthetic scenes: 192 rooms, a vaulted museum, urban streets, office clutter and a forest.
- The energy model is the same throughout: L0 0.02, S5 0.05, bLLC 0.4 and DRAM 4 pJ/bit, plus 6 pJ logic per node visit, against V1's 91 nJ per path.
- `accuracy.c` and `foliage_acc.c` produce the echograms for T3 and T8.
- `s6/cluster.py` runs source clustering.
- **Limits:** synthetic scenes; the per-bit energies and the 6 pJ logic figure are estimates; accuracy is geometric acoustics against geometric acoustics, not a wave reference or a listening test.
