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
| 18 | "Where AMD's x3D tops out at 192 MB" **and** "64 MB or 96 MB stacked SRAM" (same page) | Internal mismatch. V1 gives both | AMD V-Cache 96 MB (product) | Fix to one value | Fix |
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
