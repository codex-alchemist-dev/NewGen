# 06E round 2: V1 claims ledger, surpass list, open questions

Dec 15 2026. Follows README.md (sections 1b–1d, 4A, 4.7, coordinator rulings). Labels: **G** grounded (public number), **E** extrapolated, **S** speculative. **RED** = the V1 claim fails a physics check as written.

## 1. V1 claims ledger

Each row: V1 words (verbatim, source), mechanism, real precedent, gap to close.

| # | V1 words | Source | Mechanism | Real precedent | Gap / status |
|---|---|---|---|---|---|
| 1 | "0.6 nm" / "0.6nm-class FinFlex GAA" | every 06E page; `Intel/Eventide/index.html`; `Sony/XCD-LED` footnote | none | 18A-class naming is branding, not a length; no Si channel is 0.6 nm | **RED** as a length. Keep as name (coordinator ruling). Do not describe it as a gate length or pitch. |
| 2 | "0.6 nm effective gate pitch" | `Sony/ILCE-0/index.html` ~1233 | none | 18A contacted poly pitch is 50 nm (18A-P article) | **RED.** A pitch of 0.6 nm is impossible. Remove or replace. |
| 3 | "06E — world's #2 node" | `Sony/ILCE-0/index.html` ~1226 | density rank: 04A logic 85× vs 06E 60× (`tiles_x9.json`) | model only | **E.** Holds by the model. Reading agreed: #2 density, #1 efficiency-first design. |
| 4 | "generational leap beyond what any third-party foundry currently ships" | `Sony/ILCE-0/index.html` ~1233 | efficiency design, not density | TSMC N3/N2, Samsung 3GAE are performance-first | **E.** Define the metric (energy per op at a stated Vdd) or cut. |
| 5 | "world's first node built from the ground up for efficiency" (Francis headline) | README 1d | clean-sheet device, Vt menu, SRAM | 22FFL (IEDM 2017) was a low-power family on a derived 14nm process; 22FDX is planar FD-SOI, mainstream | **E.** Scope: "first leading-edge GAA node drawn clean-sheet for efficiency" (coordinator ruling, README 1d). |
| 6 | "+54% PPW vs 14A (node level)" / "+54% performance per watt over Intel 14A" | `Sony/XCD-LED` ~1237; `Intel/Eventide/CPU/LunarEclipse` ~274 | lower Vdd and low-leakage devices | 18A vs Intel 3 at 0.75 V: −38% energy (Intel). 18A-P vs 18A: −18% power at iso-performance | **E.** +54% PPW means about 35% less power at equal performance (1/1.54 = 0.65). That is slightly less than the 38% energy cut for 18A vs Intel 3 at 0.75 V, so it is inside grounded precedent. Quote the Vdd and frequency it was measured at. |
| 7 | "+22% IPC" (Darkmont 06E vs PTL 14A "at the same voltage and frequency") | `Intel/Eventide/CPU/Darkmont` ~338, ~485; `Sony/XCD-LED` ~1216 | IPC is cycles per instruction. At fixed microarchitecture it does not change with process. A process can change only memory latency in ns (cache, DRAM) and so the cycle count. | none for IPC from process | **RED.** IPC does not move with node at fixed design. Must be reframed: "+22% effective IPC at iso-frequency from lower cache and interconnect latency in ns", with the latency numbers. Otherwise cut. |
| 8 | "ultra-low standby leakage under 0.3 nA/µm" / "<0.3nA/µm gate leakage" | `Intel/Eventide/CPU/LunarEclipse` ~274; `Sony/XCD-LED` ~1215, ~1237 | HKMG thin oxide plus high-Vt | 22FFL ultra-low-leakage family: sub-1 pA/µm (Ioff), "up to an additional 75× reduction" | **RED on the word.** 0.3 nA/µm is 300 pA/µm, 300× the 22FFL ULL family. The page calls it "gate leakage" (XCD-LED) and "standby leakage" (Lunar). These are different quantities. Pick one, state the Vdd and temperature, and check the number. |
| 9 | "−35% power per transistor compared to Intel 04A at equivalent logic density" | `Intel/Eventide/GPU/Druid` ~726–764, ~810; `Intel/Eventide/index.html` ~2357 | Vdd, high-Vt, ABB | 18A vs Intel 3 at 1.1 V: −36% power. At 0.75 V: −38% energy. | **E.** Per transistor vs per switch differ by activity and frequency. Fix the basis (coordinator caveat, README section 3). |
| 10 | "At standby, the 06E die achieves leakage current below TSMC N5 — a node two full generations older" | `Intel/Eventide/GPU/Druid` ~755 | Vt and ABB | none | **E.** Comparison with no number. Give the standby current and Vdd. |
| 11 | "Standby draw <50mW (full Xe4E die)" | `Intel/Eventide/GPU/Druid` ~830 | leakage × area | none | **E.** Check: 50 mW at 0.6 V is 83 mA. At 0.3 nA/µm that is about 2.8 × 10⁸ µm of total gate width leaking. Compare with the Druid die's real gate width before quoting. |
| 12 | "0.18W per core" / "−72% min power per core" / "−60% system idle power" | `Intel/Eventide/CPU/Darkmont` ~196–223, ~485 | rebin, Vdd floor (−80 mV) | Panther Lake E-core, product data | **E.** Product numbers, not a node number. Define "min power" (what load, what Vdd). |
| 13 | "−80mV undervolt bin" (factory-validated) | Darkmont ~246, ~640 | Vdd floor from the device | Intel binning practice | **G** as a binning practice. Keep the −80 mV as the spec. |
| 14 | "SUB-µW IDLE / CLUSTER" | `Intel/Eventide/CPU/Darkmont` ~223 | power gating + leakage | none | **E.** Check against row 8 leakage and cluster width before quoting. |
| 15 | "<0.2W gate-off idle power" and "sub-nanosecond clock gating transit" | `Intel/Eventide/CPU/LunarEclipse` ~331 | ABB and clock gating | clock gating is ps–ns | **E.** "Transit" is not a term for this. Rewrite or cut. |
| 16 | "+68% PPW vs Panther Lake LP-E" | `Intel/Eventide/CPU/LunarEclipse` ~223–232, ~451 | node (+54%) plus microarchitecture | product comparison | **E.** The page says the +54% accounts for "the majority" of the gap. Keep the split explicit. |
| 17 | "Resonant clock mesh" | `Intel/Eventide/CPU/LunarEclipse` ~328 | LC resonance recovers clock energy | Intel and academic resonant clocking (2000s–2010s) | **G** technique. Energy recovery is real but partial. Quote the saving only with a measurement. |
| 18 | "Per-cluster granular DVFS" | `Intel/Eventide/CPU/LunarEclipse` ~334 | per-cluster power domains | standard DVFS practice | **G.** |
| 19 | "Multi-Vt adaptive body biasing (ABB)" | `Intel/Eventide/CPU/LunarEclipse` ~331; `Druid` ~740 | body bias shifts Vt | FD-SOI body bias (22FDX) | **G** technique. Bulk or GAA ABB is S for the magnitude. |
| 20 | "Metallization: shared upper pitch with 04A"; "bond directly … through FOveros 2.0 without impedance-matching bridge logic" | `Intel/Eventide/GPU/Druid` ~740–764 | same upper pitch | V-Cache-type bonding | **E.** The bond needs pad area and a shared pad plane (README 4.7). |
| 21 | "developed in parallel" (not a derivative of 04A) | `Intel/Eventide/GPU/Druid` ~740 | separate device work | none | **E.** Consistent with the headline if the metal stack is shared. Keep both facts together. |
| 22 | "AVX-512 excluded — 06E efficiency tradeoff" | `Intel/Eventide/CPU/LunarEclipse` ~310, ~639 | area and idle power of wide SIMD | none | **G** design choice. |

**Summary of RED items:** row 1 (as a length), row 2 (0.6 nm pitch), row 7 (IPC from process), row 8 (leakage unit and word). Fix these before any page copy goes live.

## 2. Surpass list (efficiency technologies past V1)

Each: precedent, numbers it buys, G or S.

1. **Steep-slope gate stack (NCFET).** Precedent: sub-60 mV/decade demonstrations in ZrOx and other negative-capacitance FETs (lab, 2008–2025 literature). Buys: lower Vdd at a fixed on/off ratio, the main lever on 06E's dynamic energy. **G** for demos, **S** for GAA production.
2. **Ultra-low-Vdd SRAM with assists.** Precedent: a 3 nm nanosheet SRAM macro functional to a **0.45 V** cell supply with supply boost, read and write assist, dual supply, and a high-density cell of **0.026 µm²** (IEEE OJSSCS, Jan 2025). Buys: the SRAM base die runs at the logic's low Vdd. **G** at 0.45 V with assists.
3. **Assist-free 6T signature cell at one shared low Vdd (coordinator signature).** Needs about 0.010 µm² (README section 3). That is **2.6× smaller** than the 0.026 µm² research cell above, and the research cell still needs assists. Buys: the 9.2× SRAM figure. **S.** Fallback: 0.026 µm² gives about 3.5× SRAM against 22 nm (0.092 µm²), not 9.2×.
4. **Backside power with per-island power gating (PowerVia / Super Power Rail).** Precedent: Intel PowerVia (droop up to 10× lower, +8–10% density, 18A); TSMC A16 Super Power Rail (2026). Buys: lower IR drop for always-on islands, which lets them run at lower Vdd. **G.**
5. **Stacked LP Island with its own SRAM base die.** Precedent: V-Cache (SRAM bonded under logic); Clearwater Forest (18A compute on Intel 3-T base); Foveros Direct 9 µm (production) and 3 µm (2nd gen). Buys: LP Island with cache outside its own footprint. **G** packaging, **S** for logic-on-logic with 06E. Gated on the floorplan study.
6. **On-die integrated voltage regulator for the always-on island.** Precedent: Intel Fivr (Haswell, 2013, on-package and on-die regulation for CPU domains). Buys: a per-island rail matched to the island's Vdd (the efficiency point). Efficiency at light load is the risk. **G** for the technique, **E** for 06E numbers (verify against the Intel foundry power-delivery white paper, 2026-08).
7. **Back-gate bias via backside metal.** Precedent: FD-SOI back-bias (22FDX); back-gated SRAM papers. Buys: run-time Vt control on a GAA device (README 4.4). **S** on GAA.
8. **Adiabatic / charge-recovery logic for slow always-on blocks.** Precedent: adiabatic logic (2LAL, PFAL) in research; resonant clock mesh (V1, G). Buys: energy recovered at low clock rates, where the ramp time is affordable. Not usable on the fast paths. **S** at scale.
9. **Non-volatile cold registers (ferroelectric).** Precedent: FeRAM in production MCUs; HfO₂ ferroelectric FETs in research. Buys: zero standby power for state that is kept across sleep (the cold registers in V1's E1080 base die). **G** FeRAM, **S** for logic-embedded at 06E.
10. **Low-leakage 2D channels (MoS₂ n, WSe₂ p).** Precedent: imec, ASML, TSMC complementary 2D transistors at **50 nm contacted poly pitch** on 300 mm, on/off above 10⁵, 94% of integrated devices switching (research). Open: wafer-scale transfer, contacts, doping, reliability. Roadmap: 2D channels 2033–2041 (imec/IRDS). Buys: a channel with almost no subthreshold leakage at sub-nm thickness. **G** research, **S** for 06E before 2033.
11. **Near-threshold logic library at 0.45–0.55 V.** Precedent: NTV logic in research; SRAM at 0.45 V with assists (item 2). Buys: the dynamic-energy square law (README section 3). Gated on items 2 and 3. **S.**
12. **Thermal path for the stacked always-on tier.** Precedent: Samsung claim of over 20% lower thermal resistance for hybrid bonding vs thermo-compression (GTC, March 2026); Intel 18A-P claims 50% higher thermal conductivity for the stack (Tom's Hardware). Buys: room for the hot-die-nearest-cold-plate rule (coordinator). **G** claims from the vendors, **E** for the stack.
13. **Approximate or error-tolerant logic for sensing and AON tasks.** Precedent: approximate computing research; error-tolerant ML inference. Buys: lower Vdd and fewer gates on the always-on path, if the task tolerates error. **S.**
14. **Body-bias-assisted Vt ladder for LP Island and LPNPU.** Precedent: V1 multi-Vt ABB (G); 18A-P's 5+ Vt pairs (G). Buys: a lower Vdd floor with run-time Vt. **G** for the Vt menu, **S** for the ABB range on GAA.

Items 1, 3, 7, 8, 11, 13 are speculative (S). Items 2, 4, 9 (FeRAM), 12 are grounded enough to put in a V2 page with the precedent named.

## 3. Open questions for Francis (coordinator brings these to him)

**Q1. Headline wording.**
- A. Keep "the world's first node built from the ground up for efficiency", scoped in the footnote to leading-edge nodes. *(Pick.)*
- B. Use "the first leading-edge GAA node drawn clean-sheet for efficiency" as the headline, with no footnote needed.
- C. Keep the headline and drop the footnote.
*Why A:* it keeps Francis's line and is defensible. The footnote is the only thing that makes the claim hold.

**Q2. The "+22% IPC" claim (RED, row 7).**
- A. Reframe as "+22% effective IPC at iso-frequency, from lower cache latency in ns", and publish the latency numbers. *(Pick, if a measured latency exists.)*
- B. Drop the number and keep "lower latency" in words.
- C. Keep it as written (not recommended: IPC does not move with node at a fixed design).

**Q3. Leakage number and word (RED, row 8).**
- A. Use "standby leakage" as Ioff in pA/µm at a stated Vdd and temperature. Fix the number to what the team measured or models. *(Pick.)*
- B. Keep "gate leakage" and quote gate current separately.
- C. Keep "<0.3 nA/µm" and leave the unit and word as V1 has them (not recommended: a 300× gap to the 22FFL precedent).

**Q4. SRAM density for the signature cell (item 3).**
- A. Keep the 9.2× figure and the assist-free 0.010 µm² signature as speculative. Show the fallback (about 3.5× at 0.026 µm²) on the page.
- B. Use the fallback 3.5× as the public figure now, and keep 9.2× for the research note.
- C. Keep 9.2× as the public figure with no fallback (not recommended: the research cell is 2.6× larger).
*Pick A, with the fallback shown next to it.*

**Q5. Which surpass items go into the V2 page as headline features.**
- A. Assist-free signature SRAM (S), backside-power islands (G), stacked LP Island (G packaging, S logic-on-logic). *(Pick.)*
- B. Add the 2D-channel roadmap (G research, S for 06E before 2033).
- C. Add the NCFET steep-slope gate (S for production).
*Why A:* the grounded items carry the page, and the signature is the one clean-sheet bet.

## 4. Sources (fetched Dec 15 2026)
- IEEE OJSSCS (Jan 2025), 3 nm nanosheet SRAM with 0.45 V cell supply: https://doaj.org/article/ce52f5422b6b44e48a0d4fd5f372d9c1
- imec / ASML / TSMC 2D complementary transistors (50 nm CPP): https://www.tomshardware.com/tech-industry/semiconductors/imec-asml-and-tsmc-build-complementary-2d-material-transistors-at-50nm-pitch-on-a-300mm-wafer
- NCFET sub-60 mV/dec demonstrations (search results): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7855158/
- Intel foundry power-delivery white paper (2026-08), not fetched in full: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-08/foundry-power-delivery-white-paper.pdf
- 22FFL (IEDM 2017): https://fuse.wikichip.org/news/567/iedm-2017-intel-details-22ffl-a-relaxed-14nm-process-for-foundry-customers-targets-mobile-and-rf-apps/2
- Intel 18A and 18A-P, PowerVia and Intel 3 comparison (Tom's Hardware, Oct 2026): see README section 8.

## 5. Carry-over from 14A-E (Francis's rule, Dec 15)

Rule: 04A is a generational upgrade over 14A-E, so every 14A-E technology carries into the 06E line at parity or as a newer generation. Source: section 14.2 of `docs/v2/intel/nodes/14A-E/README.md` on v2-docs, and section 14.4 rulings (b) and (c).

| 14A-E technology (section 14.2) | 06E status | Carry-over | Note |
|---|---|---|---|
| 1. PowerDirect backside power (2nd-gen PowerVia) | parity | take PowerDirect; the 06E island gating (surpass item 4) is the newer generation | G |
| 2. High-NA EUV on 14A (first node) | parity / TBD | 14A-E EUV is "TBD"; 06E should not assume High-NA | open for Francis |
| 3. RibbonFET 2, four stacked nanosheets | parity | take it. The sheet count is a low-leakage choice on 06E (fewer sheets is a candidate, S) | must be checked |
| 4. 14A Turbo Cells (max frequency) | not carried | efficiency node does not need a max-frequency cell; the low-power cell replaces it | design choice |
| 5. Omni MIM 397 fF/µm² (18A) | parity | take it for the always-on LDO and PLL decoupling. 14A-E MIM is an assumption (ruling 6) | G (18A), S (06E) |
| 6. 18A-P design-rule compatibility | parity | take it. Shared upper pitch with 04A (V1) is this rule | G |
| 7. 18A-PT Foveros Direct base die | parity | take it; the 06E stack uses the same bond (README 4.7) | G |
| 8. Analog does not scale | applies | the always-on analog (LDO, POR, bias) stays on the non-leading node or a 06E analog variant | G |
| 9. SRAM 4.4× (14A-E, 18A cell) | newer generation | 06E claims 9.2× (section 3). Must be shown, not assumed. Signature cell (4A.4) is the newer generation | S |
| 10. 14A performance (+15% perf/W over 18A, Intel SPIE 2024) | newer generation | 06E efficiency point is the newer generation for perf/W at low Vdd (README section 3) | E |
| 11. 18A vs Intel 3 track record (−38% energy at 0.75 V) | precedent | the grounded basis for 06E's efficiency-point figure | G |

Carry-over items that are newer generations on 06E (surpass list, section 2): items 4 (backside power gating), 2 (ultra-low-Vdd SRAM), 3 (assist-free signature cell), 6 (multi-Vt ABB range), and 5 (stacked LP Island).

Open for Francis:
- **EUV for 06E.** Options: A) TBD, as 14A-E; B) use High-NA (as 14A), which raises cost; C) DUV only for 06E. *Pick: A*, since 14A-E EUV is TBD and the 06E cost case depends on it.
- **Turbo cells.** Options: A) drop them; B) keep a low-power equivalent; C) keep the max-frequency cell for the Druid tiles. *Pick: B.*

## 6. Coordinator rulings on round 2 (Dec 15)

- **Headline:** keep Francis's wording, with the scope footnote (docs only).
- **Leakage:** write standby Ioff in pA/µm at a stated Vdd and temperature. The V1 pages that say "gate leakage" (XCD-LED) and "standby leakage" in nA/µm (Lunar) need matching wording. Those V1 page edits are not part of this PR. Raise them as a separate PR.
- **SRAM:** 9.2× stays canon, marked speculative (S). 3.5× (0.026 µm² research cell against 22 nm) is the documented fallback. Docs only, not on the page.
- **Headline features:** the pick in section 3, Q5 (signature SRAM, backside-power islands, stacked LP Island).
- **"0.6 nm":** a marketing node name, never a physical length. The "0.6 nm effective gate pitch" on ILCE-0 is to be fixed (V1 page, separate PR).
- **"+22% IPC":** on hold; the reframe goes to Francis.

## 7. Coordinator rulings on carry-over (Dec 15)

- **EUV:** 06E uses High-NA EUV, at parity with 14A. It is the #2 density node, so it cannot trail 14A-E's lithography. This overrides the "TBD" pick in section 5.
- **Turbo cells:** replaced by a low-power equivalent cell library, named plainly as "efficiency cells". The max-frequency Turbo Cell is not carried to 06E.

## 8. Page-rewrite fixes (applied when the V2 pages are written; V1 pages not touched)

1. `Sony/XCD-LED/index.html` (~line 1215, 1237): "<0.3nA/µm gate leakage". Rewrite as standby Ioff in pA/µm, with the stated Vdd and temperature. Gate leakage is a separate quantity.
2. `Intel/Eventide/CPU/LunarEclipse/index.html` (~line 274, 331): "ultra-low standby leakage under 0.3 nA/µm" and "<0.3 nA/µm". Same rewrite as item 1.
3. `Sony/ILCE-0/index.html` (~line 1233): "0.6nm effective gate pitch". Remove. 0.6 nm is a marketing node name, not a length. Gate pitch for 18A is 50 nm contacted poly pitch.
4. `Intel/Eventide/CPU/Darkmont/index.html` (~line 338, 485): "+22% IPC" on the 06E vs 14A basis. Held for Francis (the reframe is his call).
5. `Intel/Eventide/GPU/Druid/index.html` (~line 755): "below TSMC N5" with no number. Add the standby current and Vdd, or cut.

## 9. Node-enabled rIPC budget (Francis: +22% from the node, not from caches)

**Definition used here.** rIPC = IPC of the 06E core ÷ IPC of the baseline core at the same clock and the same microarchitecture. Only the node may change: device speed, wire delay, SRAM access time, leakage and density. Anything that adds structure (bigger caches, bigger ROB) is not node-driven and is not counted.

**Status of the numbers.** The literature search returned sources but no per-cycle sensitivity I could cite with a number, so every input below is an assumption (E) to be replaced by a gem5 run or a measured trace. The arithmetic is the point of this section; the inputs are the thing to check.

| Line | Mechanism | Assumptions (E) | Node-only? | Effect on CPI | rIPC (low / mid / high) | Label |
|---|---|---|---|---|---|---|
| (a) Shallower pipeline, mispredict penalty 17 → 13 cycles | faster logic lets the same clock use fewer stages | branch MPKI 5 (low) to 8 (high); baseline CPI 1.0 | yes (fewer stages at the same clock needs faster logic) | 4 cycles × MPKI/1000 = 0.020 (low) to 0.032 (high) | 2.0% / 2.5% / 3.2% | E |
| (b) L1 load-to-use 5 → 4 cycles | faster SRAM access in ns; the cycle count drops only if the access crosses a cycle boundary | loads 30% of instructions; fraction of load latency exposed to the pipeline 5% (low) to 15% (high) | yes | 1 cycle × 0.30 × exposure = 0.015 (low) to 0.045 (high) | 1.5% / 3.0% / 4.5% | E |
| (c) L2 latency 17 → 12 cycles (latency only, not size) | faster SRAM and wires; Lunar's private L1/L2 are on 06E | L1 misses to L2 at MPKI 20; exposed fraction 50% | yes (latency only) | 5 × 20/1000 × 0.5 = 0.05 CPI | ~5% (mid); 2–5% range | E |
| (d) 2-tier monolithic, single-cycle bypass across 3 clusters | shorter wires | none credible yet | packaging, not node | not counted | 0 counted | S, no precedent |
| (e) Low-leakage ROB, PRF and predictor growth | more structure at the same power | none | no: structure growth, the same argument as bigger caches | not counted | 0 counted | excluded (microarchitecture) |

**Total counted (a)+(b)+(c):** low 5.5%, mid about 9%, high about 12.5%. Individual lines overlap, so the sum is an upper bound.

**Verdict.** Under these assumptions, node-only levers reach roughly 5–13% rIPC, not 22%. The two lines that would reach 22% are (d) and (e), and neither is a node effect: (d) is packaging with no precedent, and (e) is structure growth, which is the argument Francis rejected for caches. To reach 22% from the node, the node has to cut more latency cycles than the mid case, which needs (i) a 06E L2 latency much lower than 5 cycles, or (ii) a clock that is set by the efficiency point with a deeper cycle budget. Neither is grounded.

**Needed to settle it:**
1. A gem5 run (toolbox, `docs/v2/_toolbox`) on the baseline and on each latency change, to replace the E inputs with measured sensitivities.
2. Francis's definition of the baseline: V1 says "+22% IPC" for Darkmont (06E) over Panther Lake's core, not Lunar Eclipse over 18A. The baseline sets the number.
3. Whether structure growth enabled by low leakage (line e) counts as node-enabled. This is the decision to bring to Francis.
