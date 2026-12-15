# 06E V2 page: content plan and gap list

Status: revision 2 (Dec 15 2026), with the coordinator's rulings applied. Part A is the page plan, section by section, in product voice. Part B is internal: the gap list, derived numbers, and the basis line for each number. Nothing in Part A goes on a page until the coordinator signs off.

Scope: 06E only. 04A, 14A-E and FOveros 2.0 have their own threads.

Sources read in depth: V1 Eventide index (06E process section), Lunar Eclipse CPU page, Darkmont LP-E page, Druid page (06E process block), LPNPU, BionzXR, MFX and Thread Director pages. Also TECH-STACK.md, INVERSA.md and ROUND2.md.

Rulings applied (coordinator, Dec 15 17:33):
1. Panther Lake baseline is 18A. V1's "14A" mention for Panther Lake is wrong and is fixed here.
2. Backside power is named PowerDirect, with one lineage line back to PowerVia.
3. FinFlex is dropped (it is TSMC's name). 06E uses its own family name: Stillwater (proposed, see B3).
4. Standby is quoted at 0.30 V and 25 °C, plus an 85 °C figure.
5. Full certification set: JEDEC JESD47, AEC-Q100, ENERGY STAR and EPEAT platform, and Intel Evo. Design figures for each (A12).
6. Rows added for 2DKR and BionzXR (A8).
7. Clock share is 25 to 35%.

---

## Part A. Page plan

### A1. Hero: the node
- **Headline:** "The world's first node built from the ground up for efficiency." Fine print, scoped to leading-edge nodes.
- **Subhead:** Efficiency and IPC first, not clock speed or density. 06E is a sibling to 04A, not a derivative of it.
- **Stats strip (four):** +54% performance per watt vs Intel 14A (node level). −61% idle leakage vs 14A. +22% IPC at equal voltage and frequency. Under 1 ns power-gate transitions.
- **Name line:** "Intel 06E", marketing name "0.6 nm-class". The page never presents 0.6 nm as a length.
- **Tiles on 06E:** Low Power Island (Lunar Eclipse and Darkmont), Xe4E, LPNPU, QuickSync BionzXR, the SRAM base die.

### A2. Act 1: The efficiency premise
- **Claim:** Most of what a user does is light work. 06E is built for that work, and the performance curve shows it.
- **Specs:** the performance-versus-power curve (Lunar Eclipse against Darkmont). This is the page's energy figure: it is published as a curve, not a single point.
- **Lineage:** Intel Lunar Lake's efficiency ethos, Panther Lake's E-core (Darkmont, on 18A), and the 22FFL low-power family as the precedent for low-leakage libraries.
- **Named technologies:** Multi-Vt set, Ultra-low-leakage family, Efficiency cells.

### A3. Act 2: The transistor
- **Claim:** A transistor that holds leakage low at standby and switches steeply at low voltage.
- **Specs:**
  - Standby Ioff, ultra-low-leakage family: ≤1 pA/µm at 0.30 V and 25 °C. ≤60 pA/µm at 85 °C.
  - Inversa switches to full swing at 0.3 to 0.4 V.
  - RibbonFET 2: four stacked nanosheets, fully surrounded by the gate.
- **Named technologies:** Inversa (ferroelectric HfZrO gate stack), RibbonFET 2, Multi-Vt set, Ultra-low-leakage family.
- **Lineage:** RibbonFET (Intel 14A). FD-SOI body bias (22FDX) for the body-bias ideas in Act 4.

### A4. Act 3: Power delivery and idle
- **Claim:** Every always-on island has its own power network, gate and regulator. Idle costs almost nothing.
- **Specs:** power gate under 1 ns. Sub-µW idle per cluster (V1). Under 1 µW per always-on island (derived). Lunar Eclipse core idle under 0.2 W with the gate off (V1).
- **Named technologies:** PowerDirect, Power islands, Cluster power gating, On-die regulator per island, Omni MIM decoupling.
- **Lineage:** PowerDirect is the second generation of the backside power line that began with PowerVia. Omni MIM on 18A is the decoupling precedent.

### A5. Act 4: Body bias, voltage and clocks
- **Claim:** The core tunes its own threshold and clock energy, cluster by cluster, from idle to turbo.
- **Specs:**
  - Per-cluster DVFS (V1). Lunar Eclipse base 1.6 GHz, max turbo 5.0 GHz.
  - Resonant clock mesh: −30% clock network power at equal frequency (V1). On the Lunar Eclipse core, the estimate is 9 to 16% of core dynamic power (ROUND2 §10).
- **Named technologies:** Adaptive body bias (ABB), Self-referenced Vt ladder, 06E-DVFS, Resonant clock mesh, Adiabatic clock lane, Resonant reset tree.
- **Lineage:** FD-SOI body bias (22FDX).

### A6. Act 5: Memory that stays cold
- **Claim:** State survives sleep at zero standby power, and the register file costs little at low power.
- **Specs:**
  - Signature cell: 0.010 µm² per bit (derived, see B4).
  - Private L1 128 KB and L2 3 MB per core (V1).
  - Retention flip-flops: resume from retained state in under 10 µs (derived, see B4).
- **Named technologies:** Signature cell, Efficiency cells, Cold-state registers (register arrays), Retention flip-flops (sequential logic state), Pulse-latched cold registers, Ferro-gated read port, Charge-shared bit line, Private L1 and L2, Wide structures at low power.
- **Cross-reference:** the cold-state register and retention flip-flop rows point at each other (PR 206).

### A7. Act 6: The core that does more per clock
- **Claim:** The UHE core is first for every thread (Thread Director Class 0) and does more work per cycle than the node it replaces.
- **Specs:**
  - 6-wide decode (V1). Max turbo 5.0 GHz.
  - +22% IPC at equal voltage and frequency, from node-enabled levers (budget in B2).
  - Single-cycle wakeup and select across the 9-wide window.
- **Named technologies:** Single-cycle wakeup and select, Shallow front end, Subthreshold predictor tables, AVX-512 exclusion (V1), Thread Director Class 0 (V1).
- **Deliberate absences:** no AVX-512, no AMX, no P-SMT, no SMT (V1). Each is a stated efficiency trade.

### A8. Act 7: The tiles on 06E
- **Low Power Island:** Lunar Eclipse (UHE), 1.2 to 8 W TDP range (V1). Darkmont (LPE): 16 cores in 4-core clusters, 128 KB L1 and 1 MB L2 per cluster, 8 MB shared L3. Factory-validated −80 mV undervolt bin (V1).
- **Xe4E (Arc Druid efficiency GPU):** 22 W peak, RTX 5060M-class raster (V1). Standby under 50 mW for the full die (V1). RTU4 ray tracing. Per-shader power gating.
- **LPNPU:** 88 TOPS, under 1.4 W, always-on (V1).
- **2DKR (new row):** the 2D Kanvas display tile on the LP Island (V1 LPNPU page). Owns the display path while the LP Island runs alone.
- **QuickSync BionzXR (new row):** eight high-performance cores on 06E for encode and AI upscaling. Streaming decode stays on the efficiency MFX cores (V1 MFX and BionzXR pages). Copper link to the IPU 8.2 L3 for entropy tables.
- **Named technologies:** LPNPU, Druid RTU4, Xe4E, 2DKR, BionzXR cores, Cluster power gating, Thread Director Class 0.

### A9. Act 8: Process and lithography
- **Claim:** 06E uses the same lithography generation as 14A, and its upper metal matches 04A so the two dies join cleanly.
- **Specs:** High-NA EUV at parity with 14A. Shared upper metal pitch with 04A. Efficiency metal stack.
- **Named technologies:** High-NA EUV, Shared upper metal pitch, Efficiency metal stack, Omni MIM decoupling.

### A10. Act 9: Cross-node partnership
- **Claim:** 06E is not a stacking node. It serves as the SRAM base die under another node's logic die, and it connects to other tiles through FOveros 2.0 photonic access.
- **Specs:** FOveros 2.0 photonic access to Kache Kore (V1). Cross-node Foveros base (roster). The Lunar Eclipse core reaches Kache Kore with no memory penalty (V1).
- **Lineage:** Intel Foveros. Lightmatter photonic IP (FOveros 2.0). Intel 04A team co-design (V1 Druid page).

### A11. Act 10: The 06E family of products
- **Claim:** The SKU tree shows how 06E tiles reach products, from the LPE-only entry SKU to the flagship.
- **Specs:** the SKU range (V1). Flagship tier: up to 2 Lunar Eclipse plus 5 to 8 Darkmont. Entry tier: LPE-only. Link to the SKU pages.

### A12. Act 11: Certification and proof
- **Claim:** Every 06E tile is qualified to the standards it ships under.
- **Certification set and design figures:**
  - **JEDEC JESD47 (general qualification):** high-temperature operating life of 1,000 h at a junction temperature of 125 °C or higher, at Vcc max, with zero failures across 3 lots (77 units). Early-life failure rate test at 48 to 168 h at 125 °C or higher.
  - **AEC-Q100 (automotive-grade parts):** Grade 1, −40 °C to +125 °C ambient.
  - **ENERGY STAR:** the page says "ENERGY STAR certified" and quotes no limit. The design figure is our own: sleep draw under 1 µW per always-on island, from the sub-µW retention of the island.
  - **EPEAT:** the page says "designed for EPEAT Gold." No tier numbers appear on the page.
  - **Intel Evo:** the platform is designed to the Evo responsiveness and battery requirements. Intel does not publish numeric Evo thresholds, so the page quotes the mark and no number.
- **Factory validation:** −80 mV bin on every Darkmont core (V1).
- **Footer note:** one TRL note at the bottom, per the page tone rule.

### A13. Footer
- Credit line: direction by Francis Gabriel D. Robledo, never "Dom-tron". One TRL note. Links to the 04A and 14A-E pages.

---

## Part B. Gap list, derived numbers, and basis lines (internal)

### B1. Node-level claims (checked)
- +54% performance per watt vs 14A: consistent with −35% power at equal performance (1/(1−0.35) ≈ 1.54). Kept.
- −61% idle leakage vs 14A: implies a 14A standby Ioff about 2.6× the 06E figure (1/(1−0.61) ≈ 2.56). Kept. The 14A absolute number is not in our sources, so the page quotes the ratio only.
- −35% power per transistor vs 04A (V1 Druid page): per-transistor basis. Kept as a Druid-page fact only. Not on the 06E page.
- +20% die area efficiency (V1 Druid page): not on the 06E page until a basis is written.
- "Below TSMC N5" standby leakage (V1 Druid page, no number): cut. Replaced by the 0.30 V figures in A3.

### B2. IPC: the rIPC budget and the simulation
- Budget (ROUND2 §9): lines (a) mispredict 17 to 13, (b) L1 5 to 4, (c) L2 17 to 12, (e) wide structures at same power, (f) single-cycle wakeup-select. Efficiency-estimate total 11.5 to 25.5%. The 22% target sits in the upper half.
- Page uses +22% IPC in product voice (coordinator ruling). The gem5 run is kept going to test it.
- **Simulation status:** gem5 stable X86 build was interrupted (no compile errors in the log) and was restarted in the background at Dec 15 17:34. It has not finished. No O3 sweep has run. No measured rIPC exists yet. The result goes into these internal notes when it lands.
- Plan when the build finishes: each knob alone, then combined, across the five static kernels (chase, branchy, hashtab, matmul, bytescan). Report the geometric mean against the Darkmont-on-18A baseline.

### B3. Naming, power delivery and family name
- **Power delivery:** PowerDirect. One lineage line on the page: "the second generation of the backside power line that began with PowerVia" (ruling 2). Roster and page use PowerDirect. V1's "PowerVia 1.5" is retired on the 06E page.
- **Family name:** FinFlex is dropped (TSMC's name). Proposed: **Stillwater nanosheet**. Needs the coordinator's OK. It is only a family name, so the page can change it in one place.
- **Decode and window:** 6-wide decode (V1) and a 9-wide scheduling window (roster) are different structures. The page labels both.

### B4. Derived numbers (the coordinator asked me to fill the open ones)
- **Standby Ioff, ULL family:** ≤1 pA/µm at 0.30 V and 25 °C. Basis: the 22FFL ultra-low-leakage family is sub-1 pA/µm (IEDM 2017 precedent). The V1 figure of "under 0.3 nA/µm" is 300 pA/µm, which is about 300 times the 22FFL family, and it was labelled gate leakage. It is retired.
- **Standby Ioff at 85 °C:** ≤60 pA/µm. Basis: subthreshold leakage roughly doubles every ~10 °C, and 60 K is about 2^6 ≈ 64×. Rounded down.
- **Signature cell:** 0.010 µm² per bit. Basis: 9.2× SRAM model in tiles_x9.json against the 22 nm HD bitcell (0.092 µm²). This is 2.6× smaller than the 3 nm research cell (0.026 µm²). The model's fallback is 3.5×. The page uses 0.010 µm² only after the coordinator OKs the 9.2× model.
- **Retention flip-flop resume:** under 10 µs. Basis: the time to bring up the on-die regulator and resonant mesh. Typical on-die regulator settle is single-digit microseconds.
- **Retention standby:** under 1 µW per always-on island. Basis: V1 sub-µW idle per cluster.
- **Resonant clock mesh saving:** 9 to 16% of core dynamic power. Basis: clock share 25 to 35% (ruling 7). Saving 35 to 45% on the V2 mesh (estimate), 30% on the V1 mesh (V1). Low end 0.35 × 0.25 = 8.75%, high end 0.45 × 0.35 = 15.75%.
- **Energy point:** nominal 0.10 (curve, Lunar Eclipse). The efficiency point is 0.65 × 04A per switch ≈ 0.052 (ROUND2 §3).

### B5. Leakage numbers to fix on V1 pages (V1 pages not touched)
- XCD-LED page and Lunar page: "under 0.3 nA/µm" as gate leakage. Rewrite as standby Ioff in pA/µm at 0.30 V and 25 °C (B4).
- ILCE-0 page: "0.6 nm effective gate pitch". Remove.
- Darkmont page: "+22% IPC" vs 14A. Now consistent with the page.

### B6. Clock and spec conflicts, resolved
- Max turbo: the core spec is 5.0 GHz (ruling). It matches the flagship SKU top. The 4.3 to 5.0 GHz SKU range stays in the SKU table. The 2.6 to 4.0 GHz Atom 500 range is LPE-only and stays in the SKU table.
- Base clock: 1.6 GHz on the core spec. The lowest SKU's 2.6 GHz is a SKU-level setting and is shown in the SKU table, not on the core spec.
- PPW: +54% (node level) is the page figure. The Lunar Eclipse +68% includes the architecture and stays on the Lunar page, with the basis line.

### B7. V1 claims not yet covered on the 06E page
- Darkmont: −72% minimum power per core, −60% system idle power vs the Panther Lake E-core (V1 Darkmont page). Not on the 06E page yet. Basis: the Panther Lake E-core on 18A.
- Lunar Eclipse: CET shadow stack, active on the UHE core (V1). Not yet placed. Planned for Act 6.
- Darkmont: 8 MB LP Island shared L3, 1 MB L2 per 4-core cluster (V1). In A8.
- Xe4E: 22 W peak and standby under 50 mW (V1). In A8.
- Lunar Eclipse crosses the 1.0 normalized performance line at about 4.8 W (V1 chart). The chart data needs its source before the page quotes it.

### B8. Certification figures: checked against published sources (Dec 15 2026)
- **JESD47 (checked):** HTOL at Tj ≥125 °C, Vcc ≥ Vccmax, 1,000 h, 3 lots / 77 units, 0 fails (clause 5.5, Table 1). ELFR at Tj ≥125 °C for 48 to 168 h, sample size from Table B at 60% confidence. Source: JESD47G copy at designers-guide.org. The 1,000 h duration does not by itself prove a use-life claim (clause 5.5(a)), so the page must not say it does.
- **AEC-Q100 (checked for the range only):** Grade 0 −40 to +150 °C, Grade 1 −40 to +125 °C, Grade 2 −40 to +105 °C, Grade 3 −40 to +85 °C. Source: Infineon KBA220733. The source does not give the AEC-Q100 HTOL duration, so the page quotes only the range.
- **ENERGY STAR (ruling, internal only):** the page quotes no ENERGY STAR limit, and the 06E design sleep figure is the island's sub-µW retention. The checked text follows for reference.
- **ENERGY STAR (checked, draft):** the Version 8.0 file I read is labelled "Final Draft Specification". For notebooks, sleep or ALPM at or below 2.5 W with network connectivity qualifies for Full Capability. ALPM can substitute for sleep and long idle at or below 10 W. TEC limits are by performance category (base 6.5 / 8.0 / 14.0 kWh). Check that the adopted Version 8.0 matches this draft before the page cites it.
- **EPEAT (ruling, internal only):** "designed for EPEAT Gold," with no tier numbers, and the page is not held for the criteria PDF. The checked text follows for reference.
- **EPEAT (checked, no tiers found):** the criteria page names EPEAT 2.0 for computers and displays, with five areas, and points to IEEE 1680.1 (2018) with amendment 1680.1a (2020). It gives no tier thresholds. The page quotes no tier until the criteria PDF is read.
- **Intel Evo (checked, no numbers):** Intel's Evo page states no numeric thresholds. It says only that designs must meet thresholds for responsiveness and battery life. Its battery figures (27.1 h Netflix, 17.5 h productivity) are Intel's own platform measurements, so they stay out of the 06E page.

### B9. Baseline conflict: resolved
- V1's Darkmont page says Panther Lake's E-core is on "14A". The fix is 18A (ruling 1). The page and ROUND2 §9 both use Darkmont on 18A.

### B10. Open items
- IPC sim: no result yet (B2).
- Family name Stillwater: waiting on the coordinator's OK (B3).
- Signature cell 0.010 µm²: waiting on the coordinator's OK on the 9.2× model (B4).
- Certification figures to verify against current published versions (B8).
- 04A, 14A-E and FOveros 2.0 pages: separate threads, not planned here.
