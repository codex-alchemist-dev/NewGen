# Elementalist V2: headline numbers re-derived (Dec 15)

## HERO LINE (approved by Francis, Dec 17 02:31 PH: "Beautiful.")
**"One GPU, from the thinnest laptop to the most powerful workstation Intel has ever built."**

Supporting numbers:
- Up to ~30× RTX 5090 raster (~45× peak)
- ~40× ray tracing effective (~25× raw)
- ~305 PF FP4 dense (X9, 4 tiles)

V1 line, kept as the record: "Intel's Xe5 flagship GPU architecture… single coherent render device"


> XMX5 count SETTLED (Francis card, Dec 16 23:14 PH): 16 full-size XMX5 per core = 3,520 per E1080 tile, run wide-and-slow. AI-mode figures re-derived at the same XMX power in ai-pf-target.md ("16 per core, wide-and-slow"): ~305 PF FP4 dense / ~593 PF sparse on four tiles (pending coordinator check).

**DECIDED (Francis card, Dec 15): the V2 page claims these V2 numbers. PAGE RULE (Francis, Dec 15 later, overrides "labelled Targeted"): specs carry NO per-spec "Targeted" labels; one TRL note at the bottom of the page, like the other NewGen pages. "Targeted/speculative" tags below are internal notes only.**

Basis: every kept V2 feature; clocks per clocks.md (E1080 base 2.5 GHz all four tiles, all-core turbo ~2.75 GHz). Reference RTX 5090: 21,760 lanes, 2.41 GHz, 1.79 TB/s, ~3,350 FP4 sparse TOPS (NVIDIA spec). All V2 figures are Targeted / speculative.

| Headline | V1 | V2 per tile | V2 x4 tiles | Main reasons |
|---|---|---|---|---|
| Raster vs RTX 5090 | ~5x / 20x | ~12x compute-bound at base (~13x turbo) | ~30x typical (memory-bound), up to ~45x compute-bound | 5.4x lanes x clock, 8 px/clk/core fill (~10x), 16 TMU/core (~11x), V1 arch factors 2.28x; 4 tiles share ZAM 42 TB/s (~23x a 5090) x ~1.3 compression + 512 MB L3/tile; SFR ~90-95% scaling |
| Real-time RT vs RTX 5090, raw / effective (V1 rule: both labelled) | 4.2x / 6.7x per tile; 16.8x / ~27x x4 | raw ~6.6x, effective ~10x at base (turbo ~7.2x / ~11x) | raw ~25x, effective ~40x | V1 6.7x x BVH8 + oriented boxes (~1.3x fewer node visits; AMD RDNA 4 precedent) x treelet prefetch (~1.2x, research) x 2.75/2.5 turbo; OMM adds up to ~2x more on alpha-heavy scenes (not in headline); BVH fits in 512 MB L3 |
| AI TOPS (dense FP4 headline; see ai-pf-target.md) | ~16,958 / ~67,830 (precision unstated) | FP4 dense ~76 PF; FP4 2:4 sparse ~148 PF | FP4 dense ~305 PF / sparse ~593 PF; ~177x a 5090 (sparse vs sparse) | 3,520 XMX5/tile (16 per core, Francis Dec 16) wide-and-slow at ~2.65 GHz / ~0.52 V in AI mode, same XMX power as the earlier 3.2 GHz point; doubled FP4/FP6 K-depth + packed FP4 on XeAVX (no sparsity); 2:4 sparsity, FP6 at FP4 rate, MXFP block scaling; V1 1.8x activation skipping stays on top as "effective" |
| IPC vs Xe2 core | 2.2x | >=2.2x held; ~2.6-3.1x with V2 IPC features | same | 512 vs 128 lanes/core; 4-issue, OoO memory returns, RF cache, thread compaction, VWS (est. 1.2-1.4x per XVE, speculative) |

Notes
- **Headline precision = dense FP4 (Francis card, Dec 16 23:14 PH); INT4 stays as a spec-table row.** V1 states AI TOPS without a precision. V2 spec sheet should list dense and sparse per precision (FP4, FP6, FP8, INT8, BF16), like NVIDIA's sheets. I assumed V1's 16,958 is dense FP4 at 2.5 GHz (9.6 TOPS per XMX5 unit).
- Raster "typical" is memory-bound: ZAM 42 TB/s peak shared by four tiles, ~1.3x from compression, L3 hit rates lift it further. Compute-bound titles scale to ~45x.
- RT raw vs effective (V1: "Raw is RTU5 silicon only … Effective adds SBP / KPA / PHR … Both figures are labeled permanently; neither collapses into a single headline number"). V2 raw = V1 raw 4.2x x the same BVH8/OBB 1.3 x treelet 1.2 x turbo factors (~0.63 of effective, V1 ratio 4.2/6.7).
- Fallback: if the efficiency route (whole-chip.md) fails and four tiles run ~1.9 GHz, raster ~24x/~37x, RT ~30x, AI ~103,000 sparse on the old V1 basis (not re-derived for the ~187/~356 PF AI-mode figures). V1's 20x / 27x still hold.

## V1 contradictions that V2 already settles (for the page rewrite)
- L3 12 MB vs 24 MB (V1 pages disagree): V2 = 512 MB stacked SRAM L3 per tile.
- ZAM 2 TB (Elementalist page) vs 1 TB (Eventide): V2 = 2 TB X9 ZAM (Francis: 256 GB/stack x 8, floorplan ruling) on-package; external DRAM (DDR, LPDDR, CAMM, LPCAMM) is standard OEM-fitted RAM on the third memory controller, not on-package and fully optional (required only on APUs with no ZAM); the third controller is one fixed unit on every SKU (unlike the optional second ZAM controller), so every SKU down to the cheapest supports up to 2 TB; the board and form factor set what is actually fitted (Francis, Dec 16).
- Xe2 "256 shaders per core": wrong, Xe2 has 128.
- RTU "industry-standard BVH4/two-wide" line: wrong (Xe2 is 6-wide); V2 = BVH8 + OBB.
- 3.2 TB/s tile bisection vs 448 Tbps FOveros: V2 = all-photonic ~1 Pbps aggregate, ~16 TB/s bisection.
- 800 GPix/s and 2,200 GT/s per tile: V2 = ~4.4 TPix/s and ~17.6 TT/s.
- ZAM 5-6 TB/s: V2 = 8 stacks, ~42 TB/s peak.
