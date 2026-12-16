# Round 194: C7 second pass (non-volatile flop state for 04A and 14A-E tiles)

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 48, value 0.54, conf 0.6. Status E.

**Framing kept (coordinator, after r103):** on 06E tiles C7 adds nothing. It rides Francis's kept 06E ferroelectric NV flops (Vault Ferro). C7 is only the **extension of that decision to 04A and 14A-E tiles**, and Q22 is only about those tiles.

## V1 re-check
Grepped Intel/Eventide/** (style and script stripped) for MRAM, non-volatile flop/state/logic, FeRAM, ferroelectric and state retention. **Zero hits.** V1 has no NV logic state. The ferroelectric NV flops are a V2 kept decision (06E node round), not V1. G.

## New evidence
- **CEA-Leti, HZO FeRAM scaled to 22 nm** (VLSI 2026, Honolulu; DQ India, Jun 17 2026):
  - 3D HZO ferroelectric capacitors in **two BEOL integration schemes** at 22 nm;
  - 1T-1C bitcell **0.047 µm2 at 1.3 V**, about 2.5x smaller than SRAM at that node;
  - **wake-up-free** (~80 % orthorhombic phase);
  - projected 17:1 capacitors shrink the capacitor footprint to 0.0028 µm2.
  - G. The article gives no endurance or retention figure.

## What it changes
- r103 found that retention-grade STT eMRAM (10^6 cycles) caps C7 at ~274 power-cuts per day, while a ferroelectric stack lifts the cap. The open question was whether a ferroelectric stack can be dropped onto **non-06E** tiles.
- CEA-Leti shows HZO ferroelectrics going in as a **BEOL module on a standard logic node** (22 nm, two schemes). Being BEOL, it is node-agnostic in principle: it sits above the transistors, not in them. That supports reusing the kept Vault Ferro ferroelectric stack on 04A and 14A-E tiles as a BEOL add-on. A (portability) / G (BEOL demo).
- **Wake-up-free** matters for NV flops: they must restore correctly from the first cycle after a long cut, and early HZO needed wake-up cycling. G.
- Endurance is still unpublished in this source, so the 10^10 figure for HZO stays A.
- **No re-rank.** Confidence is held at 0.6 because Q22 (one NVM for MF4 + C7 on 14A-E/04A) is still Francis's.

## Rule (proposed)
- C7 on 04A/14A-E reuses the kept 06E ferroelectric stack as a BEOL module. That keeps one ferroelectric technology NewGen-wide and removes the MRAM endurance cap.
- If Francis picks eMRAM for Q22 instead, r103's deep-cut-only rule (≤~100 saves per day per tile) applies.
- Q22 lean (r103) strengthened: **HZO** for both MF4 logging and C7.

## Still open
- Q22.
- HZO endurance at the cell sizes and voltages Eventide would use.
