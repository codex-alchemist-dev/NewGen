# Intel 14A-E node: V2 research notes

Status: research draft (Dec 15 2026), for coordinator review before Francis's round.
Scope: the 14A-E process node that hosts the Eventide ancillary tiles: memory controller (ZAM / DDR6 PHY), I/O, Display, Killer S1 (x2), IPU, MFX, PSM, GNA, 2DKR and the Klangkerne base die.

Labels used below:
- **[GROUNDED]**: a public Intel or third-party source supports it (source given).
- **[EXTRAPOLATED]**: NewGen's own number, built from a grounded anchor.
- **[SPECULATIVE]**: needs something to come true; the "must come true" line says what.

## 1. What is public about 14A-E

- **[GROUNDED]** Intel's public material names **14A** (risk production 2027, first node with High-NA EUV, PowerDirect backside power, "RibbonFET 2" with four stacked nanosheets). Source: Tom's Hardware, Intel 14A coverage (2026).
- **[GROUNDED]** Intel 14A: 1.3x transistor density over 18A; 15–20% perf/W over 18A, or up to 35% lower power at the same performance; three standard-cell library heights; a wider Vt range.
- **[CORRECTED Dec 15]** 14A-E is Intel's real variant (Francis: "literally those nodes"). Intel-side coverage (Wccftech, citing Ann Kelleher at SPIE 2024) gives 14A-E about **+5% performance over 14A**, with 14A-E targeted for 2027. The earlier line that no public source exists was wrong. 14A-P did not turn up in public material I searched; treat it as unverified until a source is found.

## 2. Precedent that the model can be checked against

| Item | Figure | Source |
|---|---|---|
| Intel 18A vs Intel 3 | 1.3x chip density; 38% lower power at iso-perf; PowerVia (about 10x lower worst-case droop); mask count down up to 44% | Intel 18A technology brief (Jun 2026) |
| Intel 18A Omni MIM capacitor | 397 fF/µm² (announced) | same brief |
| Intel 18A-P vs 18A | density 1x (same); +9% perf/W at iso-power, or 18% lower power at iso-perf; fully design-rule compatible; a fifth logic Vt pair; in risk production Jun 2026 | Intel 18A-P coverage, Intel VLSI 2026 newsroom |
| Intel 18A-PT | base-die variant on Intel 3-T; Foveros Direct bump-less Cu–Cu hybrid bond, pitch "less than 5 µm" (press); ~9x die-to-die bandwidth density; Clearwater Forest uses Intel 3-T base + 18A compute dies | Intel 18A brief; Tom's Hardware 18A-PT article |
| SRAM high-density bit cell | Intel 4 0.0240 µm² (27.8 Mb/mm²); Intel 18A 0.0210 µm² (31.8 Mb/mm²); TSMC N3 0.0199 µm² (33.6); TSMC N2 0.0175 µm² (38.0) | Tom's Hardware, "TSMC's N2 has a major advantage over Intel's 18A: SRAM density" |
| Intel 22 nm HD SRAM cell | **0.092 µm²** (widely published; I could not parse the WikiChip page to confirm, so verify before the page cites it) | to verify |
| Intel logic density (MTr/mm²) for 18A / 14A | **not published** in the sources I read; Intel gives only relative figures | Intel briefs |

Cross-check: 0.092 / 0.0199 = 4.6x, which matches the model's N3B SRAM factor (4.6x). So the model's SRAM anchor is the same 22 nm cell I'd expect.

## 3. Model figures (tiles_x9.json, the floorplan)

The model's node table is labelled: N4P and N3B "grounded in public density figures"; **14A-E "extrapolated from Intel 18A/14A"**; 06E and 04A "speculative".

| Node | Logic area factor vs 22 nm | SRAM density factor | Switching energy factor |
|---|---|---|---|
| N3B | 13x | 4.6x | 0.33 |
| **14A-E** | **16x** | **4.4x** | **0.22** |

Plausibility checks:

1. **Logic 16x [EXTRAPOLATED, probably too high for a wider-rules variant].** 14A-E is meant to be a higher-yield variant with wider rules, so it should sit below Intel's main 14A. Intel's 14A is only given as 1.3x over 18A, and 18A's absolute density is not published. So 16x cannot be checked against Intel, and it sits above the model's own N3B (13x). It reads as an 18A-class figure. Ask: is 16x meant for 14A or for 14A-E?
2. **SRAM 4.4x [EXTRAPOLATED, optimistic].** 4.4x is exactly the 18A cell (0.021 µm²). A wider-rules cell that is smaller than the 18A cell is unlikely. A more defensible range is **3.5x–4.4x** (cell 0.021–0.026 µm²). The V1 page says "SRAMs optimized for density", which is a different claim from "same cell as 18A".
3. **Switching energy 0.22 [EXTRAPOLATED, unverified chain].** It is a switching-energy factor, not energy per operation, so "energy/op" in the chat should be read that way. Intel's published steps (18A vs Intel 3: −38% at iso-perf; 14A vs 18A: −25–35%) compound to about 0.7x across two steps, but nothing public links 22 nm to 18A. The 0.22 figure therefore cannot be checked from public data.
4. **Area sensitivity.** Tile area for logic scales with the logic factor. If the factor falls from 16x to 12x, a logic tile gets about **33% larger** (16/12). Analog (PHY) area scales much less (see §4), so the ZAM PHY should not get the logic factor at all.

## 4. Analog, PHY and memory-interface precedent

- **Analog does not scale like logic [GROUNDED].** Siemens EDA: "Area does not scale for analog blocks in the same way as digital"; a 100 Ω poly resistor is about the same size at 28 nm as at 180 nm; an LC oscillator's inductor does not shrink. Source: Semiconductor Engineering, "Wrestling With Analog At 3nm".
- **Supply and headroom [GROUNDED].** At 3 nm the supply is going to about 1.4 V from 1.5 V, which is close to the ~1.2 V silicon band gap. A new reference design is needed. Same source.
- **SerDes is mostly analog [GROUNDED].** A SerDes is built from PLLs, band gaps, comparators and an ADC (Cadence, same source). Matching needs large devices, or stacked gates or ADC-based calibration to save area.
- **HBM base die and PHY [GROUNDED].** Samsung says PHY I/O scaling "is much more complicated" than TSV scaling. Micron says the base die has an XPU-facing PHY and a TSV PHY, is "typically the hottest part of the die", and is moving to "memory-optimized SerDes PHYs". SK hynix reportedly weighed TSMC 3 nm for HBM4E logic dies (TrendForce, Mar 2026). Sources: ServeTheHome Hot Chips, SemiEngineering "Issues Stack Up With More HBM Layers", TrendForce.
- **Implication for 14A-E [EXTRAPOLATED].** A node that is cheap for analog and I/O is the right home for PHY and I/O tiles, and the dense logic and SRAM should sit on a separate, denser die. Intel already does this on Clearwater Forest (Intel 3-T base, 18A compute dies).

## 5. Photonics

- **[GROUNDED]** Lightmatter's Passage approach is chiplets co-packaged on an optical interposer, not photonics built on the CMOS logic node (SemiAnalysis, "Beyond Advanced Packaging: Lightmatter Passage Chiplets Co-Packaged On Optical Interposer"; I read the title, not the full body).
- **[SPECULATIVE]** Photonic devices built monolithically on a 14A-E die. Must come true: a silicon-photonics module process on Intel's CMOS flow that does not hurt the transistors.

## 6. V2 innovation proposals

### Grounded (precedent exists)

- **G1. Analog host plus dense base die.** Put PHY, I/O, Display, Killer S1 and PSM on 14A-E. Put dense SRAM and logic on a denser die. Precedent: Clearwater Forest's 18A-PT-style stack. Must come true: a 14A-E base die that can take a Foveros Direct-class hybrid bond at Intel's published pitch.
- **G2. Omni MIM as the PHY/PLL decoupling and loop cap.** Baseline 397 fF/µm² (18A, announced). 1 nF ≈ 0.0025 mm². Must come true: Omni MIM (or a comparable MIM) is offered on 14A-E. Not confirmed.
- **G3. Quiet supply through backside power.** PowerVia on 18A cut worst-case droop about 10x against frontside delivery, which should help the PLL and PHY rails. Must come true: PowerDirect's benefit to the analog rail is quantified by Intel (not public yet).
- **G4. Wide-Vt analog library.** Intel 14A has a wider Vt range and 18A-P has five Vt pairs. Use a high-Vt set for band-gap and LDO headroom at 1.2–1.4 V. Must come true: the Vt set is offered on 14A-E.
- **G5. Design-rule compatibility from the parent node.** 18A-P is "fully design-rule compatible" with 18A, so IP moves without redesign. Apply the same rule to 14A-E and 14A, so the PHY does not need a new layout. Must come true: Intel confirms it for 14A-E.

### Speculative (needs a named thing to come true)

- **S1. SRAM at 4.4x (18A cell).** Must come true: Intel publishes a 14A-E cell area at or below 0.021 µm². Otherwise use 3.5–4.4x.
- **S2. Memory PHY with the equaliser moved off-tile.** Keep only the analog front-end on 14A-E and put the DSP equaliser on a denser die. Grounded in §4, since analog is the part that does not scale. Must come true: the die-to-die link cost (latency, power) is acceptable. Not quantified.
- **S3. 0.4 µm hybrid-bond pitch (V1 Klangkerne page).** Intel's published Foveros Direct figure is "less than 5 µm" (press), so 0.4 µm is about 12x finer than anything Intel has published. Must come true: Intel's roadmap shows sub-micron bonding. Until then, label as NewGen's target and use 5 µm as the grounded figure.
- **S4. Monolithic photonics on the 14A-E I/O die.** See §5. The grounded path is a photonic chiplet on an optical interposer.

## 7. Checks on the V1 14A-E claims (coordinator)

1. **Stat block "+62% perf/mm² vs 14A, −48% active power vs 14A"** sits in the Intel 14A-E section of the Eventide page. There is no source. A variant with wider rules gaining perf/mm² over its parent is unusual, so it needs a source or a re-label.
2. **"+54% PPW vs Intel 14A, −61% idle leakage vs 14A, +22% IPC"** sits next to the 06E Low Power Island text on the same card. Check which node these figures describe.
3. **2DKR area.** V1 Eventide page says ~4 mm². The floorplan (floorplan-x9.md) has 9.6 mm² on 14A-E (3.1 × 3.1 mm). One of them must change.
4. **Hybrid-bond pitch 0.4 µm** on the Klangkerne page. See S3.

## 8. Downstream impacts (to the coordinator, for other V2 pages)

- **ZAM memory-controller tile** (14A-E, 140 mm² in the model, 8 HBM4E-class PHY + DDR6). The PHY should use the analog scaling rule, not the logic factor. Area is most sensitive to the 16x figure.
- **Klangkerne base die** (18 mm² on 14A-E) and its 0.4 µm bond claim (S3). If the bond pitch is kept, the Klangkerne and ZAM stack pages must say "NewGen target".
- **I/O (51 mm²), Killer S1 (33), IPU (30), Display (29), MFX, PSM, GNA (minimum-leakage)**. Same area factor and energy factor, so every power number on these pages moves with 0.22.
- **06E sibling thread** (branch `claude/06e-node-v2` exists). The FUTURE-V2 note proposes ZAM DRAM cells on 06E-M with a 06E base die. If the base die moves to 06E, the 14A-E controller and PHY assumptions change. Both threads must share one ZAM decision.
- **Eventide X9 floorplan** (fp.py, tiles_x9.json). Update the 14A-E node row once the 16x / 4.4x choice is made, and re-run the layout.
- **2DKanvas page** (2DKR, 14A-E) and the V1 2DKR area (§7.3).

## 9. Open questions for Francis (for a decision card after the coordinator check)

1. Keep 14A-E at 16x logic and 4.4x SRAM as labelled extrapolations, or re-anchor to a haircut from 14A and label that?
2. Keep the 0.4 µm bond pitch as a NewGen target, or move to Intel's published <5 µm?
3. Should the SRAM and PHY sit on 14A-E at all, or move the dense blocks to a denser base die (G1)?

## Sources

- Intel Foundry 18A technology brief (2026-06): intel.com/content/dam/www/central-libraries/us/en/documents/2026-06/foundry-18a-technology-brief.pdf
- Intel Foundry VLSI 2026 newsroom: newsroom.intel.com/?p=8806
- Tom's Hardware, "Intel details 14A performance and new 'Turbo Cells'" (2026)
- Tom's Hardware, "TSMC's N2 process has a major advantage over Intel's 18A: SRAM density"
- Tom's Hardware, "Intel Foundry Roadmap Update: new 18A-PT variant that enables 3D die stacking, 14A process node enablement"
- Semiconductor Engineering, "Wrestling With Analog At 3nm"; "Issues Stack Up With More HBM Layers"
- SemiAnalysis, "Beyond Advanced Packaging: Lightmatter Passage Chiplets Co-Packaged On Optical Interposer"
- TrendForce, SK hynix reportedly weighing TSMC 3 nm for HBM4E logic dies (2026-03-20)
- NewGen repo: Intel/Eventide/index.html, Intel/Eventide/Tile/{ZAM,Klangkerne,MFX,KillerS1,GNA,PSM,IPU,Display,IO}/index.html, floorplan `tiles_x9.json` and `floorplan-x9.md` (project files)

## 10. Stacking role (added Dec 15, per Francis via coordinator)

Francis's direction: in V2, anything can stack through Foveros 2.0 across nodes, and the strongest stacking is on 04A. Logic-on-logic is allowed, not just cache-only stacking. Stacking was part of how V1 packed so much performance into one die, and most compute and GPU tiles were meant to be stackable. 14A-E is "less strong than 04A" for stacking, but it can still take a stack.

- **[NEWGEN DESIGN CLAIM, not Intel-public]** Foveros 2.0 stacking strength by node: 04A strongest, 14A-E weaker. Intel's public material does not give stacking strength per node, so the ranking is ours. Must come true: Intel publishes or confirms Foveros 2.0 bond limits for 14A-E.
- **Role 1: I/O / PHY base die under denser tiers.** 14A-E hosts the analog and PHY, and a denser tile stacks on top. This mirrors Klangkerne (18 mm², 14A-E base die) under SoRT (7.2 mm², 04A). Grounded in the analog-does-not-scale point in §4 and in the Clearwater Forest precedent in §2.
- **Role 2: memory-controller base for ZAM.** The ZAM controller sits on 14A-E with its PHY, and dense ZAM stacks sit above it. This depends on the 06E ZAM base-die decision (§8), so both threads must agree.
- **Role 3: logic-on-logic cap.** A 14A-E tile can carry a stacked 04A or 06E tile on top, but the bond pitch and thermal limits (§6, S3) become the binding constraint. Must come true: a stacked-die thermal budget for a 14A-E base die, which is not yet modelled. Micron notes the base die is typically the hottest part of the stack, which is a real constraint.

Downstream: the X9 floorplan and the Klangkerne and ZAM stack pages should show the stacking direction (which tile is the base), since the footprint is set by the base die (fp.py already models stacked tiles as footprint = top logic die).

## 11. Re-anchored numbers (coordinator decision, Dec 15)

Decision: **re-anchor** to Intel's published 14A figures instead of keeping NewGen extrapolations. 14A-E is Intel's node, so its numbers should come from Intel, with a stated haircut for the E variant's relaxed rules. Francis: 14A-E is cheap and reliable, and we place no important or size-scaling tiles on it. The method below supersedes the 16x / 4.4x / 0.22 values in §3 once approved.

### Method

1. **Logic density, 14A = 1.3 x 18A.** Grounded: Intel, 14A is 1.3x transistor density over 18A (Tom's Hardware, Intel 14A coverage).
2. **Logic density, 18A vs 22 nm.** **Not published by Intel** (Intel and TSMC have not disclosed MTr/mm² for 18A in the sources I read). This is the single open input. Working value: **18A logic = 12x vs 22 nm (ASSUMPTION, to be confirmed).**
3. **14A-E logic = 14A x (1 - h).** Haircut h for the relaxed rules is an assumption: **h = 10%**.
   - 14A = 1.3 x 12 = 15.6x
   - 14A-E = 15.6 x 0.90 = **14.0x** (provisional; replaces 16x)
   - Coordinator's expectation was about 15x. 14.0x is within range; the gap is set by h.
4. **SRAM.** Keep **4.4x** (the 18A HD cell, 0.021 µm² vs 0.092 µm² at 22 nm). Intel has not published a 14A cell area (grounded: no source found). A relaxed-rules cell would be larger, so 4.4x is optimistic; keep it and flag it until a 14A-E cell is published.
5. **Switching energy from Intel's perf/W claims.**
   - 14A vs 18A: "over 15% performance per watt" (grounded, Kelleher SPIE 2024). Energy at iso-perf factor = 1/1.15 = **0.87x of 18A**.
   - 14A-E vs 14A: "another 5%" performance (grounded). Treated as ~5% perf/W for the energy factor (ASSUMPTION): 0.95x.
   - 14A-E energy factor = E(18A) x 0.87 x 0.95 = **0.83 x E(18A)**.
   - E(18A) vs 22 nm is **not published** (open input). The old model value of 0.22 for 14A-E implies E(18A) = 0.22 / 0.83 = 0.27 vs 22 nm. **Keep 0.22 as provisional** until E(18A) is set.

### Table (re-anchored)

| Factor | Old (model, §3) | Re-anchored | Basis |
|---|---|---|---|
| Logic density vs 22 nm | 16x | **14.0x** | 1.3 x 18A (12x assumed) x 0.90 |
| SRAM density vs 22 nm | 4.4x | 4.4x (kept) | 18A HD cell; no 14A cell published |
| Switching energy vs 22 nm | 0.22 | 0.22 (provisional) | 0.83 x E(18A); E(18A) unpublished |

### Open inputs (for the coordinator)

- 18A absolute logic density vs 22 nm (assumed 12x).
- 18A absolute switching-energy factor vs 22 nm (implied 0.27 by the old 0.22).
- Haircut h for 14A-E relaxed rules (assumed 10%).
- 14A-P: not found in public material; do not cite until a source is found.

### Downstream

Logic area at 14.0x vs 16x: logic tiles grow by 16/14 = **+14%** (smaller than the +33% for a drop to 12x). The PHY and analog stay on the non-scaling rule (§4). Update fp.py tiles_x9.json 14A-E row, the ZAM/I/O/Killer S1/IPU/Display area pages, and every 14A-E power number on the energy factor once E(18A) is set.
