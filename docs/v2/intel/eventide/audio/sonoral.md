# Sonoral™ V2 (SoRT pipeline spec · Intel · Eventide)

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


Working notes from the "Design Sonoral and AcoustX V2" thread (Dec 17 2026). Document only: pipeline, technologies, decisions, sources. No page plans.

**Status: Proposed, round 1.** Nothing here is Kept. Francis decides. Hardware numbers come from the SoRT thread (`audio/sort/`, PR 476) and are cited, not re-derived. The SoRT thread owns the silicon; this file owns the pipeline that runs on it.

> **Superseded figures (round 14 read-back):** Throughput figures here (85×, 522,000 paths, 139 mW bound, 5.6 mW) are round 1–2 history. Latest: ~121× worst of five scenes (743k paths per die), 4.7 mW reference scene, per [FIGURES.md](FIGURES.md) and [sonoral-v2-summary.md](sonoral-v2-summary.md).

**Figure sheet:** [FIGURES.md](FIGURES.md) (latest value per item). File format: [ablx-v2.md](ablx-v2.md). Companion file: [acoustx.md](acoustx.md) (the open API Sonoral implements). Round 2: [sonoral-round-2.md](sonoral-round-2.md) (whole pipeline priced: 5.6 mW reference scene). Round 3: [sonoral-round-3.md](sonoral-round-3.md) (itemised power, Timewarp waterfall ≈1.3 ms wired, bake measured). Round 4: [sonoral-round-4.md](sonoral-round-4.md) (dispatch, X9 merge, compat path, Deterministic Race). Round 5: [sonoral-round-5.md](sonoral-round-5.md) (measured 76×, Atom, per-tier power).

## 1. V1 framing (read Dec 17, full text of `Technology/Sonoral`)

Quoted verbatim from `Intel/Eventide/Technology/Sonoral/index.html`.

- Identity: "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide."
- Relationship: "AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine."
- Headline block: "SoRT · Sound Ray Tracing", "AcoustX Conformant", "Intel 04A · 7.2 mm²", "Foveros 2.0 on Klangkerne", "96M ray-steps/s", "Traversal Engine, per cluster", "2.67 ms", "Audio-block deadline · 128 smp @ 48 kHz", "1–4 clusters", "Feature-uniform · quantity-scaled", "118 mW".
- Microarchitecture: "Five blocks. One deadline." and "every block exists because a closed-form acoustic quantity wanted silicon."
- Block table: Traversal Engine TE (96M ray-steps/s @ 210 mW peak), Diffraction Unit DU (2.4M edge evaluations/s), Binaural Divergence Unit BDU (512 paths/frame forked · 1.08× ray overhead), IR Assembler IRA (8-frame history · 2,048-tap staging buffer), Material LUT (64 × 8 bands × 16-bit = 8 KB · 1-cycle).
- Tiers (V1 tier table, paraphrased; not a verbatim quote): Core 500 ×1, 6,144 ray-paths, 64 sources; Laptop-class ×2, 12,288, 128; Xeon 500 ×4, 24,576, 256.
- Tier rule: "Scaling is feature-uniform and quantity-scaled."
- Fixed resolvers: "Seven resolvers. Zero shaders." Distance Attenuation, Doppler, Material Coefficient Fetch, UTD Edge Diffraction, Woodworth ITD / Head-Shadow ILD, Source Directivity, Ambisonic / HOA Encode.
- Memory: "One cache. One exception." and "The design duplicates nothing — except one 8 KB table, on purpose."
- Scheduling: "SoRT never arbitrates: its scheduling domain is the audio block, alone, always. That is why its frame impact is exactly 0.0% and why its latency has no long tail."
- Benchmark (64 sources × 32 rays × 3 bounces, 48 kHz / 128-sample blocks): Power 1,840 / 1,120 / 640 / 118 mW (CPU / GPU compute / GPU RTU-shared / SoRT); motion-to-ear 62 / 41 / 18 / 6.4 ms; frame impact −4.1% / −7.8% / −11.2% / 0.0%; diffraction "none / faked", "none", "none", "full UTD".
- Counterargument kept on record: the dual-GPU RTU4 offload "works. It ships nowhere."
- Design debts (kept as V1 wrote them): "Geometric acoustics fails below ~200 Hz" (Tiefton owns below the 180 Hz crossover); "The acoustic BLAS is a bake-time cost" (about 4 s per reverb zone); "The HRTF individualization ceiling".

Surrounding V1 read for this page: `Technology/AcoustX`, `Tile/Klangkerne` (Sonica, 6.5 ms full-RT, 2.9 ms raw, 31 mW raw, 118 mW), hub `Intel/Eventide/index.html`, `GPU/Elementalist` (RTU5, Symbiotic BVH Pipeline), `GPU/Druid` (RTU4), `Technology/ThreadDirector`, `assets/tile-catalog.js`, the SKU generator.

## 2. V1 conflicts that touch the pipeline

Full list in `audio/sort/v1-conflicts.md`. The ones that change what this page says:

| # | V1 says | Problem | Proposed V2 handling |
|---|---|---|---|
| C1 | "Five blocks." Block table lists four (TE, DU, BDU, IRA); LUT is the fifth | Counting only | Keep "Five blocks. One deadline." and name the LUT as the fifth block explicitly |
| C2 | Material LUT "64 × 8 bands × 16-bit = 8 KB" | 64 × 8 × 16 bit = 1 KB | V1 arithmetic error. Logged; V2 uses 1 KB (P5). Superseded Dec 18: Francis chose 8 KB as V1 states (sort/round-10-lut.md).*(Superseded Dec 18: Francis chose the 8 KB LUT as V1 states; 128 entries × 16 half-octave bands, see [sort/round-10-lut.md](sort/round-10-lut.md).)* |
| C3 | "96M ray-steps/s @ 210 mW" and "9 ns bLLC round-trip would cost ~22 potential ray-steps" | Two rates, 2.2 nJ/step vs 86 pJ/step | Reconciled in SoRT round 2 §1: logic about 2.4 G steps/s, memory holds it to 0.1–0.2 G steps/s |
| C4 | "The acoustic BLAS lives in shared bLLC (Kache Kore)" | Atom has no Kache Kore | ~~Atom BLAS in ZAM/DRAM~~ **corrected Dec 18:** Atom has LPDDR6X only (no ZAM); SoRT owns the answer ([sort/V2-REPORT.md](sort/V2-REPORT.md) §0) |
| C5 | Motion-to-ear 6.4 ms (Sonoral) vs 6.5 ms (Klangkerne) | Rounding | Use 6.5 ms on both pages in V2 (Klangkerne owns the headline) |
| C6 | V1 tier table rows Core 500 ×1, Laptop-class ×2, Xeon 500 ×4 | Phone tier (Atom, Atom Ultra) is ×2 in the generator, not named here | Name the phone tier in the tier table; no new tier |
| C7 | "Zero watts" in AcoustX; "Unaddressed silicon draws nothing but leakage: 1.8 mW" in Klangkerne | Two different claims on one page family | Cross-referenced in acoustx.md, Q4 |

## 3. Pipeline spec (proposed)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#3-pipeline-spec-proposed-from-audiosonoralmd). Sonoral cites it; it does not model hardware.

## 4. Tier table (proposed, SoRT round 2 §4, Q1 "one cluster = one die")

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#4-tier-table-proposed-sort-round-2-4-q1-one-cluster--one-die-from-audiosonoralmd). Sonoral cites it; it does not model hardware.

## 5. Benchmark block (SoRT column filled, proposed; superseded by round 2 R11, 5.6 mW)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#5-benchmark-block-sort-column-filled-proposed-superseded-by-round-2-r11-56-mw-from-audiosonoralmd). Sonoral cites it; it does not model hardware.

## 6. Open questions (for the coordinator, then Francis)

- **Q1. Closed (Dec 17, coordinator).** LUT logged as V1 arithmetic error; page uses 1 KB (P5). Superseded Dec 18: Francis chose 8 KB as V1 states (sort/round-10-lut.md).
- **Q2.** S5 treelet cache (P8): V1's "One cache. One exception." sentence is the main V1 line this changes. Keep, or rewrite with the sorted-locality alternative (no S5, about 7× at mid values)?
- **Q3.** Benchmark SoRT column (§5): filled as a bound (about 139 mW). The SoRT thread should extend its model to DU, BDU and IRA to replace the bound.
- **Q4.** Sonica vs AcoustX (cross-ref to acoustx.md Q1): does `listener.h` reach SoRT through Sonica, or directly?

## 6b. Conflicts logged for Francis (not decided)

- Motion-to-ear: Sonoral 6.4 ms vs Klangkerne 6.5 ms (C5). Francis to pick one figure.
- "Five blocks" with four listed (C1). Francis to confirm the LUT is the fifth block.
- Atom's acoustic BLAS: V1 says bLLC (Kache Kore); Atom has none (C4). Modelled in SoRT round 2, Francis to choose the home.
- Tier naming: phone tier (Atom, Atom Ultra, ×2 in the generator) not named on Sonoral (C6).
- "Zero watts" (AcoustX) vs 1.8 mW leakage (Klangkerne) (see acoustx.md A1).
- Sonica vs AcoustX naming (acoustx.md A3, Q4).

## 7. Sources used

- V1: `Technology/Sonoral`, `Technology/AcoustX`, `Tile/Klangkerne`, hub, SKU generator (`scripts/eventide-sku-model.js`), tile catalog.
- SoRT V2 (PR 476, branch `claude/project-thread-ig95ld`): `audio/sort/round-1-proposals.md` (S1–S13), `round-2-energy.md`, `v1-conflicts.md`, `tools/energy_model.py`.
- Real-world checks: as listed in `audio/sort/v1-conflicts.md` §F (no shipping dedicated sound-ray-tracing hardware found; Sejong University Hot Chips 29 research design).
