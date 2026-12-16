# Round 121: ST1b assumption audit (decoder IP for the 97 Druid-only SKUs)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: ST1b, the remainder of ST1 (round10/19) after the P2P NVMe/UFS -> GPU-queue path merged into tile-tech IO4 (round41).
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- All 108 hits for "DirectStorage" across the V1 Eventide tree describe "Intel DirectStorage 2.0 — a staged data path from DDR6 through ZAM to the Kache Kore bLLC". **No decompression stage is named in it on any SKU.** G.
- "decompress" appears only with IAA (and compression with QAT) on the 6 Xeon 500 pages (e.g. SKU/X9-599HKX). Those are Elementalist SKUs anyway. G.
- Kept decision (read-only, v2-docs elementalist game-compression.md): Elementalist V2 has hardware GDeflate/Zstd/LZ4 + GACL decoders on the 10 Elementalist SKUs. ST1b does **not** duplicate it; it reuses that decoder-core design for the 97 SKUs that list Arc Druid + 2DKanvas only. G (from round10 re-scope).
- Not a re-proposal: the 97 Druid-only SKUs have no named decode stage in V1 or V2. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| PS5 fixed-function Kraken decoder: typical 8-9 GB/s out, max 22 GB/s, ~9 Zen 2 cores' worth | G | AnandTech "Storage Matters" p2 |
| Xbox Series X decoder (BCPack/zlib): typical 4.8 GB/s, max 6 GB/s, ~5 Zen 2 cores' worth | G | AnandTech "Storage Matters" p2 |
| Both consoles chose a small fixed-function block over CPU or shader decode, on a mid-range SoC | G | same |
| Xeon QAT/IAA already do hardware (de)compression in V1 | G | V1 SKU pages |
| DirectStorage GPU (shader) GDeflate decode is the fallback a Druid iGPU would use today | G (known API path; round10 cite) | round10 sources |

The console precedent is the strongest support so far: a ~5-9-core-equivalent decoder fits in a console SoC as a minor block, which backs the ~0.6-2 mm2 estimate in order of magnitude.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| 8 pJ/B fixed-function vs 80 pJ/B shader decode | A | Order of magnitude is consistent with consoles offloading 5-9 cores; no measured pJ/B found |
| Atom UFS 2:1 -> 14 GB/s out at ~0.1 W; Core Ultra NVMe 48 GB/s out at ~0.4 W | A (arithmetic on A pJ/B) | 14 GB/s x 8 pJ/B = 0.11 W; 48 x 8 = 0.38 W: arithmetic OK |
| Area 0.6-2 mm2 | A | Plausible vs console precedent; no die shot measurement |
| 2:1 game-asset ratio | A | In line with Kraken/BCPack typical-to-raw ratios (8-9/5.5 and 4.8/2.4) |
| 06E placement (mid-load logic) | A | Node rule fit; Francis's call |

## 4. Trade-offs (up front)
- Atom phone SKUs ship small games; the decoder's gain there is load time and battery on app/asset loads, not frame rate. Value is concentrated on Core / non-HX Core Ultra gaming laptops. A.
- Shader decode on Druid costs GPU time during streaming; a fixed block frees it but adds ~1-2 mm2 on 97 SKUs' I/O path. A.
- One IP vs two: sharing the Elementalist decoder cores keeps formats identical across families, but ties Druid SKUs to Elementalist's format roadmap. S.

## 5. Ranking
Kept at **1.33** (consolidated rank 26). Console precedent strengthens grounding, but the pJ/B figures stay A and phone-SKU value is low; no change to rank_all.py.

## 6. What would have to come true
1. Measured or published per-byte energy for a fixed-function decoder near 8 pJ/B. A.
2. Francis confirms Druid lines get a decode block (Question 10 in round37). Open.
3. DirectStorage 2.0 (V1 name) accepts a non-GPU decode queue for Druid SKUs. S.

> **Update (round 177):** Area is now anchored on CAST synthesis figures. The LZ4 core at 7 nm is 42.6 k gates + 549 kbit at ~3.9 GB/s. 48 GB/s is ~0.25 mm² for LZ4, or ~0.5-1 mm² with GDeflate/Zstd, against the 0.6-2 mm² assumed earlier. See round177/183.
