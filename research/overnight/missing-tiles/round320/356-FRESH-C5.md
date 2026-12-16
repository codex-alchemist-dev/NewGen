# r320 — Freshness pass, rank 42: C5 = tile-tech Z3 (decode GEMV in the ZAM base die)

**Status:** extension of the kept "Logic in the ZAM base die" (v2-docs elementalist/targets.md l.19; memory NOTES.md l.22 lists missing-tiles C5 as a candidate). Proposed, Francis decides. No re-score.

## Trade-off first
Samsung's own phase-3 plan (processor under the DRAM) keeps stacks to about 4-high because of heat. Compute under a ZAM stack has the same limit: every watt in the base die must pass up through the DRAM tiers, so C5 should stay a low-power GEMV/MAC engine for decode, not a general processor. It must not raise ZAM retention temperature on the B6c bottom-edge bank.

## What is new (Dec 2026)
- **SK hynix (Notebookcheck, Dec 8 2026, citing Chosun):** exploring MAC operations in the HBM base die, aimed around 2030, still under review. Rationale quoted: most inference calculations are simple MACs. Samsung's earlier HBM-PIM cut energy by more than 60% in a Xilinx Alveo test.
- **Samsung, Hot Chips 2026 (Tom's Hardware):** three phases. cHBM = memory controller and SRAM repair move into the base die. aHBM = processing elements under the DRAM for memory-bound work, plus telemetry, aging sensors and self-test in the base die. zHBM = processor under the DRAM, about 70% lower I/O power, about 4-high stacks. No firm dates.

## Effect on C5
- Grounding is stronger: two memory vendors now put MAC/PE logic in the base die on their roadmaps. C5's decode op (earlier r18 estimate about 3.2x on 70B decode) matches aHBM's "memory-bound work" target.
- aHBM's base-die telemetry and aging sensors match the kept HWTD-sensor rule (Francis, Dec 16 19:08) and the reliability ageing monitors. Worth noting as a "based on" line, not a new item.
- Confidence could be argued up, but vendor timelines run to about 2030, so the score is unchanged (value 0.70, rank 42).

Sources: https://www.notebookcheck.net/SK-hynix-wants-its-HBM-to-share-the-GPU-s-AI-workload.1471888.0.html ; https://www.tomshardware.com/tech-industry/semiconductors/hot-chips-2026-samsung-reveals-a-three-phase-hbm-roadmap-that-puts-logic-and-compute-inside-memory-zhbm-ultimately-stacks-dram-directly-on-top-of-the-processor ; origin/v2-docs elementalist/targets.md l.19 ; eventide/memory/NOTES.md l.22.
