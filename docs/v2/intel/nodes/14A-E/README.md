# Intel 14A-E node: V2 research notes

**LOCKED — Dec 16 2026 20:48 PH (Francis). Any change needs Francis's explicit go-ahead.**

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

**Status: REJECTED (Francis, Dec 18: all V2 proposals rejected for now; his own decisions stand).** Kept for the record.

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

1. **Stat block "+62% Perf/mm² vs 14A, −48% Active power vs 14A"** is NOT on the 14A-E card. It sits on the **04A** card (`Intel/Eventide/index.html`, "Tiles built on 04A ... HNPU +62% Perf/mm² vs 14A −48% Active power vs 14A +38% Max clock headroom"). The earlier note was wrong. The 04A-vs-14A claim is V1 framing to keep, not a 14A-E claim.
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

Francis's direction: in V2, anything can stack through FOveros 2.0 across nodes, and the strongest stacking is on 04A. Logic-on-logic is allowed, not just cache-only stacking. Stacking was part of how V1 packed so much performance into one die, and most compute and GPU tiles were meant to be stackable. 14A-E is "less strong than 04A" for stacking, but it can still take a stack.

- **[NEWGEN DESIGN CLAIM, not Intel-public]** FOveros 2.0 stacking strength by node: 04A strongest, 14A-E weaker. Intel's public material does not give stacking strength per node, so the ranking is ours. Must come true: Intel publishes or confirms FOveros 2.0 bond limits for 14A-E.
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

## 12. V1 framing (verbatim, Dec 15, per Francis via coordinator)

Francis: framing and exact words matter as much as specs. Every V1 14A-E tagline, claim, stat and badge is quoted below with its file. V2 must stay consistent with these, or the conflicts in §12.3 must be settled first.

### 12.1 Verbatim V1 text

**Eventide overview card** (`Intel/Eventide/index.html`)
- Hero: "Intel 04A · 0.4nm  Intel 06E · 0.6nm  Intel 14A-E" (14A-E has no nm figure; 04A and 06E do)
- "Intel 14A-E Extended Mature Node" / "Battle-proven 14A for cost-optimal, reliable ancillary tiles"
- "Process generation: 14A architecture, extended yield variant (14A-E)"
- "RibbonFET generation: 3rd-gen RibbonFET with Backside Power Delivery"
- "Extension differences: Wider design rules for higher yield; SRAMs optimized for density"
- "Cost role: Most cost-efficient node on package; reduces BOM on non-critical tiles"
- "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic"
- Badge: "Mature · High-yield baseline"
- Thread Director: "Process node Intel 14A-E (scheduler logic)"
- 2DKR card: "2DKR · Intel 14A-E · Dedicated 2D Silicon"; "Process Intel 14A-E · ~4 mm²"

**2DKanvas page** (`Intel/Eventide/GPU/2DKanvas/index.html`)
- "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"
- "Intel 14A-E Modernised Blitter Engine"; "Sub-ms UI Latency"; "<1W Active"
- "Die area ~4 mm² (Intel 14A-E)"
- "By moving all 2D composition to a dedicated tile built on Intel 14A-E, the Eventide APU achieves something no competitor can: the desktop is completely invisible to the 3D GPU."

**Memory controller / ZAM** (`Intel/Eventide/Tile/ZAM/index.html`)
- "Intel 14A-E Controller"; "CONTROLLER SILICON · INTEL 14A-E PROCESS"
- "The 14A-E process choice — rather than the 04A used for compute tiles — is deliberate: memory controllers are not frequency-bound workloads."
- "14A-E efficiency process node"; "Process Intel 14A-E"

**Klangkerne** (`Intel/Eventide/Tile/Klangkerne/index.html`)
- "Intel 14A-E + 04A"; "18 mm² Base die · Intel 14A-E"; "7.2 mm² SoRT die · Intel 04A"
- "joined by a Foveros 2.0 hybrid bond at 0.4 µm pitch"; "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch" (V1 spells it "Foveros" on this page; corrected Dec 18 from an earlier misquote, see `V1-AUDIT.md`)
- "2.1B transistors" (on the base die)

**GNA** (`Intel/Eventide/Tile/GNA/index.html`)
- "Intel 14A-E (enhanced for minimum leakage)"; "14A-E process node for minimum leakage power and always-on viability"

**IPU** (`Intel/Eventide/Tile/IPU/index.html`)
- "Intel 14A-E (Lunar Lake / Meteor Lake era)"

**MFX** (`Intel/Eventide/Tile/MFX/index.html`)
- "MFX QuickSync Low-Power on Intel 14A-E is the architectural heart of efficient media consumption"
- "MFX QuickSync Low-Power on 14A-E delivers up to 35% lower power consumption than Panther Lake's previous-gen QuickSync"
- Chart: "1.85W PTL QuickSync (Previous Generation) · 1.2W MFX QuickSync LP (Intel 14A-E) · 1.15W BionzXR (Decode)"

**Killer S1** (`Intel/Eventide/Tile/KillerS1/index.html`)
- "Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E"
- "The S1 re-engineers these OPPO innovations for Intel's 14A-E Eventide APU package"
- "all converge in a single FOveros 2.0-integrated tile on Intel 14A-E"
- "Package FOveros 2.0 Photonic Substrate Interconnect · Lightmatter photonic fabric · unified memory"

**Display, I/O, PSM** (`Intel/Eventide/Tile/Display/index.html`, `.../IO/index.html`, `.../PSM/index.html`)
- "Unified Display Engine · Intel 14A-E"; "One Controller. Six Displays. No Limits."
- "I/O Controller · Intel 14A-E"; "Every Wire. Every Protocol. One Tile."
- "Platform Security & Management · PSM Tile · Intel 14A-E"; "Security Beneath the Software"

**Tile catalogue and sizing** (`Intel/Eventide/assets/tile-catalog.js`, `assets/tile-sizes.js`)
- Catalogue taglines: MFX "Streaming, without the power tax."; GNA "The engine that never sleeps."; I/O "Every wire, every protocol, one tile."; PSM "Security beneath the software."; Killer "Eight bands. One intelligence."; IPU "201 megapixels. Zero compromise."; Display "One controller. Six displays. No limits."; 2DKanvas "Purpose-built 2D silicon. Zero shaders. Zero waste."
- tile-sizes.js comment: "real 14A's headline advantage over 18A is power delivery (2nd-gen "PowerDirect" backside power), not raw density, which is why fabs keep I/O-class logic on cheaper/older nodes ... 14A-E (every ancillary tile ...) is the least dense and sized up accordingly."
- Code: `NODE_DENSITY = { "04A": 1.0, "06E": 1.15, "14A-E": 1.4 }` with comment "least dense — every ancillary/fixed-function tile"

**SKU pages** (`Intel/Eventide/SKU/*/index.html`, 107 files, generated by `scripts/generate-eventide-skus.js`)
- "Lithography (Ancillary): Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA"
- "Base Die: 18 mm² · Intel 14A-E"; "Node: Intel 14A-E" (2DKR); "IPU Version: Intel IPU 8.2 (Intel 14A-E)"

**Adjacent V1 pages that name 14A (not 14A-E)** (`CPU/Darkmont`, `CPU/LunarEclipse`, `Intel/Eventide/index.html`)
- "Darkmont on 06E delivers +22% IPC over the identical architecture on Panther Lake's 14A node"
- "+54% PPW over Intel 14A" (06E card), "−61% Idle leakage vs 14A"
- "+62% Perf/mm² vs 14A, −48% Active power vs 14A" (04A card)

### 12.2 What V1 frames (to keep in V2)

- 14A-E is a **cost and reliability** node: "cost-optimal, reliable ancillary tiles", "most cost-efficient node on package", "reduces BOM on non-critical tiles", "Mature / High-yield baseline".
- It is **not** the performance node: 04A carries compute; 14A-E carries "every ancillary tile".
- Its choice is **deliberate** for memory: "memory controllers are not frequency-bound workloads".
- It is **least dense** (tile-sizes.js): the sizing model treats 14A-E as the least dense of the three nodes.

### 12.3 Conflicts V2 must settle (coordinator)

1. **Density.** V1 says 14A-E is "least dense" (tile-sizes.js, factor 1.4 vs 04A 1.0). The floorplan's node table says 14A-E is **16x** logic and **4.4x** SRAM vs 22 nm, which is denser than N3B (13x). The two cannot both stand. The re-anchored 14.0x (§11) is still denser than N3B, so it conflicts with "least dense" too.
2. **Panther Lake's node.** V1 says Panther Lake runs on "14A" (Darkmont "on 14A", "Panther Lake's 14A node"). Public Intel material I have read says Panther Lake is on 18A, with 14A due in 2027. Needs a V1 fix or a justification.
3. **Ancillary tile in the 2027 node.** V1 IPU badge "Intel 14A-E (Lunar Lake / Meteor Lake era)" dates 14A-E to older products. Those shipped on older nodes. Wording error or real claim; needs a fix.
4. **2DKR area.** V1 says "~4 mm²" (2DKanvas page, Eventide index). Coordinator: the floorplan's 9.6 mm² is the current figure. V1 is stale.
5. **Hybrid-bond pitch.** V1 says "0.4 µm pitch" (Klangkerne, twice). Intel's public Foveros Direct figure is "less than 5 µm" (press). Keep as a NewGen target and say so, or change.
6. **Hero nm labels.** "Intel 04A · 0.4nm" and "Intel 06E · 0.6nm" carry nm figures; "Intel 14A-E" does not. Add one, or drop both.
7. **Thread Director node.** The Eventide card says "Process node Intel 14A-E (scheduler logic)". The Thread Director page (`Intel/Eventide/Technology/ThreadDirector/index.html`) places the P-cores on 04A and names no node for the scheduler itself. Check which node the scheduler logic is on.

### 12.4 Consistency rules for V2

- Keep "cost-optimal, reliable ancillary tile" and "least dense" as the framing unless §12.3(1) is settled as "not least dense".
- Keep the memory-controller rationale verbatim in spirit: "not frequency-bound".
- Don't call 14A-E a performance node anywhere.

### 12.5 Coordinator rulings (Dec 15)

Rule: V1 wording is canon wherever a route can back it. Only real-world factual errors are corrected.

1. **"Least dense"**: no conflict. It means least dense of NewGen's three nodes (14x < 60x < 85x). Keep the words.
2. **Panther Lake's node**: V1 "14A" is a factual slip. Panther Lake ships on Intel 18A. V2 says 18A. Corrected in V2 text.
3. **IPU "Lunar Lake / Meteor Lake era"**: unsettled. No route found that backs a 14A-E IPU in those products. Coordinator to decide.
4. **2DKR area (~4 mm² in V1 vs 9.6 mm² in the floorplan)**: the coordinator has the 9.6 mm² figure as the current one, sized from V1 parts. Unsettled whether to change V1 or keep both. Coordinator to decide.
5. **0.4 µm hybrid-bond pitch**: a NewGen design value, so V1 wording is canon. Intel's published figure (<5 µm, press) is noted here as a real-world reference, not a correction.
6. **nm labels (04A 0.4nm, 06E 0.6nm, 14A-E none)**: unsettled. No route for a 14A-E nm value. Coordinator to decide.
7. **Thread Director scheduler node**: unsettled. V1 Eventide card says 14A-E; ThreadDirector page places P-cores on 04A and names no node for the scheduler. Coordinator to decide.

### 12.6 Coordinator rulings, round 2 (Dec 15)

- **2DKR = 9.6 mm²** (sized from V1 parts in the floorplan). The V1 "~4 mm²" was a placeholder. Use 9.6 mm² in V2.
- **Thread Director and IPU 8.2 move to 06E in V2** (Francis approved). Both leave the 14A-E tile list in V2. They stay on V1 pages as written.
- **IPU era wording and nm labels**: waiting on the coordinator's ruling. Exact V1 quotes and options are in the coordinator message for this round.

### 12.7 Coordinator rulings, round 3 (Dec 15)

- **IPU era wording retired.** The IPU moves to 06E in V2, so the 14A-E line "Intel 14A-E (Lunar Lake / Meteor Lake era)" (`Intel/Eventide/Tile/IPU/index.html`) is retired. Record that real Meteor Lake and Lunar Lake IPUs sat on TSMC N6 and N3B-era SoC tiles, so V1's claim was a slip.
- **V1 pages are not edited now.** V2 uses 9.6 mm² for 2DKR. V1 pages get updated when the V2 pages are written.
- **nm label added.** 14A-E = "1.4nm-class", matching Intel's real 14A naming, alongside 0.4 nm (04A) and 0.6 nm (06E).
- **Thread Director node = 06E in V2** (Francis approved). This supersedes both V1 statements (the Eventide card's "14A-E (scheduler logic)" and the ThreadDirector page's silence on the scheduler node).

## 13. Coordinator rulings, round 4 (Dec 15)

Status of the open inputs and proposals, as ruled.

**Open inputs**
1. **18A logic density vs 22 nm = 12x.** Kept as a labelled assumption. Intel publishes no MTr/mm² for 18A.
2. **Switching energy.** Kept at **0.22, provisional**. It implies E(18A) = 0.27 vs 22 nm, which is unpublished.
3. **Relaxed-rules haircut = 10%.** Accepted.
4. **14A-P.** Intel's sibling variant, named per Francis. **No public figures.** No specs are cited in V2 text.
5. **+5% performance over 14A.** Treated as ~+5% perf/W for the energy factor. Labelled as an assumption.
6. **Omni MIM on 14A-E.** Assumed offered on 14A-E. Labelled as an assumption, not confirmed.
7. **0.4 µm hybrid-bond pitch.** Kept as **NewGen canon**, a stretch target against Intel's published <5 µm.
8. **FOveros 2.0 stacking strength (04A strongest, 14A-E weaker).** **Confirmed by Francis** ("less strong"). It is no longer a design claim.

**Proposals**
- **Accepted:** G1 (analog host plus dense base die), G2 (Omni MIM for PHY/PLL decoupling), G3 (quiet rail via PowerDirect), G4 (wide-Vt high-Vt analog set), G5 (design-rule compatibility), S1 (SRAM 3.5–4.4x range), S2 (memory PHY with the DSP equaliser off-tile).
- **Rejected:** S4 (monolithic photonics on the 14A-E I/O die). Accepted in favour of the Lightmatter-style photonic chiplet on an optical interposer.

**Stacking roles (§10), as ruled**
- Role 1 (I/O/PHY base die under denser tiers): accepted.
- Role 2 (ZAM controller base): **not adopted as a separate base die.** The memory controller stays on 14A-E with its PHY, which is about **82% PHY** by area. The 06E thread is not adding a ZAM base die.
- Role 3 (logic-on-logic cap): stays open. Thermal is not modelled.

**Downstream**
- 06E sibling thread: no ZAM base die from 06E.
- All 14A-E area figures use the non-scaling rule for PHY (82%) and the logic factor for the remaining logic.

## 14. Credibility pack (round 5, Dec 15)

Scope: 14A-E stays Intel's real node. The aim is credibility, not new numbers. Every item is precedent-based or labelled.

### 14.1 V1 claims ledger

Format: V1 quote (file) | Intel public source | Gap.

1. "Intel 14A-E Extended Mature Node" / "Battle-proven 14A for cost-optimal, reliable ancillary tiles" (`Intel/Eventide/index.html`) | 14A: risk production 2027 (Tom's, Intel roadmap) | **Gap:** "battle-proven" cannot apply to a node not yet in risk production.
2. "Process generation 14A architecture, extended yield variant (14A-E)" (index) | 14A-E: +5% performance over 14A, 2027 (Kelleher, SPIE 2024, via Wccftech) | "yield variant" has no Intel source.
3. "RibbonFET generation 3rd-gen RibbonFET with Backside Power Delivery" (index) | 14A: "RibbonFET 2", four stacked nanosheets (Tom's); backside = PowerDirect | **Gap:** "3rd-gen" vs Intel's "RibbonFET 2".
4. "Extension differences: Wider design rules for higher yield; SRAMs optimized for density" (index) | none | **Gap:** no Intel statement on either.
5. "Cost role: Most cost-efficient node on package; reduces BOM on non-critical tiles" (index) | none | Gap: NewGen claim.
6. "Mature · High-yield baseline" (index badge) | none (a 14A defect-density headline, no figures) | Gap: no yield number.
7. "+62% Perf/mm² vs 14A, −48% Active power vs 14A" (index, 04A card, not 14A-E) | none | Gap: no source; not a 14A-E claim.
8. "Intel 04A · 0.4nm / Intel 06E · 0.6nm / Intel 14A-E" (index hero) | none for nm | Gap: 14A-E now "1.4nm-class" per ruling.
9. "MFX QuickSync Low-Power on 14A-E delivers up to 35% lower power consumption than Panther Lake's previous-gen QuickSync" (`Tile/MFX`) | Intel's "up to 35% lower power" is 14A vs 18A at iso-perf (Tom's) | **Gap:** the 35% is attributed to a different comparison. Risk of mis-attribution.
10. Chart "1.85W PTL QuickSync · 1.2W MFX QuickSync LP (Intel 14A-E) · 1.15W BionzXR" (`Tile/MFX`) | none | Gap: internal measurement, no method.
11. "18 mm² Base die · Intel 14A-E", "2.1B transistors" (`Tile/Klangkerne`) | none | Gap: no transistor count source.
12. "FOveros 2.0 hybrid bond at 0.4 µm pitch" / "ASSI 2.0 0.4 µm pitch" (`Tile/Klangkerne`) | Intel 18A-PT Foveros Direct: "less than 5 µm" (press) | **Gap:** about 12x finer than published. Canon, stretch target (ruling 7).
13. "memory controllers are not frequency-bound workloads" / "14A-E efficiency process node" (`Tile/ZAM`) | none | Gap: NewGen design rationale, labelled as such.
14. "14A-E process node for minimum leakage power and always-on viability" / "Intel 14A-E (enhanced for minimum leakage)" (`Tile/GNA`) | none | Gap: "enhanced" implies a variant Intel has not published.
15. "Intel 14A-E (Lunar Lake / Meteor Lake era)" (`Tile/IPU`) | Lunar Lake and Meteor Lake shipped on older nodes | **Factual error.** Retired (ruling 3, round 3).
16. "Process Node Intel 14A-E (scheduler logic)" (index) | none; ThreadDirector page puts P-cores on 04A | **Superseded:** Thread Director is 06E in V2.
17. "2DKR · Die area ~4 mm² (Intel 14A-E)" (`GPU/2DKanvas`, index) | none | **Superseded:** 9.6 mm² (ruling 2).
18. "<1W active · <0.1W idle · <0.3ms frame latency" (2DKanvas) | none | Gap: product claims, no method.
19. "Lightmatter photonic fabric · unified memory" (`Tile/KillerS1`) | Lightmatter is a NewGen member; Passage is chiplet-on-optical-interposer (SemiAnalysis title) | Gap: photonic fabric is a NewGen architecture, not an Intel 14A-E feature.
20. Killer S1 "Intel 14A-E Eventide APU package" (`Tile/KillerS1`) | none | Gap: NewGen package claim.
21. "+54% PPW over Intel 14A", "−61% Idle leakage vs 14A" (06E card, `index`, `CPU/LunarEclipse`) | Intel 14A: >15% perf/W over 18A (Kelleher) | **Gap:** no source for the 14A comparison; the 15% figure is 14A vs 18A.
22. "Darkmont on 06E delivers +22% IPC over ... Panther Lake's 14A node" (`CPU/Darkmont`) | Panther Lake is on Intel 18A (public) | **Factual error.** V2 says 18A (ruling 2, round 1).

### 14.2 Credibility list (precedent only, citable)

1. **PowerDirect backside power (14A).** Intel's second-generation backside power, delivering power to each transistor's source and drain (Tom's, 14A). Lineage: PowerVia on 18A, which cut worst-case dynamic droop about 10x against frontside delivery (Intel 18A brief).
2. **High-NA EUV on 14A.** Expected to be the first node to use High-NA EUV (Tom's, 14A). Only the first; 14A-E EUV is "TBD" (Wccftech roadmap table).
3. **RibbonFET 2.** Four stacked nanosheets fully surrounded by the gate, named "RibbonFET 2" for 14A (Tom's, 14A).
4. **14A Turbo Cells.** Intel's cell variant for maximum CPU and GPU frequency (Tom's headline). **Verify the article body before citing.**
5. **Omni MIM on 18A.** 397 fF/µm², announced (Intel 18A brief). Precedent for MIM density on the same lineage. 14A-E MIM is an assumption (ruling 6).
6. **18A-P design-rule compatibility.** "Fully design rule compatible with Intel 18A", so IP reuses without redesign (Intel VLSI 2026 newsroom). Precedent for the "reliable derivative" approach.
7. **18A-PT base die on Intel 3-T.** Foveros Direct hybrid bond, pitch "less than 5 µm" (press), about 9x die-to-die bandwidth density, Clearwater Forest first product (Intel 18A brief; Tom's). Precedent for a mature-node base die under denser tiers.
8. **Analog does not scale.** "Area does not scale for analog blocks in the same way as digital"; a 100 Ω poly resistor is the same size at 28 nm as at 180 nm; an LC inductor does not shrink (Siemens EDA, SemiEngineering). Precedent for keeping PHY on a non-leading node.
9. **14A performance.** "Over 15% performance per watt advantage over the 18A node" (Kelleher, SPIE 2024, via Wccftech). 14A-E: about +5% performance over 14A (same source).
10. **18A vs Intel 3.** 1.3x chip density; 38% lower power at iso-performance; 18% perf/W at the same power (Intel 18A brief). The Intel track record for the lineage.
11. **18A-P status.** Risk production, June 2026, 9% performance at iso-power or 18% lower power at iso-performance (Intel VLSI 2026 newsroom, Tom's). Shows the derivative cadence.

### 14.3 Open questions for Francis (coordinator to take to him)

1. **"Battle-proven 14A"**. 14A is not yet in risk production (2027). Options: A) keep V1 wording "Battle-proven 14A"; B) "Proven 18A-line process; 14A in risk production 2027"; C) "Mature, cost-optimal node" with no Intel claim. **Pick: B.** It is the accurate version and keeps the cost-optimal framing.
2. **"Up to 35% lower power" on MFX**. Intel's 35% is 14A vs 18A. Options: A) keep as a NewGen MFX target, labelled; B) replace with Intel's 14A-vs-18A figure and reword; C) drop it. **Pick: A**, labelled as a NewGen target with the method (1.2 W vs 1.85 W).
3. **"3rd-gen RibbonFET"**. Options: A) keep the V1 wording; B) use Intel's "RibbonFET 2"; C) "RibbonFET 2 (3rd-gen NewGen naming)". **Pick: B.**
4. **14A-E +5% performance**. Options: A) show it as Intel's "+5% performance over 14A"; B) show it as NewGen's +5% perf/W assumption; C) omit. **Pick: A**, with our perf/W use labelled separately.

### 14.4 Coordinator rulings on section 14 (Dec 15)

- **(a) "Battle-proven 14A" kept.** The product is set after 14A reaches volume production (risk production 2027, then years of volume before Eventide ships). V1 wording is canon wherever a route backs it. The route here is the timeline, so the wording stands.
- **(b) RibbonFET naming.** Fix "3rd-gen" to Intel's "RibbonFET 2" for 14A.
- **(c) MFX "up to 35%".** Kept as a NewGen figure. Wording must not read as Intel's 14A-vs-18A number. Use "NewGen MFX target" with the method (1.2 W vs 1.85 W on the chart).
- **(d) +5% over 14A.** Shown as Intel's figure ("+5% performance over 14A, Intel, SPIE 2024"). NewGen's perf/W use of the same number stays a separate labelled assumption.

## 15. V1 re-read, surrounding pages (round 6, Dec 15)

Standing rule (Francis): read the V1 page and the surrounding V1 pages before more research. V1 content outranks outside research.

**Done in this pass (targeted text read, not a full page read):** `Intel/Eventide/Tile/ZAM/index.html` and `Intel/Eventide/Tile/Klangkerne/index.html`, node-relevant paragraphs and stat cells.

**New V1 claims found (add to the §14.1 ledger):**

1. ZAM: "CONTROLLER SILICON · INTEL 14A-E PROCESS" and "14A-E efficiency process node". Rationale: "memory controllers are not frequency-bound workloads. 14A-E offers lower leakage current and lower power per transistor." Source: none. Gap: NewGen rationale.
2. ZAM: "Higher-SKU Eventide processors — Core Ultra 500 and Xeon 500 — add a third controller" (DDR6, lower power than full DDR6). Source: none. Gap: internal product claim.
3. ZAM: "Power vs GDDR7 −75%" and "Raw latency vs GDDR7 +~40%". Source: none. Gap: internal comparison, no method.
4. Klangkerne: "FOveros 2.0 at 0.4 µm pitch makes the two dies, for scheduling purposes, one." Source: Intel 18A-PT Foveros Direct "less than 5 µm" (press). Gap: same as ledger row 12, plus a scheduling claim with no source.
5. Klangkerne: "The hybrid-bond handoff ... is 0.02 ms." Source: none. Gap: internal figure.
6. Klangkerne power domains: "Peak combined power 412 mW", "Raw-mode power 31 mW", "Idle 1.8 mW", "210 mW peak" (AcoustX block), "48 biquad resonators · 0.9 mW". Source: none. Gap: internal measurements, no method.

### 15.1 Full read, all surrounding pages (after the coordinator's "no skimming" instruction)

Read end to end: `Intel/Eventide/index.html` (hub, including the 14A-E tile cards, Thread Director, AFFINITY, SKU library, footer), `Tile/MFX`, `Tile/GNA`, `Tile/IO`, `Tile/IPU`, `Tile/Display`, `Tile/PSM`, `Tile/KillerS1`, `GPU/2DKanvas`, `CPU/Darkmont`, `CPU/LunarEclipse`, `assets/tile-sizes.js`. The ZAM and Klangkerne read above stands.

**Framing the V2 page has to quote:**

- Every ancillary tile card ends "Process Intel 14A-E". The hub Thread Director card says "Intel 14A-E (scheduler logic)", superseded by the 06E ruling.
- Hub Klangkerne: "The first fully vertically integrated audio stack on a consumer APU."
- Hub PSM: "isolating the security domain entirely from compute paths". The PSM card also says "Microsoft Pluton 2.1 ... FIPS 140-3 Level 2".
- Hub PSM calls the Eventide Guardian Protocol (EGP) "an in-house alternative to Microsoft Pluton", and also says "Pluton 2.1 is also included for Windows ecosystem compatibility". V1 has both. V2 has to pick one story.
- Hub ZAM: "compute logic with DRAM stacks on the FOveros 2.0 base tile"; ZAM card: "CONTROLLER SILICON · INTEL 14A-E PROCESS". The 14A-E tile is a controller, which matches the §13 ruling (no 06E base die).
- Hub Killer S1: "Up to 2× chips", "eight simultaneous frequency bands", "<30ms gaming latency".

**New V1 conflicts and gaps (add to the §14.1 ledger; none changes the node rule):**

1. **ZAM capacity.** Hub ZAM card: "Up to 1 TB ZAM", and "Max Unified Memory: Up to 2 TB (ZAM + DDR6)". `tile-sizes.js` (ZAM_MODULE_NM comment) says the X9-599HKX "full 2 TB config (8× 256 GB modules)" sets the ZAM box, so ZAM alone would be 2 TB. The floorplan memory uses 8×128 GB = 1 TB. Gap: V2 has to pick one number.
2. **GNA generation.** GNA card says "GNA 3.5" and also "Arrow Lake (GNA 3.5)" in the timeline; the hub GNA card says "GNA 5.0". Gap: internal, no source.
3. **Pluton vs EGP** (see framing above). Gap: credibility.
4. **Display arithmetic.** Display card: "16384 × 9600 × 1200 Hz × 96 bits/pixel = ~4.7 Terabits per second". That product is about 18.1 Tbps. "PCIe 6.0 ×16×3 theoretical peak" is shown as "~786 Gbps", "768 Gbps raw" and "~256 GB/s per ×16 lane". PCIe 6.0 ×16 is about 128 GB/s per direction, so the 256 GB/s figure is 2× too high. Gap: fix before V2 reuses these numbers.
5. **I/O arithmetic.** I/O card: TB6 "160 Gbps symmetric / 240 Gbps Boost". Display card: "16K@60Hz or 12K@120Hz over a single cable". Uncompressed 16K60 at 96 bit/pixel is about 0.9 Tbps, which does not fit 240 Gbps without a compression claim that the I/O card does not make. Gap: flag.
6. **Naming.** I/O card: "NVMe 3.0" and "USB4 Gen 5 (80 Gbps)". I could not match "NVMe 3.0" or "USB4 Gen 5" to a published spec name; "USB4 v2" is the 80 Gbps standard. Low severity.
7. **Tile-size rendering (`tile-sizes.js`).** The Klangkerne box is 5.2 × 4.2 mm (21.8 mm²) before density. `applyDensity` multiplies each edge by 1.4, so the rendered box is about 7.3 × 5.9 mm (about 42.8 mm²), against the stated 18 mm² base die. The same linear scaling applies to every 14A-E tile: area goes up 1.96× (14A-E) and 1.32× (06E), not the 1.4× and 1.15× that NODE_DENSITY states. Gap: rendering bug. Do not take areas from these boxes; use the floorplan areas and §11 and §14.
8. **Battery and adapter envelopes.** AFFINITY: "On Battery 0.5W – 45W envelope", "On Adapter 15W – 175W envelope", "Docked up to 2,000W envelope". The floorplan's undocked laptop number is 176 W, one watt over V1's adapter ceiling. Gap: align in V2.
9. **Node-count wording.** Hub hero: "the first consumer chip to leverage three distinct in-house Intel process nodes", and the headline "Four process nodes. One package." Same page, two counts. Gap: wording.
10. **Unified-memory bandwidth.** Hub: "5–6 TB/s effective" and a "6 TB/s" stat. ZAM card: "2–3 TB/s per controller", which gives 4–6 TB/s for two controllers. Minor.
11. **Kache Kore role.** Hub ZAM card: the 4 GB Kache Kore "acting as L4 cache to mask ZAM latency". Kache is 04A in §11, so a V2 ZAM page should not assign it to 14A-E.

**Confirmed, not a conflict:** the `tile-sizes.js` comment says 14A's headline advantage over 18A is power delivery, not raw density, and calls 14A-E "the least dense" of the three nodes. That matches §4 and §11 of this doc, and the coordinator has already ruled it is not a conflict.

**Next:** fold these into the §14.1 ledger in a later V2 pass (no V1 page edits). The coordinator has already OK'd this PR's merge.

## 16. Page fix list (from the full V1 read, Dec 15; coordinator rulings applied)

Rulings: ZAM is 2 TB in V2 (8 × 256 GB, Francis). The page-facing roster is `tech-roster.md` in this folder.

1. **ZAM capacity.** Change "Up to 1 TB ZAM" (hub ZAM card) to 2 TB (8 × 256 GB). Keep "Max Unified Memory" consistent with it.
2. **Display bit rate.** Ruling: 18.1 Tbps (16384 × 9600 × 1200 Hz × 96 bit), replacing "~4.7 Terabits per second".
3. **PCIe 6.0 ×16 figures.** Ruling: PCIe 6.0 ×16 = 128 GB/s per direction. Restate "~786 Gbps" and "768 Gbps raw" to the same base (64 GT/s × 16 lanes ≈ 1,024 Gbps raw). "×16×3" still needs a meaning before publishing.
4. **16K60 over TB6.** Ruling: DSC at about 4:1 carries uncompressed 16K60 (about 905 Gbps) at about 226 Gbps, under TB6's 240 Gbps boost. State the DSC step on the page.
5. **Density factor.** Ruling: fix per-area versus per-edge in the V2 build, not in V1. The floorplan carries it.
6. **Pluton vs EGP.** Ruling (restored): EGP and Pluton 2.1 both stay, as V1 has them. The earlier "EGP only" ruling is withdrawn.
7. **GNA generation.** Ruling: GNA 5.0 for the current tile. The timeline entry "Arrow Lake (GNA 3.5)" stays as history.
8. **Interface names.** "NVMe 3.0" and "USB4 Gen 5" are not published spec names; "USB4 v2" is the 80 Gbps standard.
9. **Node count.** Hub hero says "three distinct in-house Intel process nodes"; headline says "Four process nodes". Pick one.
10. **Unified-memory bandwidth.** Hub says 5–6 TB/s and a 6 TB/s stat; ZAM card says 2–3 TB/s per controller. Align the stat to the card.
11. **Kache Kore role.** The ZAM card calls Kache Kore an L4 for ZAM. Kache is on 04A, so keep it off the 14A-E page.

## 17. Decisions log (who decided, when)

Decided. Francis approved everything in 14A-E on Dec 16, 02:31 PH, relayed through the coordinator, except the 2DKR area (open, see the last row).

| Date (2026, PH) | Decision | Decided by |
|---|---|---|
| Dec 15 | 14A-E is Intel's real 14A-E and 14A-P. Cheap and reliable. Used only for tiles that do not scale with size and are not important. | Francis, via coordinator |
| Dec 15 | Foveros 2.0 stacking on 14A-E is less strong than on 04A. Anything can stack through Foveros 2.0. | Francis, via coordinator |
| Dec 15 | Thread Director and IPU 8.2 move to 06E. | Francis, on a card |
| Dec 15 17:54 | The page plan was out of scope. Removed from v2-docs. Node docs keep decisions, roster, sources and assets only. | Francis, via coordinator |
| Dec 16 02:31 | Battle-proven 14A wording kept; "3rd-gen RibbonFET" replaced by "RibbonFET 2". | Francis |
| Dec 16 02:31 | Logic re-anchored to 14.0× (1.3 × 12 × 0.90). SRAM 4.4× kept. Energy 0.22 provisional. | Francis |
| Dec 16 02:31 | ZAM controller stays on 14A-E (about 82% PHY). No 06E base die. | Francis |
| Dec 16 02:31 | High-NA EUV. 14A-P is one line, no figures. | Francis |
| Dec 16 02:31 | MFX 35% kept as a NewGen figure, worded so it does not read as Intel's. +5% (14A-E over 14A) shown as Intel's figure. | Francis |
| Dec 16 02:31 | ZAM 2 TB (8 × 256 GB). Display 18.1 Tbps. PCIe 6.0 ×16 = 128 GB/s per direction. TB6 16K60 via DSC about 4:1. GNA 5.0 for the current tile. Pluton 2.1 and EGP both kept, as V1 has them. | Francis |
| Dec 16 02:31 | Yield and BOM figures (derived: defect density × area, D0 0.09 per cm²; tile yield above 98% under about 20 mm²; 14A-E under 9% of package silicon). | Francis |
| Dec 16 02:31 | ZAM vs GDDR7 method (DRAM-only about −73% at 1.2 vs 4.5 pJ/bit; about −60% with controller; about 10.4 Gbps per wire). | Francis |
| Dec 16 02:31 | Certification claims kept with design figures and no certificate numbers. | Francis |
| Dec 16 | Killer S1 transmit path: Doherty + DPD power amplifier, and an array-gain uplink power mode (about 0.55 W at 5 Gbps upload, overnight simulation, estimates). | Francis, on a card |
| Dec 16 | 14A-E LOCKED. Any change now needs Francis's explicit go-ahead. | Francis, on a card (via coordinator) |
| Dec 16 02:31 | Floorplan corrections F1–F5 (IPU and Thread Director to 06E, logic factor, ZAM 2 TB, PSM). | Francis |

Dec 18 (coordinator, after the V1 audit): yields revert to V1's ">98%" tile yield rate. The derived yield figures above and in earlier sections no longer apply where they differ from it.

### 17.1 Open (not decided)

- 2DKR area: 9.6 mm² on 14A-E is pending the floorplan scaling check. V1's ~4 mm² stays as the record until then. Decided by: open, not yet confirmed.

## 18. Sources and assets (kept)

- Roster with details: `tech-roster.md` (this folder), 11 entries, product voice, one "Based on" line each.
- Sources cited in §Sources above and the precedent table in §2.
- V1 framing quotes: §12. V1 claims ledger: §14.1. V1 re-read and conflicts: §15.1. Fix list: §16.
- Floorplan references: `docs/v2/intel/eventide/packaging/floorplan-x9/` (B6c locked layout, `out/tile-node-table.md`).

## 19. Resume round (Dec 16): answers and corrections

Bearings checked against this README (§1–18), `tech-roster.md`, the V1 14A-E pages (§15.1), and `docs/v2/intel/eventide/FRANCIS-DECISIONS.md`.

**Decided (coordinator, Dec 16):**

1. **2028 standards baseline (S1–S6) decided.** Francis picked "2028 standards + 6G-ready" on a decision card. Recorded in `tech-roster.md`.
2. **Third memory controller.** X9 is 2 TB ZAM plus up to 2 TB on the external controller, 4 TB total. Spec sheets state only the maximum supported. The laptop maker picks the module type (LPDDR, CAMM, SODIMM and others).
3. **Wi-Fi 8 on the Killer S1 tile.** Yes.
4. **Tile sizes.** Fix the density model first, then resize the tiles to match (coordinator's call).
5. **"6G-ready".** Product voice only: "6G-ready RF front end". No 6G spec claim.

**Approval date (one entry):** the Francis go-signal in `FRANCIS-DECISIONS.md` is dated 2026-12-15 18:31 UTC. That is the same approval as the Dec 16 02:31 PH entries in §17. There is no conflict.

**Corrections on this pass:**

- The Wi-Fi 8 certification date was mid-2027 in an earlier draft. Wi-Fi NOW reports Wi-Fi Alliance certification at CES 2028 (January 2028), and Qualcomm gives final IEEE approval as May 2028. The roster now uses January 2028 for certification.
- The RTL8127 price was not verified. Guru3D gives no price; ServeTheHome gives "$35-45 each" for PCIe cards and notes "$10ish" as a commonly quoted figure. The roster no longer cites a price.
- The "tipping point" quote for 10GbE was not found on ServeTheHome, so it is not used.

**Still open:** the 2DKR area (§17.1).

**Process note:** PR 252 was merged on the first pass before these edits were applied, because a failed checkout did not stop the merge step. This follow-up PR carries the corrections.

## 20. Sweep notes, Dec 16 (internal; no product-voice change)

Post-lock documentation change. Francis approved these doc fixes on Dec 16 ("sure."), relayed by the coordinator. No spec values changed.

Tags for internal docs, per coordinator ruling:

1. **Energy factor 0.22 and logic factor 14.0×** are NewGen extrapolations from 18A. Intel's own 14A anchors sit beside them: +15–20% perf/W, 1.3× density, 25–35% lower power vs 18A (Direct Connect 2025).
2. **GDDR7 4.5 pJ/bit** (ZAM comparison, −73% / −60%) is a NewGen assumption. Source it from a vendor or paper before any copy uses it; until then it is tagged as an assumption.
3. **D0 = 0.09 /cm²** (yield figures) is a NewGen assumption, tagged.
4. **16K60 over TB6:** DSC at its standard 3:1 (10 bits per pixel) gives about 80 Gbps. Uncompressed 16K60 at 30 bits per pixel is about 239 Gbps (15360 × 8640 × 60 × 30). At 12 bits per pixel it is about 96 Gbps. All under TB6's 240 Gbps. Use 3:1 in the math. The earlier 4:1 figure was not needed.
5. **PDK dates:** use Intel's own: PDK 0.9 out (Nov 2026), PDK 1.0 Q1 2027. A Tom's headline's "October PDK" is not used.
6. **Wi-Fi 8 certification:** January 2028 (CES), per Wi-Fi NOW.
