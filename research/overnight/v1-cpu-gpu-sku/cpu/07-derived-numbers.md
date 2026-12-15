# CPU cores: derived numbers rebuilt from V1 claims + real PTL / Lion Cove baselines

Inputs: V1 CPU pages (dossiers `01`–`05`), CORE_SPECS in the SKU model, SKU matrix, overview core charts (`06`). Real baselines (web-checked Dec 15): Panther Lake Core Ultra X9 388H = Cougar Cove P-core 5.1 GHz, Darkmont E-core 4.0 GHz, Darkmont LP-E 3.7 GHz, 18 MB L3 ([Notebookcheck](https://www.notebookcheck.net/Intel-Core-Ultra-X9-388H-Processor-Benchmarks-and-Specs.1148259.0.html)). Lion Cove backend: 6 integer ALUs, 4 SIMD pipes, 3 store-address AGUs, ROB 576 ([Chips and Cheese](https://chipsandcheese.com/2024/06/03/intels-lion-cove-architecture-preview)); Cougar Cove is 8-wide decode (R5) and assumed Lion-Cove-class in the backend (no public Cougar Cove port count found). Physics judgement is the coordinator's; this file gives arithmetic.

## 1. Single-thread performance implied by V1's own IPC and clock claims (vs PTL P-core = 1.00)

ST ≈ (IPC vs baseline) × (clock / baseline clock).

| Core | V1 IPC claim | V1 clock | Baseline (real) | Derived ST vs PTL P-core | What V1 implies instead |
|---|---|---|---|---|---|
| UHP Solar Eclipse | +18% vs PTL P-core | 6.0 GHz turbo | Cougar Cove 5.1 GHz | 1.18 × 6.0/5.1 = **1.39×** | V1's "+67% peak clock" assumes a 3.6 GHz baseline → 1.18 × 1.67 = 1.97× |
| UHP with V8 | same | 10 GHz burst | 5.1 GHz | 1.18 × 10/5.1 = **2.31×** (+131%) | page "V8 ST +210%" (3.1×) needs a ~3.8 GHz baseline |
| DP Sunset Cove | +38% vs PTL P-core ("highest IPC in lineup") | 5.2 GHz | 5.1 GHz | 1.38 × 5.2/5.1 = **1.41×** | — |
| UHE Lunar Eclipse | ST +52% vs PTL LP-E; "≥ PTL P-core ST" | 4.8 GHz | LP-E 3.7 GHz | 1.52 × PTL LP-E ST | parity with the P-core holds only if PTL P-core ST ≤ 1.52 × LP-E ST. The clock ratio alone is 5.1/3.7 = 1.38, so the Cougar Cove : Darkmont IPC ratio must be ≤ 1.10 (H6) |
| LPE Darkmont | +22% IPC at same V/f ("same IPC class") | 3.0 GHz | PTL E-core 4.0 GHz / LP-E 3.7 GHz | 1.22 × 3.0/4.0 = **0.92× PTL E-core**; 1.22 × 3.0/3.7 = 0.99× PTL LP-E | V1's comparison table gives PTL E-core turbo as **2.8 GHz** (real 4.0, R19) |
| SPE Venusmont | no ST IPC claim; MT +280%, density +320% vs PTL E-core | 3.6 GHz | PTL E-core 4.0 GHz | if both are per equal area: per-core throughput 3.8/4.2 = 0.90× PTL E-core; with clock 0.90× → IPC ≈ **1.0× a 9-wide Darkmont from a 4-wide core** | baseline not stated on the page |

Finding **DN-1 (Medium)**: by V1's own IPC and clock claims, **DP (1.41×) matches or edges out UHP (1.39×) in single-thread at max turbo**. UHP's "fastest" position rests on V8 bursts. The overview chart agrees: DP's IPC is drawn above UHP's (CH-7).

## 2. Width, ROB and ports vs the IPC claims

| Core | Decode | ROB | Ports / backend (V1) | Real reference | Notes |
|---|---|---|---|---|---|
| UHP | 8-wide | "streamlined", "thermally-limited" (no number) | not given | Cougar Cove 8-wide, Lion Cove ROB 576 | +18% IPC with the same decode width and a smaller-than-DP OOO window. V1 credits the gain to L0 + 4 MB L2 + TBM. |
| DP | 10-wide | 720 shared (SVG "shares 720-entry ROB pool") | per thread: 4 INT ALU, 2 FP/vec, 2 load, 1 store, 1 AGU = 10; 20 total, "disjoint" | Lion Cove 6 INT ALU, 4 SIMD, 3 store AGUs; ROB 576 | **DN-2 (High)**: if ports are a hard 10/10 split, one DP thread has 4 INT ALUs and 2 FP pipes vs Lion Cove's 6 and 4, yet claims +38% IPC over the P-core. Width ratios are 1.25× decode (10/8) and 1.25× ROB (720/576). The "+2.4× ROB" stat needs a ~300-entry baseline (R6). The +38% only fits if one thread can use all 20 ports when its sibling is idle (open question in `02`). |
| SPE | 4-wide | "streamlined" | not given; full-width AVX-512 "sized identically to those in the DP core" | PTL Darkmont 9-wide (3×3), 416-entry window | ~1.0× Darkmont IPC from 4-wide (section 1) + DP-size AVX-512 per core inside "9 cores per UHP area" (M-level, `03`). |
| UHE | 6-wide | "efficiency-sized" | not given | PTL LP-E = Darkmont 9-wide | V1: "real-world instruction streams rarely sustain more than 5–6 useful instructions per cycle". The chart IPC of 4.18 sits inside that. |
| LPE | "PTL E-core width" (= 9-wide in reality) | "compact" | "minimal dispatch width" | Darkmont 9-wide | "architecturally identical" to PTL Darkmont but +22% IPC at same V/f; the page credits the node, the comparison table credits cluster L1 + LP L3 (`05` #1). |

## 3. Clocks across the 107 SKUs (CORE_SPECS × suffix `clockMult`)

| Core | Page max turbo | SKU range | Distinct values | Above page max |
|---|---|---|---|---|
| UHP | 6.0 | 5.2 (I3-537T) – 6.0 (X9-599HKX) | 5.2, 5.3, 5.4, 5.7, 5.8, 5.9, 6.0 | none |
| DP | 5.2 | 4.5 – 5.2 | 4.5 … 5.2 | none |
| SPE | 3.6 | 3.2 – 3.6 | 3.2, 3.4, 3.5, 3.6 | none |
| UHE | 4.8 | 3.0 (A5-554V) – **5.1** (P9-597DXL, P9-598DXXL) | 18 values | **4 Atom Ultra SKUs** (P9-594DX 5.0, P9-596HXL 4.9, P9-597DXL 5.1, P9-598DXXL 5.1) |
| LPE | 3.0 | 2.3 (A3-533U) – **3.1** | 2.3 … 3.1 | **4 Atom Ultra DXXL SKUs** at 3.1 |
| V8 HyperBOOST | 10 GHz ("10 GHz. All 8.") | 8.6 – 10.0 | 8.6, 8.8, 9.0, 9.5, 9.7, 9.8, 9.9, 10.0 | — |

- **DN-3 (Medium)**: the phone tier runs UHE and LPE above their page maximums (UHE 5.1 vs 4.8; LPE 3.1 vs 3.0) through Atom tier `uheTurbo` overrides and DXL/DXXL `clockMult` > 1.0. The phone UHE (5.1) matches the real PTL P-core turbo.
- **DN-4 (High)**: **locked SKUs print a V8 HyperBOOST clock.** 46 SKUs carry a V8 value; only 12 are unlocked (10 HK + 2 HKX). Example: U9-594H subtitle "up to 5.7 GHz (9.5 GHz HyperBOOST)", I3-537T "(8.6 GHz HyperBOOST)", and a "UHP V8 HyperBOOST (peak)" row. V1 says V8 is "Unleashed AFFINITY™ only" and Unleashed is "only exposed on unlocked SKUs". (Their AFFINITY grid correctly shows V8 "—" for locked parts, so the same page contradicts itself.)
- **DN-5 (Low)**: V8 is binned (8.6–10.0 GHz), but every page says "10 GHz" and "effective 10 GHz throughput"; only X7-579HKX and X9-599HKX reach 10.
- **DN-6 (Low)**: Core i500 subtitles print "4 TOPS AI (NPU)" (the GNA alone) while the family is defined as "NO NPU".
- Header intent vs binning: see `skus/model-intent-notes.md` (fixed clocks per the header, turbo binned per the later comment).

## 4. Real-world facts found in this pass

- **R19**: V1 Darkmont comparison table gives "PTL E-core max turbo 2.8 GHz". Real Core Ultra X9 388H: E-core up to 4.0 GHz, LP-E up to 3.7 GHz (Notebookcheck). So Eventide LPE (3.0) clocks 25% below the PTL E-core it rebins.
- Lion Cove backend 6 INT ALU / 4 SIMD / ROB 576 (Chips and Cheese): the baseline for DN-2.

## 5. Open questions (via coordinator)

1. Can one DP thread use all 20 ports when alone? (decides whether +38% IPC is reachable)
2. Is UHP meant to lose ST to DP at max turbo (DN-1), with V8 as its whole edge?
3. Should locked SKUs show a V8 clock at all (DN-4)?
4. Are phone UHE/LPE allowed above the core pages' max turbo (DN-3)?
