# Round 129: H1 assumption audit (ZAM row-grain activation)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: H1 (round3/11 line 20), rank 37: the ZAM logic base die drives grain-select so a 64 B grain opens instead of a whole row. Estimate (round3/loop2_top5.py): 192 W x 50 % random x 40 % activation x (1 - 64/1024) = **~36 W at 20 TB/s** (~19 % of ZAM power); ~1.5 W at 176 W undocked; ~1 % of the ZAM logic die.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** (incl. Tile/ZAM and SKU pages) for row buffer, activation, sub-array, page size, bank, refresh near ZAM/DRAM: **no row/bank/activation detail for ZAM in V1.** The only pJ/bit figures are the photonic fabric ("~0.08 pJ/bit vs ~2.5 pJ/bit electrical", "448 Tbps ... 0.08 pJ/bit"). G.
- Kept inputs: ZAM 1.2 pJ/bit (192 W at 20 TB/s, Francis kept); one ZAM die size 13.84 x 12.0 mm; ZAM logic base die exists ("logic in ZAM base die", Elementalist targets.md, extended by C5). G.
- Not a re-proposal: no row-granularity mechanism is in V1 or V2 notes. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| NVIDIA Fine-Grained DRAM (MICRO 2017): reducing effective row size "in an area-efficient way" cuts wasteful row-activate energy in low-locality apps; overall **2x energy efficiency vs HBM2**, 4x bandwidth, +19 % GPU performance iso-bandwidth | G (abstract) | research.nvidia.com FGDRAM page |
| Half-DRAM (ISCA 2014): half-row activation for high bandwidth and low power | G (title) | computer.org ISCA 2014 |
| AMD US 12,763,111 B2: segmentation logic moved from DRAM dies to the logic die; in-DRAM area 14 % -> 1.01 % routing | G (round 3, patent) | round3 |
| NVIDIA subchannels (HPCA 2017) | G (title) | utexas.edu HPCA 2017 Subchannels |

FGDRAM's 2x (whole-system) is consistent with, and larger than, H1's ~19 % (activation-only). The mechanism is well grounded.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| 50 % of traffic is row-miss random | A | High for GPU raster streaming, plausible for RT/BVH and KV gather |
| 40 % of ZAM energy is activation | A | FGDRAM's 2x total implies activation+datapath is a large share for low-locality traffic; 40 % sits within that |
| 64 B grain out of a 1 KB row | A | ZAM row size is not in V1; if rows are already 512 B, the saving falls to ~(1-64/512) = 88 % of the estimate, ~32 W |
| **Double-count risk:** the kept 1.2 pJ/bit may already include fine-grained activation | **A, new** | 1.2 pJ/bit is ~3x below typical HBM-class figures; if ZAM got there partly via small rows, H1's increment shrinks. Needs Francis to say what 1.2 pJ/bit includes |

## 4. Trade-offs (up front)
- A 64 B grain loses row-buffer hits for streaming traffic; the base die must switch grain per access (open-page for streams, grain for random). A.
- Gain is docked-only in practice (~36 W at 20 TB/s vs ~1.5 W at 176 W undocked). G (model).
- Grain-select wiring through the hybrid bond / TSV stack to every sub-array; AMD's patent puts the cost at ~1 % routing. G/A.

## 5. Ranking
Kept at **1.07** (rank 37). FGDRAM strengthens the mechanism, but the double-count risk on the kept 1.2 pJ/bit offsets it. No change to rank_all.py.

## 6. What would have to come true
1. Francis states whether ZAM's 1.2 pJ/bit assumes full-row or fine-grained activation. Open (new question).
2. ZAM row size (V1 silent). A.
3. Base-die grain-select fits within the ZAM logic die at ~1 %. A.

> **Update (round 185):** HBM interface alone is 0.29-0.5 pJ/bit (ISSCC 2023 / VLSID 2025). HBM4 is 20-40 % better than HBM3E with no absolute pJ/bit published. ZAM 1.2 is ~2-2.5x below HBM4 (A), not 3x, and is mostly array-side, so the activation share looks plausible. The double-count question stays open. No re-rank. See round185/193-H1-SECOND-PASS.md.
