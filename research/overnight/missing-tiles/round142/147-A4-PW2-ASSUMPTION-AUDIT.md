# Round 142: assumption audit of A4+PW2 (on-package 48 V power delivery with Intel GaN stages)

Research only. Proposed; Francis decides. Not V2.

## What A4+PW2 is
A4 (r1) is an on-package power-conversion layer. PW2 (r11) adds Intel GaN power stages and a NewGen GaN EPR charger, so one GaN chain runs from the wall to the core. Status E: it is the input stage for the FOveros 2.0 "Deep-stack power spine" (#5 in the FOveros 2.0 V2 proposed technologies, under Francis's Dec 16 approval of FOveros 2.0). The spine starts at a backside feed of about 1.4 V and uses per-tier switched-capacitor 2:1 regulators (1.4 -> 0.7 V). A4 is the step before that: 48 V -> ~1.4 V, inside the package.

## V1 check (grep of Intel/Eventide/**, style and script stripped)
- PowerVia (112 hits): PowerVia 2.0 backside PDN on 04A, PowerVia 1.5 on 06E, and backside power on 14A-E. All of these are on-die power distribution. V1 has no conversion stage on the package.
- "PMIC pre-programmed from predicted load" (TD page, r1). The PMIC is off-package, and HWTD drives it.
- U7-576HK AFFINITY table: Unleashed 300 W "Docked", "Dock power delivery only", "requires a compatible power-delivery dock". V8 HyperBOOST "requires external PSU + cooler, auto-disabled on battery" (95 hits).
- X9 Unleashed is 2,000 W (kept floorplan input). V1 names no 48 V, FIVR, IVR or DLVR. This is a true gap. The single "48 V" grep hit is a false match (Elementalist text).
- Not a re-proposal of the spine: the spine regulates per tier from ~1.4 V. A4 makes the ~1.4 V from 48 V.

## Arithmetic (A unless noted)
- 2,000 W at ~0.8 V is 2,500 A at the cores.
- Two stages: GaN 48 -> 1.4 V at 92.5 % (A), then the spine's SC 2:1. The spine doc assumes 85 %.
  - At 85 %: 2,544 W in, 544 W lost on the package.
  - At 90 %: 2,402 W in, 402 W lost.
  - **The SC efficiency is the biggest lever.** Each point is worth ~27 W at 2 kW, and the loss heat must go into the thermal model (it is not in the B6c 2 kW runs).
- Current at each voltage, through 200 µOhm of path (Vicor's example figure):

| Voltage | Current | I²R loss at 200 µOhm |
|---|---|---|
| 48 V | 50 A | 0.5 W |
| 12 V | 201 A | 8 W |
| 1.4 V | 1,721 A | 592 W |

  So the 1.4 V rail can only travel sub-millimetre distances. **The GaN stages must sit under or beside each tile, distributed, and not as one converter.**
- At 2.5 A/mm² (the spine doc's TSV rating), the 1.4 V feed needs ~635 mm² of via area. B6c is 4,164 mm², so that is ~15 %. It fits, but it competes with the photonic and signal escape.
- Docked 50 A at 48 V through the dock contacts. r11 said ~42 A, which was at the tile power, before conversion loss.

## Precedent (web-checked this round)
- **Intel Foundry 300 mm GaN-on-Si chiplet, 19 µm thick, with Si PMOS logic on the same chiplet.** It blocks 78 V and its inverters switch in 33 ps. It was presented at IEEE IEDM, Dec 2025, aimed at "smaller voltage regulators placed closer to the processor" (SemiEngineering, Intel-sponsored; G for existence, vendor claims A).
  - 78 V of blocking covers a 48 V input, and the integrated logic means the driver and controller sit on the same chiplet. This is the DrGaN stage PW2 named, now as an Intel Foundry chiplet that can go on a package.
- **Vicor 48 V factorized power architecture (All About Circuits, Jul 2026).**
  - 48 V carries 1/8 of the current of 6 V and has 64x lower I²R loss.
  - Current multipliers: 600 A each, 5 A/mm² continuous, under 100 ns transient, 1.5 mm thick (vendor, A).
- Earlier (r1): FIVR, DLVR, Tesla Dojo and Cerebras vertical power. Infineon has vertical power modules for AI silicon (search title only).

## What changes
- Confidence 0.7 -> 0.8. Intel's own GaN chiplet now matches PW2's role, and Vicor's 48 V figures ground the input stage. Value 0.36 -> 0.42, rank 52. The reason comment is on the rank_all.py line.
- Spelled out: A4 = the 48 V -> ~1.4 V input stage that feeds the approved spine. Distributed GaN chiplets sit under or beside each high-power tile, and the 48 V plane runs in the package.

## Trade-offs, stated up front
1. **Conversion heat on the package: 400-550 W at 2 kW docked.** The floorplan's 2 kW runs count tile power only. The VC-fin dock canon must carry the loss too, so a re-run is needed with the stages placed. The hot spots move to the converter sites.
2. Area and escape: ~15 % of the package area for the 1.4 V vias, plus the GaN chiplets' own footprint.
3. Two ranges: 48 V is docked (and EPR AVS up to 48 V). On battery (V1 Supersaver 0.5 W to the undocked 176 W) a separate low-current path is needed (LP Island LDO/SC, r1). A4 does not make battery modes more efficient.
4. Only top SKUs benefit. U7's 300 W docked gains a little; X9's 2 kW and Xeon gain a lot. Reach is 2.5 of 6.
5. Dependency: the spine's per-tier SC regulators (approved FOveros 2.0 tech) must exist. A4 alone only moves the 48 V -> 1.4 V step.

## Open question for Francis
Q: Should the X9/Xeon package carry its own 48 V input stage (distributed Intel GaN chiplets under each high-power tile, feeding the FOveros 2.0 power spine), with the conversion heat (~400-550 W at 2 kW) added to the dock thermal budget?
