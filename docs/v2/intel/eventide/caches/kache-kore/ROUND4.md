# Kache Kore round 4 (PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 17 2026. Stacked on round 3 (PR 603, waiting for Francis). Docs only, product voice, no page plan. `kache_round4.py` prints every number here. Tags: `F` Francis, `C` coordinator, `U` tile doc unchecked, `A` assumption made here.

## 1. Per-bank retention rung on X9 (85 °C)

Setup:
- X9 hot tier: 384 banks (ACTIVE.md), each 1.0 × 10⁸ bits, or 1.6 × 10⁶ SECDED (72,64) words.
- A bank passes a rung if no word has two bits whose DRV sits above the rung. DRV per bit is DRV₀ (83 mV at 85 °C) plus k × local mismatch.
- Each bank also carries its own bank-to-bank Vt offset, σ 10 mV `A`.
- HWTD parks each bank at the lowest rung it passes: 0.30, 0.35 or 0.45 V, plus the back gate. Monte Carlo over 384 banks.

| Grounded case | σVt at the cell | 0.30 V | 0.35 V | 0.45 V | Fails 0.45 V | X9 step-1 Kache at 85 °C |
|---|---|---|---|---|---|---|
| Si-class AVt 1.0 mV·µm, minimum device, k 1.2 | 45 mV | 25% | 74% | 0% | 0% | 20.2 mW |
| AVt 1.0, 4× device area, k 1.2 | 22 mV | 100% | 0% | 0% | 0% | 18.0 mW |
| AVt 1.5, 4× device area, k 1.2 | 34 mV | 100% | 0% | 0% | 0% | 18.0 mW |
| AVt 0.5, minimum device, k 1.2 | 22 mV | 100% | 0% | 0% | 0% | 18.0 mW |
| AVt 1.0, 4× device area, k 2.5 (round 2's harsher k) | 22 mV | 22% | 63% | 15% | 0% | 21.2 mW |
| AVt 0.5, 4× device area, k 2.5 | 11 mV | 100% | 0% | 0% | 0% | 18.0 mW |

**Read:**
- In every grounded case, every bank holds at 0.45 V or below. No bank needs repair or a higher rail.
- At a Si-class AVt with minimum devices, three quarters of the banks sit on the 0.35 V rung. That costs 2.2 mW at 85 °C on X9 (20.2 against 18.0 mW).
- Per bank, the tail is shorter than for the whole array (10⁸ bits against 4 × 10¹⁰), so more banks reach 0.30 V than round 3's whole-array figure suggested.
- The per-bank rung makes variation a sub-mW to 3 mW cost on X9 at 85 °C, not a gate.
- Open: the bank-to-bank σ (10 mV) and k. Both need a 04A array measurement.

## 2. Active-mode energy: 2DKR glyph tier (16 MB of Kache)

Inputs: 4.6 KB per glyph-phase and a 16 MB tier with 95% or better steady hits (2DKR round 12). About 12,100 glyphs per page, 86.4% on-tile hits on first load, and 1.5 nJ per blit (2DKR SUMMARY).

| | Kache at 0.4 pJ/bit (C) | Kache hot hit 0.21 (derived) | ZAM 1.2 (F) |
|---|---|---|---|
| One glyph fetch | 14.7 nJ | 7.7 nJ | 44.2 nJ |
| Page load (about 1,650 fetches) | 24 µJ | 13 µJ | 73 µJ |
| Worst case: full re-layout every frame, 120 Hz | 2.9 mW | 1.5 mW | 8.8 mW |
| Same at 240 Hz | 5.8 mW | 3.1 mW | 17.5 mW |

**Read:**
- A Kache fetch costs 5–10× a blit, so the 0.7 MB on-tile cache does real work.
- The Kache tier makes a glyph miss 3–6× cheaper than going to ZAM.
- The 16 MB tier fits inside the 64 MB set that idle step 2 keeps in SRAM. HWTD should pin it there, so typing after a long idle wakes at hot-tier latency and energy.

## 3. Active-mode energy: LLM KV cache in Kache

Assumed model shape `A`: an 8B-class model like Llama-3-8B, with 32 layers, 8 KV heads and head dim 128. That is 65,536 K and V values per token, at 128k context. KV lives mostly in the IGZO tiers, so a read costs 0.13–0.36 pJ/bit (ACTIVE.md, derived). The 0.4 pJ/bit planning figure is the upper bound.

| KV format | Per token | 128k KV | Decode KV read per token: Kache IGZO (0.13–0.36) | at 0.4 | from ZAM (1.2) | KV-bound ceiling at 48 TB/s |
|---|---|---|---|---|---|---|
| FP16 | 128 KB | 16 GiB | 17.9–49.5 mJ | 55 mJ | 165 mJ | 2,800 tok/s |
| FP8 | 64 KB | 8 GiB | 8.9–24.7 mJ | 27 mJ | 82 mJ | 5,600 tok/s |
| FP4 | 32 KB | 4 GiB | 4.5–12.4 mJ | 14 mJ | 41 mJ | 11,200 tok/s |

- Fit: FP8 KV (8 GiB) fits X9's 16 GB Kache in its IGZO tiers, about 11.4 GB. On a 12 GB part it would take nearly all of the IGZO capacity (about 8.6 GB). FP16 at 128k does not fit any part. HWTD would need to partition Kache when an LLM is running.
- Prefill writes cost 0.1–0.4 µJ per token. That is trivial.
- Refresh: IGZO hold for 8 GiB of KV is 0.07 mW at 85 °C. "Decay-aware refresh" (missing-tiles C1) therefore saves almost no energy. Its value lies elsewhere, so it should not be argued on power.
- Whole-token view: weights still come from ZAM, because they don't fit beside the KV. An 8B model at FP8 is about 82 mJ per token at 1.2 pJ/bit. Memory energy per token is then about 91–110 mJ with KV in Kache, against about 165 mJ with everything in ZAM: about 35–45% lower. At FP4 weights it is about 46–54 mJ against 82 mJ.
- The missing-tiles brief (C1: "213 → 50 mJ/token") assumed a different split. It has not been checked against these inputs.

## 4. Open

1. Bank-to-bank Vt spread and k, which need a 04A array measurement.
2. The LLM shape is an assumption. A different model scales KV linearly with layers × KV heads × head dim.
3. HWTD's Kache partition policy between GPU, glyph tier and KV is not set.
