# 04A round 2: V1 claims ledger, surpass list, open questions (Dec 15 2026)

Francis's ask: "hammer down the nodes on impossibility. Answer the science behind V1, or surpass it. Add technology and credibility." Every claim below is tagged **G** (grounded: a paper, roadmap or product exists) or **S** (speculative). "Gap" says what still must come true. Numbers from earlier rounds are in README.md, STACKING.md and RULINGS-AND-SPREADER.md.

Precedents checked this round: imec / Soitec sequential low-temperature top device (top device below 525 °C, Ion 220 µA/µm at VDD 1 V, Ioff 1 pA/µm, SS 72 mV/dec, 10-year NBTI/PBTI at 125 °C); imec Ru M0 at 16 nm pitch (656 Ω/µm, 40% of structures met target); Intel High-NA EUV (EXE:5200B installed for 14A, Dec 2025); CEA-Leti nMOS at 500 °C maximum temperature.

## 1. V1 claims ledger

| # | V1 words (verbatim, page) | Mechanism that makes it true | Precedent | Gap | Tag |
|---|---|---|---|---|---|
| 1 | "0.4nm-class GAA" (Eventide index, Solar Eclipse) | Name only. Nothing in the device sets a 0.4 nm scale. | 18A is 1.8 nm class; imec A3 is 0.3 nm class, 2038 | Node beyond every published roadmap | S |
| 2 | "Half-Nanometer Performance Node" | Marketing era name | None | Naming, not physics | — |
| 3 | "The most advanced transistor node Intel has ever mass-produced" | Superlative. Requires 04A to ship first. | 18A in production (Panther Lake) | 04A is not on any public ship date. 14A risk production is 2027 | S |
| 4 | "Gate-All-Around nanosheet, 4-stack" | Four stacked sheets per device raise drive current per footprint | 18A RibbonFET (GAA), Samsung GAA | Current per footprint at 4 sheets is unpublished | G |
| 5 | "GaNSi gate material" | Not a gate stack. Gate stacks are high-k and metal (README §1). Route: GaN thermal layer integrated with the gate stack and backside. | GaN-on-diamond | Needs the composite built | S |
| 6 | "Thermal conductivity 3× Si" | Composite effective value, 450 W/m·K. Needs diamond fraction 0.16–0.35 at k_d 1,000–2,000 | GaN-on-diamond bonding | Bond route (RULINGS §7) | G (route) |
| 7 | "near-zero tunnelling at sub-0.5nm" | Direct tunnelling through the gate dielectric is suppressed by a thick enough high-k. "Sub-0.5 nm gate length" has no defined physical meaning; channel lengths are ~10 nm and up. | High-k gate stacks in production | Rewrite: say "tunnelling through the gate dielectric" | G (fix the wording) |
| 8 | "Ruthenium local interconnect, MoSi² contact" | Ru has short electron mean free path, so thin Ru lines resist less than Cu at the same width. MoSi2 contact: no source found | imec Ru M0, 16 nm pitch, 656 Ω/µm | 40% of structures met target; MoSi2 contact unsourced | G (Ru) / S (MoSi2) |
| 9 | "PowerVia 2.0 backside PDN + Hybrid Bonding" | Power on the back frees front routing | Intel PowerVia in 18A; TSMC A16 Super Power Rail 2026 | "2.0" is NewGen's name | G |
| 10 | "ASSI 2.0 — 0.4µm pitch hybrid bond" | Connections scale as 1/pitch² | 200 nm wafer-to-wafer (imec/EVG, research); 1 µm die-to-wafer (CEA-Leti); SoIC 6 µm | Stretch target for same-size dies | S |
| 11 | "0.35V min operating; sub-threshold Vt control ±2mV" | Energy ∝ C·V²: 0.35 V vs 0.65 V is 0.29×. Vmin is set by SRAM | NTV research; SRAM assist in production | SRAM Vmin ≤ 0.35 V; ±2 mV Vt control is tighter than published GAA variation (not verified) | S |
| 12 | "peak 850 W/m·K" (GaNSi spreading) | Effective composite value, needs diamond 1,500–2,000 with the bond | GaN-on-diamond | Thermal boundary resistance at the bond (the risk) | S |
| 13 | "+62% perf/mm² vs 14A" (XCD-LED); "−35% power/transistor vs Intel 04A" (Druid) | Relative to a named node | 18A vs Intel 3: +25% perf (iso-V), −36% power (iso-f), 0.72× area | No published 04A baseline | S |
| 14 | "9× Core Density per UHP Area" (Venusmont) | 4-wide decode is ~½ the area of 8-wide; nine SPE fit one UHP footprint | Skymont-class cores | Cluster area claim needs a layout | S |
| 15 | "The fastest-clocking x86 core Intel has ever committed to silicon" | Turbo 6.0 GHz (V1). **Conflict:** Intel's Core i9-14900KS advertises 6.2 GHz max turbo (to verify) | Raptor Lake / 14900KS | Claim fails against 6.2 GHz unless "committed" is defined | Fix |
| 16 | "sustaining effective 10 GHz workloads" (Mustang V8 offset firing) | Interleaved firing averages the rate. A rate of 10 GHz is an average, not a clock | Interleaved multi-core scheduling | Reword as effective throughput | S |
| 17 | "4GB bLLC … ~8 ns" (Kache) | SRAM bank + wire delay across a 414 mm² die (est.) | AMD V-Cache latency class | Measured latency not published | S |
| 18 | "Where AMD's x3D tops out at 192 MB" **and** "64 MB or 96 MB stacked SRAM" (same page) | Internal mismatch. Coordinator reference: Ryzen 9 9950X3D = 128 MB total L3 (96 MB V-Cache CCD + 32 MB on the other CCD); 7800X3D / 9800X3D = 96 MB. 192 and 64 removed | AMD Ryzen 9 9950X3D / 7800X3D (96 MB stacked) | Page must state 128 MB total (9950X3D) or 96 MB stacked, never 192 or 64 | Fixed to 128 MB total reference |
| 19 | "roughly 70% lower latency than DDR6 DRAM" (bLLC) | Shorter wire path to on-package SRAM | Not sourced | Needs a number | S |
| 20 | "Four process nodes" vs "three distinct in-house" | Ruled: 3 silicon + 1 packaging | — | None | Resolved |

## 2. Surpass list (what would take 04A past V1)

Each: precedent, numbers it buys, tag. "buys" is the effect on the X9 model.

1. **Monolithic 2-tier logic (sequential low-temperature top tier).** Precedent: imec/Soitec top device below 525 °C, Ion 220 µA/µm, SS 72 mV/dec, 10-yr NBTI/PBTI at 125 °C. Buys: up to 2× devices per footprint, the base of the 85× logic route. **G** (device) / **S** (04A integration).
2. **CFET (stacked n and p in one device).** Precedent: imec roadmap, CFET ~A7 (2033), cell area 1.89× N2 at A7 per imec CPP and height. Buys: the 85× logic path past A3. **G** (roadmap) / **S** (04A).
3. **Backside power and backside signal.** Precedent: Intel PowerVia (18A), TSMC A16 Super Power Rail (2026). Backside signal is research. Buys: 18A high-performance cell height 240 → 180 CH (−25%). **G** for power, **S** for signal.
4. **Ru local interconnect at M0.** Precedent: imec Ru lines, 16 nm pitch, 656 Ω/µm. Buys: lower M0 RC for the 2-tier cells. **G** (demo) / **S** (volume).
5. **High-NA EUV for 14A and 04A.** Precedent: EXE:5200B installed for 14A (Dec 2025). Buys: single-exposure patterning at tight pitch, the basis for the 2-tier cells. **G**.
6. **Hyper-NA EUV (next scanner generation).** No product. Buys: tighter pitch for the 2040s node. **S**.
7. **2D channels on the 06E LP island first.** Precedent: complementary MoS2/WSe2 at 50 nm CPP, on/off > 1e5, 94% yield (imec/ASML/TSMC, 2026). Buys: lower leakage on the LP island. Integration gaps: transfer, contacts, doping. **S**; IRDS 2034, imec 2041.
8. **Bonded diamond spreader.** Precedent: GaN-on-diamond bonding. Buys: 3× Si (450) at diamond fraction 0.16–0.35. **G** (3× Si route) / **S** (850, boundary resistance).
9. **Stacked SRAM on a 06E base.** Precedent: AMD 3D V-Cache, TSMC SoIC, Foveros Direct. Buys: 04A stops carrying the SRAM (8 to 12× over N2 at 04A is avoided). Ruled: 06E base. **G**.
10. **Gain-cell eDRAM for the 4 GB Kache tier.** Precedent: Intel Crystal Well (128 MB eDRAM L4 on 22 nm, 2013, from memory, to verify); IBM POWER eDRAM in production. Buys: gain-cell is about 2–3× denser per bit than 6T SRAM (est., to verify at 04A), so 4 GB fits a smaller stacked tier. **G** (precedent) / **S** (04A density).
11. **Near-threshold logic and SRAM assist at 0.35 V.** Precedent: NTV research; SRAM redundancy and assist in production. Buys: energy/op ∝ V², 0.29× from 0.65 V to 0.35 V. **G** (research) / **S** (04A Vmin).
12. **Wafer-to-wafer hybrid bond at 0.4 µm for same-size dies.** Precedent: imec/EVG 200 nm W2W (research). Buys: connection density scales as 1/pitch², so 0.4 µm gives (1/0.4²) ÷ (1/1²) ≈ 6.25× the connections of 1 µm. **S**.
13. **Microfluidic cooling inside logic tiers.** Precedent: in-chip microfluidics shown in logic dies (Microsoft 2025, cited in V1-era notes). Buys: removes the stacked-tier heat cap (STACKING §3, R5). **S**.

## 3. Open questions for Francis (coordinator brings them over)

Q1. The V1 line "fastest-clocking x86 core Intel has ever committed to silicon" conflicts with 6.2 GHz (to verify).
- A. Soften to "the fastest-clocking Eventide core" (pick). Keeps the claim true for this chip.
- B. Keep it, and define "committed" as shipped in a consumer chip.
- C. Drop the line.

Q2. "GaNSi" name.
- A. Keep the name and define it as the composite (pick). Matches V1 and the route in §1 row 5.
- B. Rename to a new word, for example "GaN-D", to avoid the gate-material confusion.
- C. Keep "GaNSi" only as a V1 word and label it in V2 as the composite's marketing name.

Q3. Kache's stacked tier: SRAM or gain-cell eDRAM.
- A. SRAM as the grounded fallback, eDRAM as the surpass bet (pick). Two tracks, one decision later.
- B. SRAM only: simpler, but 04A keeps a larger tier.
- C. eDRAM only: smallest tier, but no precedent at 4 GB on 04A.

Q4. Monolithic tier count for 04A logic.
- A. 2 tiers (pick). The baseline already in the model, and the 525 °C top-tier precedent supports it.
- B. 3 tiers: more density, but the thermal cap and upper-tier yield stop it.
- C. 1 tier: no monolithic risk, but the 85× route fails.

Q5. Bond pitch in V2 copy.
- A. 0.4 µm as a labelled stretch target, with the 1 µm grounded value shown beside it (pick).
- B. 1 µm as the headline, 0.4 µm as the moonshot.
- C. Drop 0.4 µm.

Q6. "10 GHz effective" (Mustang V8).
- A. Reword as effective throughput (pick). It is an average, not a clock.
- B. Keep, with a note that it is a burst average.
- C. Drop the line.

## 4. Fixes needed in V1 (for the coordinator, not edited)
- Row 18: "192 MB" vs "96 MB" for AMD on the same page.
- Row 15: check the 6.2 GHz 14900KS figure before the page leads with "fastest".
- Row 7: "sub-0.5nm gate length" has no physical meaning; say "gate dielectric tunnelling".

## 5. Limits of this round
- Numbers marked "to verify" were not checked against a primary source in this round.
- eDRAM density (2–3×) and the 6.2 GHz figure are estimates or memory-based, and need checking before the page uses them.

## 6. 14A-E parity map: every 14A-E technology on 04A (Francis's rule, Dec 15)

Rule: 04A is a generational upgrade over 14A-E. Each 14A-E technology appears on 04A at parity, or as its next generation. The 14A-E list is section 14.2 of `docs/v2/intel/nodes/14A-E/README.md` on v2-docs. Names are the 14A-E names. Tags: **G** = precedent exists; **S** = speculative.

| # | 14A-E technology (14.2) | 04A successor | Precedent | What it buys on 04A | Tag |
|---|---|---|---|---|---|
| 1 | PowerDirect backside power (source and drain) | **PowerDirect 2**: backside power to source and drain, plus backside signal routing | PowerVia on 18A (worst-case droop ~10× lower vs frontside, Intel 18A brief); PowerDirect on 14A | Lower droop; front routing freed for signal | G (power) / S (backside signal) |
| 2 | High-NA EUV (first on 14A) | **Hyper-NA EUV** for the 04A pitch; High-NA multipatterning as the grounded fallback | EXE:5200B installed for 14A (Dec 2025) | Tighter M0 and 2-tier cell patterning | G (High-NA) / S (Hyper-NA) |
| 3 | RibbonFET 2 (four stacked nanosheets, fully gated) | **RibbonFET 3**: four nanosheets, plus a monolithic 2-tier (CFET) option | RibbonFET 2 on 14A; imec CFET roadmap (~A7, 2033) | 2 device tiers per footprint, the basis of the 85× logic route | G (RibbonFET 2) / S (RibbonFET 3 with CFET) |
| 4 | 14A Turbo Cells (max CPU and GPU frequency) | **Turbo Cells 2** on 04A cores, tied to V8 HyperBOOST and TBM 5.0 | 14A Turbo Cells (Intel headline; **verify the article body before citing**) | Higher peak frequency inside thermal budget | S (verify) |
| 5 | Omni MIM on 18A (397 fF/µm²) | **Omni MIM 2** on 04A, with a density target above 397 fF/µm² (no number set) | Omni MIM 18A (Intel 18A brief); 14A-E MIM is an assumption (coordinator ruling 6) | More decap per area for the stacked tiers | G (18A) / S (04A target) |
| 6 | 18A-P design-rule compatibility | **04A-P**: a derivative on the same rules, so IP reuses without redesign | 18A-P design-rule compatible with 18A (Intel VLSI 2026) | IP reuse across the 04A family | G (18A-P) / S (04A-P name) |
| 7 | 18A-PT base die on Intel 3-T (Foveros Direct, pitch "less than 5 µm", ~9× die-to-die density) | **06E / 14A-E base die** under 04A logic (already the round 8 SRAM base); 1 µm hybrid bond as the grounded step, 0.4 µm stretch | Foveros Direct (Clearwater Forest); base die on mature node | Mature-node base carries leakage-heavy SRAM | G (base die) / S (0.4 µm) |
| 8 | Analog does not scale with digital (poly resistor, LC inductor) | **Analog and PHY stay on 14A-E / 06E.** 04A carries digital only | Siemens EDA, SemiEngineering | Keeps 04A area for logic | G |
| 9 | 14A >15% perf/W over 18A (Kelleher, SPIE 2024) | **04A step over 14A**: V1's "+62% perf/mm² vs 14A" and "−48% active power vs 14A" (04A card, XCD-LED/index), restated as a labelled target | 14A vs 18A (15% perf/W) | Per-generation step | G (14A vs 18A) / S (04A vs 14A) |
| 10 | 18A vs Intel 3 track record (1.3× density, −38% power at iso-perf, 18% perf/W at iso-power) | **04A vs 14A track record**: a published-style table, labelled S until 14A numbers exist | Intel 18A brief | The lineage argument | G (track record) / S (04A step) |
| 11 | 18A-P status (risk production June 2026; 9% perf at iso-power, or 18% less power at iso-perf) | **04A-P cadence**: derivative risk production about 2 years after 04A | Intel VLSI 2026 newsroom | Shows the derivative rhythm | G (18A-P) / S (04A cadence) |
| 12 | 14A-E "extended mature" (+5% over 14A, SPIE 2024) | **04A-E**: the same extension on the 04A family, +5% over 04A (target) | Kelleher, SPIE 2024 (14A-E) | Yield variant for ancillary tiles | G (14A-E) / S (04A-E) |
| 13 | Foveros Direct hybrid bond "less than 5 µm" | **0.4 µm hybrid bond (04A)**, with 1 µm as the grounded step | Foveros Direct (press); imec/EVG 200 nm W2W (research) | 12× finer than Foveros Direct | G (Foveros) / S (0.4 µm) |

### What this changes in the surpass list
- Items 1, 3 and 7 in section 2 are now the named 04A successors: PowerDirect 2, RibbonFET 3 and the 06E base die.
- Items 5, 9, 10 and 11 need a labelled target, because the 04A numbers are not public. The page must say so.

### Open for the coordinator
- Rows 4 and 9 depend on sources not yet read in full (Turbo Cells article body; the 14A vs 18A figure).
- Row 5 (Omni MIM 2) needs an number set before the page quotes it.

## 7. Coordinator rulings on round 2 (Dec 15)
- **Q2 (GaNSi):** keep the name, defined as the composite (diamond spreader with GaN device layer).
- **Q4 (monolithic tiers):** 2 tiers, the 04A baseline.
- **Q5 (bond pitch):** keep 0.4 µm as the canon stretch target. The 1 µm grounded value is noted beside it in the docs only.
- **Q6 ("10 GHz effective"):** keep the words, and define them as effective throughput.
- **"sub-0.5nm gate length" (ledger row 7):** reword to "tunnelling through the gate dielectric".
- **AMD cache figure (ledger row 18):** the V1 page mixes two values. The real parts are the Ryzen 7 7800X3D with 96 MB L3, and the Ryzen 9 9950X3D with 128 MB total L3 (96 + 32). Check which product V1 means before the page quotes it. Until then, row 18 stays open.
- **Q1 (fastest-clocking) and Q3 (Kache eDRAM):** with the coordinator, to take to Francis. Not decided here.

## 8. Clock ruling (coordinator, Dec 15 13:20, Francis's choice)

- Solar Eclipse on 04A: **6.5 GHz max turbo**, labelled **S**. This keeps "fastest-clocking x86 core" true past the 6.2 GHz i9-14900KS figure (to verify).
- Route: backside power (less IR droop), 2-tier short wires, top-bin parts.
- Core spec lands in the per-core work. Add to the page-rewrite fixes.

## 9. Kache tier ruling (coordinator, Dec 15 13:29, Francis's choice) (Q3 closed)

- **Kache Kore tier technology:** SRAM + IGZO oxide gain-cell hybrid.
  - One SRAM hot tier.
  - Then IGZO 2T0C gain-cell tiers built in BEOL above it. Retention of seconds, so refresh is rare.
  - Hot lines promote into the SRAM tier.
- **Precedent:** imec IGZO 2T0C; Kioxia OCTRAM.
- **Target:** about 3–4× all-SRAM capacity. Labelled **S**.
- **Placement:** Kache stays central (B3), not under the GPUs.
- The earlier "gain-cell eDRAM 2–3×" estimate (section 2) and the SRAM fallback option (section 3, Q3) are superseded by this ruling.
