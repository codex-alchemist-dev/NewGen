# Druid Xe4E core vs a real Xe3 core (Arc B390) and its "RTX 5060M" tier name

Research only, not V2; numbers only. Source: the D390 card (`Overview.txt` L788–L810): 14 Xe4E-cores, 3,584 shaders, 112 XMX4E (~553 TOPS), 56 RTU4, 2.4 GHz, 3–22 W, "RTX 5060M equivalent". Real B390: 12 Xe3 cores, 1,536 shaders, 2.5 GHz, XMX ~120 TOPS (R25; 96 XMX and 12 RT units = 8 and 1 per core, general knowledge).

| Per core | D390 Xe4E | B390 Xe3 | Ratio |
|---|---|---|---|
| FP32 lanes | 256 | 128 | 2× |
| Matrix units | 8 XMX4E | 8 XMX | 1× |
| RT units | 4 RTU4 | 1 | 4× |
| Matrix ops/clk/unit | 2,057 INT4 (553 TOPS ÷ 112 ÷ 2.4 GHz) | ~1,024 INT4-equivalent (XMX2-class 512 INT8, R24) | ~2× |

## Readings

- **"RTX 5060M equivalent" holds on FP32 and matches on AI** (corrected Dec 16, GX-1: NVIDIA lists boost 1,455–2,497 MHz, so the 5060 Laptop spans 9.7–16.6 TFLOPS and D390 is 1.04–1.78×; see `gpu/14-sku-gpu-vs-rtx50-laptop.md`). The real RTX 5060 Laptop has 3,328 CUDA cores, boost 952–1,455 MHz, TGP 45–100 W, **9.68 TFLOPS FP32** and 572 AI TOPS ([Notebookcheck](https://www.notebookcheck.net/Nvidia-GeForce-RTX-5060-Laptop-Benchmarks-and-Specs.934941.0.html)); R29. D390 gives 17.2 TFLOPS at 2.4 GHz, **1.78×** its FP32, and 553 vs 572 TOPS (0.97×) on AI. So the tier name undersells D390's FP32 and matches its AI. **Backed**, and an Extend on FP32. (Correction: the first version used a 2.5 GHz desktop-like clock and got 16.6 TFLOPS / 1.04×; the web check replaced it.)
- **The balance is the reverse of Xe5's.** Druid doubles lanes per core but keeps 8 matrix units, and its RT is 4 per core, like Xe5. TMU/ROP counts are not stated for Druid, so its fill/texture balance can't be checked (DR gap).
- **XMX4E ~2× per unit per clock vs real XMX2/Xe3-class**, at INT4. The XMX5 text's "2× XMX4E" then puts XMX5 at ~4.0× XMX2 per clock (2 × 2,057 = 4,114 vs 1,024 INT4-equivalent). That is **+300%**, not the Overview's "+340%" (4.4×). The extra ~10% is not reproduced (GD-9 stays open):
  - Clock doesn't supply it: XMX5 runs at 2.5 GHz vs the B580's 2.85 GHz, which pulls the per-unit ratio down (0.88×), and lineup TOPS don't scale with the 2.5–3.3 GHz boost (L12).
  - Per-unit TOPS vs B580: 6.6× (as printed, mixed precision) or 3.3× (both at INT8), neither 4.4×.
  - Sparsity (up to 1.8×) overshoots: 4.0 × 1.8 = 7.2×.
  - The one basis that lands near 4.4× is per-unit INT8 TOPS against a Lunar Lake Xe2 iGPU XMX (~67 TOPS / 64 units, general knowledge, not fetched): 4.82 / 1.05 ≈ 4.6×. It is a candidate only.
- **Power:** the card says "22W peak"; the 553 TOPS route (`efficiency/backing-routes.md`) uses 3–5 W sustained. Both fit inside the "3W – 22W (adaptive)" range.

Mismatches only:
- **DC-1 (L):** Druid TMU and ROP counts are not stated anywhere in V1, so fill and texture can't be checked against the "RTX 5060M" claim.
- **GD-9 (still open):** the dense per-clock chain gives +300%. The extra 10% of "+340%" has no V1 basis; the nearest candidate is a Lunar Lake Xe2 baseline (unverified).
