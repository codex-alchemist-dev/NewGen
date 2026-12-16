# Memory ladder per family vs LLM sizes (what each SKU can hold)

Research only, not V2; numbers only. Capacities from `skus/sku-matrix.csv` (ZAM or LPDDR6X, plus DDR6). Fit rule (S): 80% of memory available for weights, 20% kept for KV cache, OS and runtime. Weights at FP4 = 0.53 B/param (4.25 bits incl. block scales), FP8 = 1.06, FP16 = 2.0.

Real model anchors:
- **Kimi K3: 2.8 T parameters, MXFP4 weights, July 2026** ([Tom's Hardware](https://tomshardware.com/tech-industry/artificial-intelligence/moonshot-releases-2-8-trillion-parameter-kimi-k3)) ≈ 1.48 TB at FP4. R33.
- Kimi K2: 1 T parameters, July 2025 ([HPCwire](https://www.hpcwire.com/2025/07/16/chinas-moonshot-ai-releases-trillion-parameter-model-kimi-k2/)) ≈ 0.53 TB at FP4.
- DeepSeek-V3: 671 B total / 37 B active (general knowledge) ≈ 0.36 TB at FP4.

## Largest model that fits (billions of parameters)

| Family (memory) | FP4 | FP8 | FP16 | Real anchors that fit at FP4 |
|---|---|---|---|---|
| Atom 500 (8–48 GB LPDDR6X) | 12–72 | 6–36 | 3–19 | ~70B-class on A9 48 GB |
| Atom Ultra (12–56 GB) | 18–85 | 9–42 | 5–22 | ~70–85B on P9 56 GB |
| Core 500 (32–72 GB ZAM) | 48–109 | 24–54 | 13–29 | 70B-class (C9), not 120B |
| Core i500 (256 GB DDR6) | 386 | 193 | 102 | DeepSeek-V3 671B no; 120B–386B class yes |
| Core Ultra (64–512 GB ZAM) | 97–773 | 48–386 | 26–205 | DeepSeek-V3 on U9 ZAM; Kimi K2 only with DDR6 |
| Core Ultra + DDR6 1 TB (U9: 1.5 TB) | 2,318 | 1,159 | 614 | Kimi K2 yes; Kimi K3 (2.8 T) no |
| Core Xeon X7 (1 TB ZAM, + 1 TB DDR6) | 1,546 (3,091 with DDR6) | 773 | 410 | Kimi K2 in ZAM; Kimi K3 with DDR6 |
| Core Xeon X9 (2 TB ZAM, + 1 TB DDR6) | **3,091** (4,637 with DDR6) | 1,546 | 819 | **Kimi K3 (2.8 T) entirely in ZAM**; K2 at FP8 |

## Decode speed bound (S, bandwidth-limited, batch 1)

- Bound = ZAM bandwidth ÷ bytes read per token.
- Dense 70B at FP4 (~37 GB/token) on Core 500's ~4.1 TB/s gives ≤ ~110 tok/s.
- DeepSeek-V3-class MoE (37 B active ≈ 19.6 GB/token) on X9's 5.5 TB/s gives ≤ ~280 tok/s.
- Atom bandwidth isn't printed (ME-2), so no phone figure is given.

## Readings (nothing decided)

- **X9 holds the largest open model of 2026 (Kimi K3) in on-package memory at FP4**, with ~0.5 TB left for KV cache. No real single-package part holds 1.5 TB today (general knowledge: B200 has 192 GB HBM). This is a strong, specific product story, **Backed** by V1's own 2 TB.
- **Core Ultra U9 is the "DeepSeek-class on a laptop" part** (512 GB ZAM ≥ 0.36 TB). U9 can hold Kimi K2 only by spilling into DDR6, at DDR6 bandwidth for the spilled part.
- **Phones top out around 70–85B at FP4.** That is far above today's on-device LLMs (single-digit B, general knowledge), so the Atom memory ladder is generous for AI.
- **Core i500 has 256 GB but no NPU** (SS-4). Its AI runs on Druid XMX4E or the CPU, so the memory outruns the AI engines on that line.

Mismatches only: none. Context: the "AI headline" and "TOPS basis" questions stay open in V2 (OQ 13).
