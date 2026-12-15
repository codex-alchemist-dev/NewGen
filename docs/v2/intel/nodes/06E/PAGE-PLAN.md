# 06E V2 page: content plan and gap list

Status: draft for coordinator review (Dec 15 2026). Part A is the page plan, written section by section in product voice. Part B is the gap list, the open numbers and the questions. Part B stays internal. Nothing in Part A goes on a page until the coordinator signs off.

Sources read in depth: V1 Eventide index (06E process section), Lunar Eclipse CPU page, Darkmont LP-E page, Druid page (06E process block), LPNPU and BionzXR tile pages, Thread Director page, MFX tile page. Also TECH-STACK.md, INVERSA.md, ROUND2.md (sections 1 to 10).

---

## Part A. Page plan

### A1. Hero: the node
- **Headline:** "The world's first node built from the ground up for efficiency." Fine print, scoped to leading-edge nodes (per the coordinator ruling in ROUND2 §6).
- **Subhead:** Efficiency and IPC first, not clock speed or density. 06E is a sibling to 04A, not a derivative of it.
- **Stats strip:** four numbers, each with its basis line. Candidates: +54% PPW vs 14A (under review, see B1), −61% idle leakage vs 14A (under review), the IPC uplift from the rIPC budget (pending the simulation, see B2), and "under 1 ns" power-gate transitions (V1, confirmed).
- **Name line:** "Intel 06E" with the marketing name "0.6 nm-class". The page never presents 0.6 nm as a length (ROUND2 §6).
- **Tiles on 06E:** LP Island (Lunar Eclipse and Darkmont), Xe4E, LPNPU, QuickSync BionzXR, the SRAM base die.

### A2. Act 1: The efficiency premise
- **Claim:** Most of what a user does is light work. 06E is built for that work, and the performance curve shows it.
- **Specs:** the performance-versus-power curve (Lunar Eclipse against Darkmont, V1 chart). The curve is the page's energy figure (ROUND2 §3, "publish energy as a curve").
- **Lineage:** Intel Lunar Lake's efficiency ethos (V1), Panther Lake's E-core (Darkmont), and the 22FFL low-power family (IEDM 2017) as the precedent for low-leakage libraries.
- **Named technologies:** Multi-Vt set, Ultra-low-leakage family, Efficiency cells.

### A3. Act 2: The transistor
- **Claim:** A transistor that keeps leakage low at standby and switches steeply at low voltage.
- **Specs:** standby Ioff in pA/µm at a stated Vdd and temperature (open, see B5). Inversa switches at 0.3 to 0.4 V (coordinator figure, needs its basis line).
- **Named technologies:** Inversa (ferroelectric HfZrO gate stack), RibbonFET 2 (four stacked nanosheets, Intel 14A), Multi-Vt set, Ultra-low-leakage family.
- **Lineage:** RibbonFET (Intel 14A), 22FDX body bias for the body-bias ideas.

### A4. Act 3: Power delivery and idle
- **Claim:** Every always-on island has its own power network, gate and regulator. Idle costs almost nothing.
- **Specs:** power gate under 1 ns, sub-µW idle per cluster (V1, confirmed), idle state of the Lunar Eclipse core under 0.2 W with the gate off (V1).
- **Named technologies:** PowerDirect (or the V1 name, see B3), Power islands, Cluster power gating, On-die regulator per island, Omni MIM decoupling.
- **Lineage:** Intel 14A PowerDirect, 18A PowerVia (the backside power precedent).

### A5. Act 4: Body bias, voltage and clocks
- **Claim:** The core tunes its own threshold and clock energy, cluster by cluster, from idle to turbo.
- **Specs:** per-cluster DVFS (V1: granular per-cluster DVFS). Lunar Eclipse turbo to 4.8 V1 max, with SKU spread to 5.0 GHz (open, see B6). Resonant clock mesh: −30% clock network power at equal frequency (V1), and the 06E estimate of 9 to 16% of core dynamic power (ROUND2 §10).
- **Named technologies:** Adaptive body bias (ABB), Self-referenced Vt ladder, 06E-DVFS, Resonant clock mesh (Lunar Eclipse), Adiabatic clock lane, Resonant reset tree.
- **Lineage:** Intel 06E's V1 clock network and ABB claims, FD-SOI body bias (22FDX).

### A6. Act 5: Memory that stays cold
- **Claim:** State survives sleep at zero standby power, and the register file costs little at low power.
- **Specs:** Lunar Eclipse private L1 128 KB and L2 3 MB per core (V1). Signature cell area (open, see B4). Retention flip-flops resume in microseconds (number pending, see B7).
- **Named technologies:** Signature cell, Efficiency cells, Cold-state registers (register arrays), Retention flip-flops (sequential logic state), Pulse-latched cold registers, Ferro-gated read port, Charge-shared bit line, Private L1 and L2, Wide structures at low power.
- **Cross-reference:** the cold-state register and retention flip-flop rows point at each other (PR 206).

### A7. Act 6: The core that does more per clock
- **Claim:** The UHE core is first for every thread (Thread Director Class 0) and does more work per cycle than a same-clock peer.
- **Specs:** 6-wide decode (V1, confirmed). IPC uplift from the node, the rIPC budget (B2). Mispredict cost and wakeup latency lines from the budget, once measured.
- **Named technologies:** Single-cycle wakeup and select, Shallow front end, Subthreshold predictor tables, AVX-512 exclusion (V1), Thread Director Class 0 (V1).
- **Deliberate absences:** no AVX-512, no AMX, no P-SMT, no SMT (V1 Lunar Eclipse page). Each one is a stated efficiency trade.

### A8. Act 7: The tiles on 06E
- **Low Power Island:** Lunar Eclipse (UHE) and Darkmont (LPE, 16 cores, 4-core clusters, 128 KB L1 and 1 MB L2 per cluster, 8 MB shared L3). −80 mV factory-validated undervolt bin (V1).
- **Xe4E (Arc Druid efficiency GPU):** RTX 5060M-class raster at 22 W peak (V1), under 50 mW standby for the full die (V1), RTU4 ray tracing, per-shader power gating, adaptive clock stepping every 100 µs (V1).
- **LPNPU:** 88 TOPS, under 1.4 W, always-on (V1).
- **QuickSync BionzXR:** eight high-performance cores on 06E for encode; the streaming decode runs on the efficiency MFX cores (V1, MFX tile page).
- **Named technologies:** LPNPU, Druid RTU4, Xe4E, Cluster power gating, Thread Director Class 0.

### A9. Act 8: Process and lithography
- **Claim:** 06E uses the same lithography generation as 14A, and its upper metal matches 04A so the two dies join cleanly.
- **Specs:** High-NA EUV at parity with 14A (ROUND2 §7). Shared upper metal pitch with 04A. Efficiency metal stack.
- **Named technologies:** High-NA EUV, Shared upper metal pitch, Efficiency metal stack, Omni MIM decoupling.

### A10. Act 9: Cross-node partnership
- **Claim:** 06E is not a stacking node. It serves as the SRAM base die under another node's logic die, and it links to 04A through FOveros 2.0.
- **Specs:** FOveros 2.0 photonic access to Kache Kore (V1). Cross-node Foveros base (roster). Hybrid bonding pitch (14A-E and 04A figures, see the carry-over in ROUND2 §5).
- **Lineage:** Intel Foveros, Lightmatter photonic IP (V1, FOveros 2.0), Intel 04A team co-design (V1 Druid page).

### A11. Act 10: The 06E family of products
- **Claim:** The SKU tree shows how 06E tiles go into products, from the entry SKU to the flagship.
- **Specs:** the SKU range (V1: 0 to 2 Lunar Eclipse plus 5 to 8 Darkmont in the flagship tier, LPE-only at the floor). Link to the SKU pages.

### A12. Act 11: Certification and proof
- **Claim:** Every 06E tile is tested before it ships.
- **Specs:** factory-validated −80 mV bin (V1). The certification list is not yet written (gap B8). TRL note at the bottom, one note only (page tone rule, Dec 15 21:11).
- **Lineage:** the Intel and Sony lines on the page (BionzXR is an Intel × Sony tile).

### A13. Footer
- Credit line: direction by Francis Gabriel D. Robledo (never "Dom-tron"). One TRL note. Link to 04A and 14A-E pages.

---

## Part B. Gap list, open numbers and questions (internal)

### B1. V1 claims V2 does not yet cover, or covers with a changed number
- +54% PPW vs 14A (node level). Under review. V1 says it is node-level, and Lunar Eclipse's "+68%" is said to include architecture (V1 Lunar page, PPW paragraph). Decide which number the page quotes.
- −61% idle leakage vs 14A. Needs a basis (leakage in pA/µm at stated Vdd and T) before it goes on the page.
- −35% power per transistor vs 04A (V1 Druid page). The basis is per transistor, not per switch (ROUND2 §3). Not in V2 yet.
- +20% die area efficiency (V1 Druid page). Not in V2 yet.
- "Below TSMC N5" standby leakage (V1 Druid page, no number). Cut, or add a number and a Vdd.
- −72% minimum power per core and −60% system idle power vs the Panther Lake E-core (V1 Darkmont page). Not in V2 yet.
- −80 mV certified undervolt bin (V1 Darkmont page). Not in V2 yet; it belongs in Act 11.
- Lunar Eclipse TDP operating range 1.2 to 8 W and idle under 0.2 W (V1 Lunar page). Partly in A4; the TDP range is not.
- Lunar Eclipse performance target: at least the Panther Lake P-core single-thread (V1). No measurement behind it yet (see B2).
- Lunar Eclipse crosses the 1.0 normalized line at about 4.8 W (V1 chart). Needs its source data.
- Darkmont 8 MB LP Island shared L3, 1 MB L2 per 4-core cluster, 128 KB cluster L1 (V1 Darkmont page). Not in V2 yet.
- Xe4E 22 W peak and RTX 5060M-class raster (V1 Druid page). Not in V2 yet; it needs a basis for the comparison.
- LPNPU 88 TOPS and under 1.4 W (V1, confirmed; in A8).
- BionzXR eight cores, IPU 8.2 L3 copper link (V1 BionzXR page). Not in V2 yet.
- Lunar Eclipse CET shadow stack, no overhead claim (V1 Lunar page). Not in V2 yet; it belongs in Act 7 or Act 11.
- 2DKR tile on the LP Island (V1 LPNPU page). Not in V2 yet.
- Thread Director Class 0 routing and the LP Island first-assignment rule (V1 Thread Director page). In A7; the routing diagram is not yet planned.
- Per-cluster DVFS and sub-1 ns gating: in V1 and V2, consistent.

### B2. IPC simulation result: not run yet
- The rIPC budget (ROUND2 §9) sums to 11.5 to 25.5% from the efficiency estimates, and the 22% target sits in the upper half. Nothing is measured yet.
- gem5 status: the stable X86 build is still compiling (about 500 objects so far, no gem5.opt yet). The configs (darkmont_o3.py) and five static kernels are ready. The O3 sweeps (mispredict 17 to 13, L1 5 to 4, L2 17 to 12, ROB and PRF growth, single-cycle wakeup-select) have not run.
- Result: no measured rIPC yet. The page cannot quote 22% from the simulation until the sweeps finish.
- Plan: after the build, run each knob alone, then combined, with the five kernels. Report the geometric mean against the baseline. PR 181 stays a draft until then.

### B3. Naming and power delivery decisions
- V1 says PowerVia 1.5 backside power. The V2 roster says PowerDirect (14A-style). Pick one for the page. My recommendation is PowerDirect, since 06E's backside network is the 14A family. Needs a coordinator call.
- V1 says "FinFlex GAA". The roster says RibbonFET 2. Keep FinFlex as the family name, or drop it.
- V1 says "6-wide decode". The roster has "9-wide window" for wakeup-select. These are different structures (decode width versus the scheduler window). The page should say both, labelled.

### B4. Open numbers in the plan
- Signature cell 0.010 µm²: derived from the 9.2× SRAM model in tiles_x9.json, which is 2.6× below the 3 nm research cell (0.026 µm²). The fallback is 3.5×. Keep it internal until checked.
- Inversa switching at 0.3 to 0.4 V: a coordinator figure with no basis line yet.
- Standby Ioff in pA/µm: the number is not set. It needs a stated Vdd and temperature. V1's "under 0.3 nA/µm" is the 300 pA/µm figure, which is about 300 times the 22FFL ultra-low-leakage family. It has to be rewritten.
- Energy point 0.10 (nominal, from the curve), and the efficiency point 0.65 × 04A per switch, which is about 0.052 (ROUND2 §3).
- Resonant clock mesh saving: 9 to 16% of core dynamic power (ROUND2 §10). It rests on a 25 to 35% clock share. The coordinator says the published range is 25 to 40%.

### B5. Leakage numbers to fix (V1 pages not touched)
- XCD-LED page and Lunar page: "under 0.3 nA/µm" as gate leakage. Rewrite as standby Ioff in pA/µm at stated conditions (ROUND2 §8).
- ILCE-0 page: "0.6 nm effective gate pitch". Remove.
- Darkmont page: "+22% IPC" vs 14A. Held for Francis.

### B6. Lunar Eclipse spec conflicts
- Max turbo: 4.8 GHz on the core spec, but 4.3 to 5.0 GHz on the flagship SKUs, and 2.6 to 4.0 GHz on the Atom 500 SKUs. The page needs one core spec and a SKU table.
- Base clock: 1.6 GHz on the core spec, 2.6 GHz on the lowest SKU. Same fix.
- PPW: +68% (Lunar page) against +54% (node level). Both on the page needs the basis for each.

### B7. Retention flip-flops: unquantified
- "Microsecond resume" and "near-zero standby" need a number. Needs a basis for the resume time and a standby figure.
- The Druid "always-on" and "standby below 50 mW" claims need the same treatment.

### B8. Certification list: not yet written
- The V1 certification claims are the −80 mV bin and the Intel and Sony marks. Missing: the full certification list the NewGen way asks for (bells and whistles). Ask the coordinator which certifications Francis wants shown.

### B9. Baseline for the IPC claim: a conflict to resolve
- V1 Darkmont page says Panther Lake's E-core is on "14A". The coordinator and ROUND2 §9 use "Darkmont on 18A" as the baseline. The page has to name one node for Panther Lake, and the IPC claim depends on it.

### B10. Questions for the coordinator
1. Panther Lake baseline node for the rIPC claim: 18A (ROUND2 §9) or the V1 "14A"? The page has to pick one.
2. PowerDirect or PowerVia 1.5 as the backside power name on the page (B3)?
3. Keep FinFlex as a family name, or drop it for RibbonFET 2?
4. Which Vdd and temperature for the standby pA/µm figure (B4)?
5. Which certifications go on the page for Act 11 (B8)?
6. Should 2DKR and the BionzXR cores get their own rows in Act 7?
7. Is the 25 to 40% clock share range the one to cite, or the 25 to 35% assumption in ROUND2 §10?

### B11. Not started
- Plans for 04A, 14A-E and FOveros 2.0 pages. The coordinator asked to finish each node page before moving on, so these are next in order.
