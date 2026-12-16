# 350 · Full line-by-line read of FRANCIS-DECISIONS.md (round 314)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

Read all 165 lines of origin/v2-docs docs/v2/intel/eventide/FRANCIS-DECISIONS.md, not by keyword. Each decision is mapped to the research rows it covers or changes. Proposed only; Francis decides.

| Decision (date) | Research row | Effect |
|---|---|---|
| HWTD = scalable director cores, spares | R1-R7 (lockstep HWTD root) | handled r264 |
| Kache SRAM hot tier 04A + IGZO tiers 06E, central | C1 | basis (r299) |
| Every chip idles below 1 W; power fully dynamic | PH1, PH1-Z | not covered: idle ceiling, not standby (r311) |
| L3 24 MB/tile; CPU cache sizes | none | none |
| 04A CVD diamond carrier under backside power | TH2, TH1=T4 | lowers R_th; TH2 still measures it online. None |
| 06E SRAM rails, Inversa assist, 0.2 V floors | none | none |
| ZAM 06E-M ≥10x JEDEC retention + power-down | PH1-Z | handled r260 |
| FOveros athermal rings, NV trim, Sb2Se3, coherent Rx, cooled photonic edge | C3 (external photonic I/O) | none: on-package fabric |
| Operating range −55..125 °C external, Tj ≤ 105 °C by HWTD; cold-start rule | TH2, TH1, PH3+TH3 | HWTD thermal control is the host they already assume. None |
| Soft errors: ECC/scrub, upset counters, DICE at control | R1-R7, B1 | handled r264; B1's tags live in ECC bits, so the kept ECC is its host (unchanged) |
| Security, zero-cost only: glitch/laser/EM sensors to security tile, regulators hide per-island current, optical-tap detection via BER monitors | P1, P2, ST4+ST5, B5 | none of these is a zero-cost sensor item; all stay on the area list for Francis (FRANCIS-QUESTIONS group 3) |
| Aged islands: back-bias re-tune, Vmin step-up | A3+MF1 | in-field scan/KAT still new (reconciled) |
| 30-year life; ageing monitors to HWTD; idle self-healing | A3+MF1, MF4 | A3 reconciled; MF4 (signed RMA black box) is not a monitor. None |
| Inversa matched NC mode | none | none |
| Per-island regulators fed from a higher-voltage low-current rail; thick rails | A4+PW2, PW1, PW3+PW4 | upstream; FRANCIS-QUESTIONS group 5. None |
| Vmin Ladders, Heat-Aware Refresh Ladder, Island Sense Mesh shared with HWTD | PH1-Z, TH1=T4, TH2 | handled r298 / reconciled |
| Regulator N+1 phases, twin PLL, replaceable regulator edge tiles, replaceable light tile | R1-R7, MF4 | MF4 could log which edge tile was swapped: a note for a later pass, no re-score |
| 04A Sb contacts, 3-sheet stack, dual-Vt + back gate, Frame-Time Lanes | DBG1 | lanes act on frame time; DBG1 records misses. None |
| External DRAM optional, third controller fixed, up to 2 TB every SKU | ST3, B1 | ST3 reach flagged (r303); B1 covers it already |
| Dense FP4 headline; 16 XMX5/core | C1, C5 | none |
| Node locks, headlines | CAM1, C7 (node-lock questions) | unchanged: still Francis questions 4a/4b |

**Result:** the full read confirms the keyword sweeps for this file. No new drops or re-scores. One note: MF4's RMA black box could also record service swaps of the new replaceable regulator and light tiles (a possible small extension, not scored). Top 10 unchanged.
