# ZAM memory tile V2: round 4, taking the idle floor apart (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - §4 idle totals use the decided 0.161 W refresh basis. They are superseded by round 5 §1.4 (corrected basis) and round 6 §4 (scrub added). The floor figures in §2–§3 stand.

Status: PROPOSED. Docs only. Nothing here is decided. Francis decides.
Builds on `ZAM-V2-ROUND3.md` (accepted by the coordinator: sourced retention bins and the 640 ms baseline). The ≤5 mW per stack periphery floor now sets the idle total on every family. This round breaks it into parts, sources the starting point, and gives a stretch of ≤1 mW per stack with what must come true.

## 1. Real anchor: what a commodity DRAM die burns in self-refresh
Micron LPDDR5 MT62F512M32D1 datasheet, Table 16 (one 16 Gb die, two 8 Gb channels; full-array self-refresh, IDD6; 25/45/65 °C typical, 85 °C maximum):

| Temperature | VDD1 (1.8 V) | VDD2H (1.05 V) | VDD2L (0.9 V) | VDDQ (0.5 V) | **Power per 8 Gb channel (= per GB)** |
|---|---|---|---|---|---|
| 25 °C | 0.17 mA | 0.42 mA | 0.01 mA | 0.03 mA | **0.77 mW** |
| 45 °C | 0.23 mA | 0.75 mA | 0.01 mA | 0.03 mA | **1.23 mW** |
| 85 °C (max) | 1.2 mA | 7.0 mA | 0.2 mA | 0.6 mA | **10.0 mW** |

Reading (mine): the 1.8 V VDD1 rail feeds the internal generators (wordline boost pump and friends), and it barely moves from 25 to 45 °C. So VDD1 at 25 °C, about **0.31 mW per GB (0.6 mW per die)**, is a fair upper bound for the temperature-flat floor. Eight such dies is about **4.9 mW**, which is where round 2's 5 mW per stack came from. The rest (about 0.9 mW per GB at 45 °C) is refresh at the commodity interval.

### Side finding on the decided refresh figure (flag, not a change)
If 06E-M gives the decided ≥10× retention, the commodity refresh part (about 0.92 mW per GB at 45 °C) drops to about 0.09 mW per GB. X9's 2 TB would then cost about **190 mW** of flat refresh at 640 ms, against the **1,288 mW** that the decided 0.161 W per stack implies. The decided figure is about 7× higher than this reading. Either it includes periphery, or it was scaled from a 64 ms basis. This is round 3's open question 2, now with a number. Rounds 3 and 4 keep using the decided figure until Francis or the source thread answers.

## 2. Floor breakdown per stack (model, adds to the 5 mW design point)
Eight DRAM layers plus one 06E base die, ≤45 °C, self-refresh idle.

| Part | What it is | Base (round 3) | Rated | **Stretch** |
|---|---|---|---|---|
| Array bias | Per-layer generators: wordline boost pump, negative wordline / back-bias pump, bitline precharge and cell-plate half-voltage, references; sense-amp leakage | 3.2 mW (0.40 per layer) | 1.6 mW | **0.60 mW** (0.075 per layer) |
| Base-die retention domain | Refresh sequencer, bin and temperature-factor table, timer, per-stack temperature sensor, always-on regulator | 0.8 mW | 0.4 mW | **0.15 mW** |
| PHY park | Photonic link to the controller dark; copper wake receiver; base-die PLL | 0.5 mW | 0.2 mW | **0.05 mW** |
| Weak-row Bloom filter SRAM | 0.64 MB (5.1 Mbit) from round 3 | 0.3 mW | 0.3 mW | **~0.005 mW** (Bloom removed) |
| **Total** | | **4.8 mW** | **2.5 mW** | **0.81 mW** |

The split of the base column is my model, sized to the commodity anchor in section 1. Only the total is anchored.

## 3. Technologies (PROPOSED, product voice)

### F1. Pulse Pumps (array bias, 3.2 → 0.60 mW)
Between refresh bursts the array does nothing, so the generators stop. The boost and bias pumps run only for each refresh burst and a short charge-up before it. The rest of the time, the rails hold on their own capacitance.
- Duty: with rows refreshed every 5.12 s (round 3, ≤45 °C), the array spends well under 1% of the time refreshing. Pumps at about 2% duty, including charge-up, cut the generator share by about 50×. The figure of 0.075 mW per layer keeps a margin for references and sense-amp leakage that never turns off.
- Bitlines float between bursts and are pre-charged at the start of each burst.
- What must come true: (a) the decided 06E-M access transistor leaks low enough to hold cells with no negative wordline bias between bursts; that is the same property that gives the ≥10× retention; (b) the boost rail recovers within a few microseconds at burst start; (c) the cell-plate voltage holds on its capacitance for 5.12 s or is refreshed at a low duty.

### F2. Whisper Island (base-die retention domain, 0.8 → 0.15 mW)
The base die keeps one tiny always-on island: a slow timer, the refresh sequencer, the bin and temperature table, and one temperature read per second. Everything else on the base die is off.
- It runs near threshold on the decided 06E low-voltage rail (06E Vmin Ladder, decided Dec 16).
- Basis: always-on timer domains in microcontrollers run in the microwatt range; a refresh sequencer and a sensor read are larger but small. 0.15 mW keeps a wide margin.
- What must come true: the island's always-on regulator is efficient at sub-milliwatt load (a dedicated low-quiescent regulator, not the main per-island regulator).

### F3. Dark Park (PHY park, 0.5 → 0.05 mW)
The photonic link to the controller goes fully dark, as V1 says: "dark photonic links leak nothing". The base-die PLL stops. One copper wake receiver stays on and matches FOveros 2.0's decided Dark Links, which wake on the copper rail.
- Wake cost: PLL relock and link wake in ≤2 µs. That sits inside round 1 P1's ≤1.5 µs DDR wake class plus one PLL lock. HWTD wakes ZAM ahead of the first access when it can predict it.
- What must come true: the photonic edge has nothing in the stack itself (lasers and combs live on the cooled package edge, decided). So the stack side really is passive when dark.

### F4. Weak-Row Repair (Bloom SRAM, 0.3 → ~0 mW)
At test, the 0.2% of rows that fall in the weak bin are swapped for spare rows that tested strong. This is the row repair every DRAM already does for faulty rows, used for weak retention too. After repair every row is strong, so a stack has one refresh bin and needs no Bloom filter.
- Spare budget: 0.2% of rows, inside normal DRAM row redundancy.
- Online VRT demotions (round 3 §1.5) go into a 1,024-entry table (about 4 KB, microwatts). If it fills, the row moves to a spare at the next maintenance window.
- Refresh effect: none. The 0.2% weak share was already negligible in the rate.
- What must come true: the stack has at least 0.2% spare rows beyond its defect repair needs.

## 4. Idle totals per family (≤45 °C; refresh from round 3 Z6 + Z7)
| SKU | Stacks | Refresh (Z6 + Z7) | Total, base floor (5 mW) | Rated floor (2.5 mW) | **Stretch floor (0.81 mW)** |
|---|---|---|---|---|---|
| C3 / C9 | 2 | 0.6 mW | 10.6 mW | 5.6 mW | **2.2 mW** |
| U3 | 2 | 1.3 mW | 11.3 mW | 6.3 mW | **2.9 mW** |
| U7 | 4 | 1.3 mW | 21.3 mW | 11.3 mW | **4.5 mW** |
| U9 | 6 | 1.3 mW | 31.3 mW | 16.3 mW | **6.1 mW** |
| X7 | 6 | 5.0 mW | 35.0 mW | 20.0 mW | **9.9 mW** |
| X9 | 8 | 5.0 mW | 45.0 mW | 25.0 mW | **11.5 mW** |

- At the stretch floor, X9's whole 2 TB of ZAM idles at about **11.5 mW**, from 1,288 mW of flat refresh: about **110×**. Refresh is now the larger share on X9 and X7, and the floor is the larger share on the smaller parts.
- Against the V1 0.5 W Supersaver floor, ZAM takes 0.4% (Core 500) to 2.3% (X9).
- If the decided refresh figure is 7× high (section 1 side finding), the X9 refresh share drops further and the totals move toward the floor.

## 5. Open questions (for Francis's morning list)
1. Is the decided 0.161 W per stack refresh only? The commodity-derived reading says about 0.09 mW per GB at 640 ms (X9 about 190 mW flat), not 0.63 mW per GB.
2. Pulse Pumps: does 06E-M hold cells with no negative wordline bias between bursts? This is the property that sets F1.
3. Weak-Row Repair: confirm at least 0.2% spare rows per stack beyond defect repair.
4. Take the stretch floor (0.81 mW per stack) as the hub roll-up figure, or the rated 2.5 mW?

## Sources
- Micron MT62F512M32D1 LPDDR5 datasheet, Table 16 (IDD6 by rail and temperature). Retrieved Dec 2026.
- Round 3 sources (Liu et al. ISCA 2013; RAIDR ISCA 2012) for the bins used in section 4.
