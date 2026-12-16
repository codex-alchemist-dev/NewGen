# Druid Xe4E core vs a real Xe3 core (Arc B390) and its "RTX 5060M" tier name

Research only, not V2; numbers only. Source: the D390 card (`Overview.txt` L788–L810): 14 Xe4E-cores, 3,584 shaders, 112 XMX4E (~553 TOPS), 56 RTU4, 2.4 GHz, 3–22 W, "RTX 5060M equivalent". Real B390: 12 Xe3 cores, 1,536 shaders, 2.5 GHz, XMX ~120 TOPS (R25; 96 XMX and 12 RT units = 8 and 1 per core, general knowledge).

| Per core | D390 Xe4E | B390 Xe3 | Ratio |
|---|---|---|---|
| FP32 lanes | 256 | 128 | 2× |
| Matrix units | 8 XMX4E | 8 XMX | 1× |
| RT units | 4 RTU4 | 1 | 4× |
| Matrix ops/clk/unit | 2,057 INT4 (553 TOPS ÷ 112 ÷ 2.4 GHz) | ~1,024 INT4-equivalent (XMX2-class 512 INT8, R24) | ~2× |

## Readings

- **"RTX 5060M equivalent" tracks FP32.** D390 gives 17.2 TFLOPS at 2.4 GHz. The real RTX 5060 Laptop has 3,328 CUDA cores at ~2.5 GHz, about 16.6 TFLOPS (general knowledge, not fetched). That is ~1.04×, the same FP32-based tier-naming pattern as the Elementalist lineup (GD-1). **Backed** on FP32.
- **The balance is the reverse of Xe5's.** Druid doubles lanes per core but keeps 8 matrix units, and its RT is 4 per core, like Xe5. TMU/ROP counts are not stated for Druid, so its fill/texture balance can't be checked (DR gap).
- **XMX4E ~2× per unit per clock vs real XMX2/Xe3-class**, at INT4. The XMX5 text's "2× XMX4E" then puts XMX5 at ~4× XMX2 per clock at equal precision, before sparsity. This fits the Overview's "+340% AI TOPS/unit vs Xe2" (4.4×) as a dense per-clock figure (refines GD-9).
- **Power:** the card says "22W peak"; the 553 TOPS route (`efficiency/backing-routes.md`) uses 3–5 W sustained. Both fit inside the "3W – 22W (adaptive)" range.

Mismatches only:
- **DC-1 (L):** Druid TMU and ROP counts are not stated anywhere in V1, so fill and texture can't be checked against the "RTX 5060M" claim.
- **GD-9 refined:** +340% ≈ dense INT4/FP4 per-clock uplift (~4× XMX2), not per-unit TOPS (6.6×).
