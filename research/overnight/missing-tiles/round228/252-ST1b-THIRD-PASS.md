# Round 228: ST1b third pass (decoder IP for the 97 Druid-only SKUs)

Rank 25, status E. Research only, proposed; Francis decides. Reuses the kept Elementalist V2 decoder cores (GDeflate/Zstd/LZ4 + GACL).

## The assumption that could move
ST1b assumes Windows' asset path can use a fixed-function decoder, and its value rests on #3, a 2:1 asset compression ratio (A).

## New evidence
- Microsoft DirectX blog (11 Mar 2026): DirectStorage 1.4 public preview adds **Zstandard** to a "multi-tier decompression framework with CPU and GPU paths"; Microsoft open-sources a Zstd GPU decompression compute shader, "initially optimized for content chunked to 256KB or smaller". The Game Asset Conditioning Library (GACL 1.0 preview) gives "up to a 50% improvement in Zstd compression ratios" and DirectStorage 1.4 reverses its shuffle transforms for BC1/BC3/BC4/BC5 (BC7 later). AMD/NVIDIA/Qualcomm driver work in H2 2026; Intel "in the months ahead". No fixed-function engine path is mentioned. Existing games need re-built assets.

## What changes
- Format target confirmed: Zstd with ≤256 KB chunks plus GACL un-shuffle for BC1/3/4/5 is now Microsoft's PC path, matching the kept Elementalist decoder set (Zstd + GACL). Proposed: ST1b's decoder must accept those chunk sizes and do the GACL un-shuffle in hardware.
- Integration: since DirectStorage has only CPU and GPU tiers, the Druid driver exposes ST1b as its "GPU path" (the driver runs the decode on the fixed-function block instead of the compute shader). No OS change needed. (A, driver design.)
- #3: GACL's up-to-50 % better Zstd ratio suggests the effective asset ratio can rise above 2:1 for conditioned content (A; "up to" vendor figure). Not raised in the model.

## Verdict
- Confidence kept at 0.8. Rank 25 holds; top 10 unchanged. Q10 (round 37) stays Francis's call.
