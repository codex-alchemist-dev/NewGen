# Round 38: HNPU + LPNPU + GNA against physical limits (proposed, research only; not V2)

V1 read first (Tile/HNPU, LPNPU, GNA; baselines in 10-12). N1-N8 and the round-8 N2 sizing are not re-proposed. Always-on sensing is V1.

## Checks (C96, sims/round38_npu.*); model shapes = public 13B-class (40 layers, d 5120), assumptions
- HNPU efficiency at ~8 W: INT2 32, INT4 22.5, INT8 15 TOPS/W. Fine for 04A.
- LPNPU 88 TOPS < 1.4 W = 63 TOPS/W; published digital SRAM CIM reaches 36-89 TOPS/W INT8, so N1 holds.
- GNA 45 mW / <1 mW idle: holds (wake-word class models).

**The limit is V1's "7B-13B LLMs with full context windows" on a 6-8 W HNPU.** Decode reads all weights plus the whole KV cache per token:
| 13B, INT4 weights | KV at 128k | Per token from ZAM | 20 tok/s |
|---|---|---|---|
| Full-head FP16 KV | 107 GB | 1,093 mJ | ~22 W |
| GQA-8, FP16 KV | 21.5 GB | 269 mJ | 5.4 W |
| GQA-8, INT4 KV | 5.4 GB | 114 mJ | 2.3 W |
So V1's full-context claim at HNPU power is reached with grouped KV heads + a 4-bit KV cache (and N2 draft-and-verify on top).

**XeSS weights vs scratchpad.** V1 says the XeSS model is "~32-48 MB (INT2) SRAM resident" and the HNPU scratchpad is 32 MB, so up to 16 MB doesn't fit on-tile. Streaming the overflow at 240 fps costs 37 mW from ZAM or 3 mW from Kache.

## Items (proposed; each with what must come true)
**R38-1 · One KV format for HNPU and XMX5.** The paged, quantized KV cache is already kept on XMX5. The addition: the HNPU uses the same page format (INT4 KV, GQA-aware), so a conversation can move between HNPU (battery) and XMX5 (docked) without re-encoding its cache, at the HWTD's call. Must come true: shared page table in ZAM; INT4 KV holds quality at long context (published KV-quantization work supports 4-bit; 2-bit is where quality loss shows).
**R38-2 · XeSS weight overflow pinned in Kache.** The 0-16 MB over the 32 MB scratchpad is pinned in Kache's SRAM tier (same residency family as R34-1/R36-2/R37-1): 3 mW instead of 37 mW. The alternative, 2:4 weight sparsity (kept on XMX5 for gaming), would fit 48 MB into ~32 MB only if the model is trained for it. Francis decides which reading of "SRAM resident" he wants.

## Cross-item note
Rounds 34-38 now ask Kache for: 2D layers (0.3-4.2 GB), docked scan-out (~0.8 GB), encoder references (0.1-0.2 GB), XeSS overflow (0.016 GB). Peak simultaneous use is a docked game + stream: ~1-1.5 GB, inside V2 Kache tiers but a real share of V1's 4 GB next to BVH residency. The HWTD arbitrates residency; no new hardware.
