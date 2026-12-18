# SoRT V1 conflicts

V1 against V1 (page vs page, page vs SKU pages and generator), and V1 against the real world. Checked Dec 17 2026 against `origin/main`. Nothing here is fixed on any page; this is a list for the coordinator.

## A. Dies vs clusters (biggest one)

1. **One 7.2 mm² die carries 1, 2 or 4 clusters.** Every SKU page (107 of 107) says "Die Size 7.2 mm²" and then "SoRT Clusters ×1 / ×2 / ×4" (`scripts/eventide-sku-model.js` line 390: C = 1, X = 4, every other line = 2). V1 never says how many dies a SKU has.
2. **The V2 X9 work read this as four dies.** `packaging/floorplan-x9.md` §9: "V1 puts 4 SoRT dies of 7.2 mm²". Francis then decided (FOveros-2 DECISIONS N2, Dec 16) "four SoRT dies as two 2-high stacks on the 18 mm² Klangkerne base". V1 text supports "4 clusters", not "4 dies". See open-questions Q1: reading **one cluster = one die** makes N2 and V1 agree on every tier.

## B. Power

3. **Peak power does not add up above one cluster.** Klangkerne page: "412 mW Peak combined power" (whole tile). Traversal Engine alone: "210 mW peak" per cluster. Two clusters = 420 mW TE only; four = 840 mW. 412 mW only works for Core 500 (×1).
4. **"~118 mW" is printed on every SKU** including ×2 and ×4 parts. Sonoral says 118 mW is the benchmark scene on "a single Core 500 cluster".

## C. Arithmetic inside V1

5. **Material LUT size.** "64 × 8 bands × 16-bit = 8 KB". 64 × 8 × 16 bit = 8,192 bit = **1 KB** (8 Kbit). Appears on Sonoral (twice) and in the SKU generator. **Resolved Dec 18 (Francis): 8 KB, as V1 states; V2 fills it with 128 materials × 16 bands × 32 bits ([round-10-lut.md](round-10-lut.md)).**
6. **Traversal rate vs the LUT argument (two V1 denominators: 2,187 pJ/step from 96M/s, 86 pJ/step from 2.44 G/s; reconciled in round-2-energy.md §1).** Sonoral: a 9 ns bLLC round-trip "would cost ~22 potential ray-steps per fetch at TE rates". At the stated 96M ray-steps/s, 9 ns is 0.86 of a step. 22 steps per 9 ns means ~2.4 G steps/s, which matches one step per clock at the 0.4 ns (2.5 GHz) LUT cycle. So either the TE takes ~26 clocks per step, or "96M ray-steps/s" counts something larger than one node visit.
7. **Block count.** Sonoral: "Five blocks." Klangkerne page and catalog list four (TE, DU, BDU, IRA); Sonoral counts the Material LUT as the fifth.
8. **Motion-to-ear latency.** Klangkerne page 6.5 ms; Sonoral benchmark table 6.4 ms.

## D. Tiers and families

9. **Sonoral names three tiers (Core 500 ×1, Laptop-class ×2, Xeon 500 ×4).** The generator gives Atom 500 (A) and Atom Ultra 500 (P), the phone tier, ×2. Phones get twice the Core 500 ray budget.
10. **Atom has no Kache Kore** (generator comment; V2 Kache SIZES-PROPOSAL: "Atom = none"), but Sonoral says "The acoustic BLAS lives in shared bLLC (Kache Kore)". On Atom (49 SKUs) the BLAS has no stated home. Modelled in round-2-energy.md §8–9: V1's own memory design on Atom's LPDDR gives ~0.8× of V1's stated 6,144 paths per cluster, so V1's Atom figure is not supported by V1's architecture.
11. **Core i500 has no ZAM** ("classic DDR memory", generator comment), but Sonoral says HRTF sets, transducer profiles and IR history "ride ... ZAM bandwidth", and Hallraum profiles load "from ZAM in under 0.2 ms". Klangkerne thread territory for Hallraum; noted here because SoRT's IR history is named too.

## E. Naming

12. **Bond name.** V1 writes "Foveros 2.0 hybrid bond · ASSI 2.0" for the copper bond. Francis decided (N3, Dec 16) that this bond is plain copper Foveros and FOveros 2.0 is the photonic fabric only. V2 docs use "copper Foveros hybrid bond".
13. **Bond pitch 0.4 µm** is already logged by the FOveros 2.0 thread (V2-SCIENCE row 8; real hybrid bonding is 9 µm Foveros Direct, 6 µm TSMC SoIC, 3 µm next). Not re-litigated here.
14. **Audio API name (cross-ref only).** Hub says "Intel × B&O Sound API"; Klangkerne page says "Sonica™". Klangkerne thread owns it.

## E2. Surrounding V1 pages (re-read Dec 17)

18. **"SoRT walks the same BVH the GPU uses for light"** (Klangkerne page) vs the separate 250:1-decimated `.ablx` acoustic BLAS on the same page, and vs V1 GPU formats: Elementalist RTU5 is BVH4, Druid RTU4 is BVH2. SoRT walks its own acoustic BLAS, in a format V1 never names. V2 assumes the RTU5 V2 format (BVH8 + quantized boxes).

## F. Real-world checks

15. **"World's first shipping consumer sound-ray-tracing silicon" holds.** Checked Dec 17: Xbox Series X has a dedicated audio block (convolution / Project Acoustics, wave-baked, not ray traced); AMD TrueAudio Next and NVIDIA VRWorks Audio run on GPU compute; Meta's Audio SDK acoustic ray tracing is software. The only dedicated sound-ray-tracing hardware found is a research design (Sejong University, "Sound Tracing" poster, Hot Chips 29, 2017), never shipped. Sources: [Hot Chips 29 poster](https://old.hotchips.org/wp-content/uploads/hc_archives/hc29/HC29.23-Posters-Pub/HC29.23.p20-Sound-Tracing-Hong-SejongUniv-v01.pdf), [Meta Audio SDK](https://developers.meta.com/horizon/blog/acoustic-ray-tracing-audio-sdk-meta-quest-developer-social-presence/), [AMD TrueAudio](https://www.wikipedia.org/wiki/AMD_TrueAudio).
16. **"0.0% frame cost" is true for compute, not for memory.** The acoustic BLAS sits in the same bLLC as the graphics BVH and pulls bLLC/ZAM bandwidth. The cost is tiny but not zero. V1's claim is about the render path ("never touches the render path"), so it stands as written; V2 should not stretch it to memory.
17. **Energy per ray-step in V1 is high for 04A.** 210 mW / 96M steps/s ≈ 2.2 nJ per step (but 86 pJ from the 2.44 G/s line, see #6). A fixed-function node test plus a 64-byte node fetch from local SRAM is in the tens of pJ on a 7 nm-class node (my estimate, no measured figure). V1's figure is roughly 100× above that. Not an error a reader would catch, but it is the main V2 headroom (round 1, S2).

## Not conflicts (checked)

- 6,144 ray-paths = 64 sources × 32 rays × 3 bounces. Consistent.
- 96M ray-steps/s × 2.67 ms ≈ 256k steps per block ≈ 42 steps per ray-path: plausible for an 8,400-triangle proxy over 3 bounces.
- HRTF 720 × 2 × 256 taps × 24 bit = 1.1 MB. Correct.
- 2.67 ms = 128 samples at 48 kHz. Correct.
- Seven resolvers are listed and counted as seven.
