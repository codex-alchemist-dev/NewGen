# 04A transistor: 2D-channel CFET (proposal, label S)

Status: proposal to the coordinator, from Francis's choice (Dec 15 13:34). Not merged until the coordinator OKs it.

## 1. The choice

Stacked n/p CFET with atom-thin channels: MoS2 nFET over WSe2 pFET (WS2 as an alternative pFET). It is the successor to 14A's RibbonFET 2.

**Proposed name:** "RibbonFET 3 / 2D CFET". The word "RibbonFET" continues the Intel line, and "2D CFET" says what changed.

## 2. Precedent (what exists today)

| Item | Precedent | What it shows | Gap |
|---|---|---|---|
| Complementary 2D on 300 mm | imec, ASML, TSMC, June 2026 (VLSI 2026). Tom's Hardware: [imec, ASML and TSMC build complementary 2D transistors at 50 nm pitch on a 300 mm wafer](https://www.tomshardware.com/tech-industry/semiconductors/imec-asml-and-tsmc-build-complementary-2d-material-transistors-at-50nm-pitch-on-a-300mm-wafer) | n-MoS2 and p-WSe2/WS2 at 50 nm CPP, one standard 0.33-NA EUV exposure, channel length down to 28 nm, on/off above 1e5, 94% of transistors switching | Residue-free transfer at production throughput, fab-compatible low-resistance contacts, controllable doping, long-term reliability. Quasi-CMOS: films are transferred side by side, not grown in one flow |
| Intel 2D GAA | Intel, IEDM 2024. Tom's Hardware: [Intel 2D transistors at IEDM 2024](https://www.tomshardware.com/pc-components/cpus/intel-looks-beyond-silicon-outlines-breakthroughs-in-atomically-thin-2d-transistors-chip-packaging-and-interconnects-at-iedm-2024) | Molybdenum TMD gate-all-around NMOS and PMOS, 30 nm gate length, NMOS drive about 2× the next-best published result (Intel's claim) | No absolute on-current and no contact resistance published in the coverage |
| CFET demos | Intel, Samsung and TSMC 3D-stacked transistor demos, IEEE Spectrum: [Intel, Samsung, and TSMC demo 3D-stacked transistors](https://spectrum.ieee.org/cfet-intel-samsung-tsmc) | Stacked n over p works in silicon; TSMC reports smaller SRAM cells from CFET | Silicon CFET only; not 2D |

Limits of the precedent: the best 2D result is a 30 nm gate, and the best channel-length result is 28 nm. No sub-10 nm 2D gate has been shown.

## 3. What it buys (S)

- **Cell density:** about 2× from CFET (n and p stacked in one footprint). Coordinator figure, labelled S. The imec roadmap has CFET at A7 (2033); the 04A number is a target.
- **Electrostatics:** 2D channels keep gate control at very short lengths. Today's 2D results: 28 nm channel (imec, 2026) and 30 nm gate (Intel, 2024).
- **Sub-10 nm gate, target (S):** no 2D CFET at that size exists yet. The physics precedent is Desai et al., *Science* 2016, a MoS₂ transistor with a 1 nm carbon-nanotube gate, which shows that 2D channels resist short-channel effects at that scale. The page must say "target, S", not "shown".
- **Leakage:** thin channel plus high-band-gap material. Imec reports on/off above 1e5. 04A leakage numbers are not published.

## 4. How it backs 85x (per tier footprint, vs Intel 22 nm)

Anchor (from the 04A README, to verify): Intel 22 nm logic ≈16.5 MTr/mm² (Intel disclosure); N2 ≈313 MTr/mm² (TSMC public claim). Ratio 22 nm → N2 ≈ 19×. So 85× needs **≈4.5× beyond N2**.

| Lever beyond N2 | Factor (S unless stated) | Source / note |
|---|---|---|
| CFET (2D channels), n over p in one footprint | ≈2.0× | Coordinator figure |
| Backside power and signal, cell-height gain | ≈1.1–1.25× | Coordinator range |
| 2D-specific CPP shrink (Lg ≈ 5–10 nm holds electrostatics; Si nanosheets stall near 12–14 nm) | ≈1.3× (CPP −25–30%) | Coordinator ruling; 2D-specific, not in the Si roadmap |
| Hyper/High-NA metal pitch and DTCO track reduction | ≈1.4× | Coordinator ruling |
| **Pitch × DTCO (the two rows above)** | **≈1.8× (1.3 × 1.4)** | Coordinator ruling; the key bet |

Product check: 2.0 × (1.10 to 1.25) × 1.8 = **4.0 to 4.55×** beyond N2, against the 4.5× needed for 85×.

- At the top of the cell-height range (1.25×), the product reaches 85× (≈4.55 vs 4.5).
- At the bottom (1.1×), it gives about **76×** (85 × 4.0 / 4.5).

**Closed (Dec 16, Francis card).** The gap is closed by backside signal routing on top of backside power, plus a shorter 2D-CFET cell. Two factors are added to the product above:
- Routing frees 10–15% of cell area: ×1.11–1.18.
- Shorter cell: baseline is the imec A7 CFET cell, 80 nm high, 4.5 tracks (README.md section 2 table). A 12% cut is 9.6 nm, leaving 70.4 nm (ratio 80 ÷ 70.4 = 1.136, used as 1.13). The cut comes from 2D channels below 1 nm needing no fin-pitch margin (coordinator's basis). One full track is 80 ÷ 4.5 = 17.8 nm, which is 22% of the cell. So the 12% cut is about half a track, not one track as first written.

Applied: low end 4.0 × 1.11 × 1.13 = **5.0×**; high end 4.55 × 1.18 × 1.13 = **6.1×**, against the 4.5× needed. Recorded target: **5.0–6.0× beyond N2**, closing 85×.

So 85× holds as S, with the 2D-specific CPP shrink named as the key bet. Without the 2D CPP term (roadmap-only pitch and DTCO, ~1.5×), the total is about 3.3–3.8× beyond N2, or roughly 63–72× vs 22 nm.

## 4a. Post-lock change: contacts, sheet stack and parasitics (Francis card, Dec 16 19:09 PH)

Francis approved three changes together on a card. Post-lock, logged here and in FRANCIS-DECISIONS.md. Not closed: the numbers below are for coordinator review.

**Inputs**
- Semimetal contact: Sb(01-12) on monolayer MoS2. Li et al., *Nature* 613, 274 (2023), "Approaching the quantum limit in two-dimensional semiconductor contacts". Lowest measured Rc is **42 Ω·µm** at channel density about 3×10¹³ cm⁻², near the quantum limit of 29.6 Ω·µm at that density. **The average reported is about 209 Ω·µm.** The paper's ab initio work says the low value needs back-gate-induced doping of the contact region (about 28 kΩ·µm with no bias, about 155 Ω·µm at 10 V back-gate).
- Three stacked 2D sheets per device: coordinator's card, about 3× drive per footprint. No source read for this; treated as an assumption.
- Heavy doping at the contacts, toward imec's ≤10 Ω·µm target. No number or source read; treated as an assumption.
- Baseline and target (imec, arXiv 2607.12707, 2026): imec's A2 target CPP 36 nm, Lg 10 nm, cell height 42 nm. The 2D baseline gives 0.3–0.4× target Ieff at Rc 42 Ω·µm. Target speed needs Rc ≤10 Ω·µm.

**Planning figure.** The 123 Ω·µm Bi figure is kept as history. The planning figure is now the Sb contact at **42 Ω·µm (best case, gated)** and **209 Ω·µm (average)**. The average is worse than imec's baseline, so it is the figure that must be cleared.

**Effective Ieff against imec's requirement (derived, approximate)**
- At Rc 42 Ω·µm with no doping and one sheet: 0.3–0.4× target (imec baseline).
- With three sheets at the coordinator's assumed ~3×: 0.9–1.2× target, before any series-resistance loss. Three sheets share one contact, so the series loss grows with the stack. The 3× is not derived; a shortfall is possible.
- At Rc 209 Ω·µm (average): not derived here. imec's baseline already falls short at 42, so the average case does not clear target without the doping and stack assumptions above.

**Parasitic penalty at 36 nm CPP.** Parasitic capacitance does not change cell area, so it does not enter the 85× density figure directly. It enters energy and speed. imec's DoE4 total capacitance rises from about 0.05 fF (baseline) to about 0.09 fF (about ×1.8), and parasitic overhead over channel capacitance is about 2–2.5×. This is the penalty to carry into the energy figure, not the density figure.

**Cell height with three sheets.** The 70.4 nm cell (section 4) assumed no stack growth. imec's DoE4 is about 19% taller than its 42 nm target (50 ÷ 42). Applied to 70.4 nm, that gives about 84 nm, and the cell-height step falls from ×1.13 to about ×0.955 (80 ÷ 84).

**Recomputed 85× (with the taller-cell case).** Low end 4.0 × 1.11 × 0.955 = **4.2×**; high end 4.55 × 1.18 × 0.955 = **5.1×**, against 4.5× needed. So the range is no longer clear of 4.5× across its full width. It clears only at the top, and only if the stack stays near 70 nm. Without the taller cell (section 4 numbers), the range stays 5.0–6.0×.

**Status: not closed.** Open to the coordinator: (1) the 3× drive per footprint and the doping benefit need a source; (2) the cell height with three sheets needs a cell-level nm figure; (3) whether the 85× energy figure carries the ×1.8 capacitance penalty.

Tiers are **not** in this number. Monolithic tiers multiply on top as a per-footprint figure (section 5), and are kept separate.

## 5. Coexistence with the 2 monolithic tiers (coordinator ruling, reading B)

Reading B, ruled by the coordinator. Native stacking in Francis's canon is logic-on-logic tiers, separate from the CFET. Each monolithic tier is its own 2D CFET layer pair (n over p). The upper tier is built under the ~525 °C budget (imec top device: Ion 220 µA/µm, SS 72 mV/dec, 10-year NBTI/PBTI at 125 °C). The 2D channel transfer and low-temperature growth help here, because the upper tier's channel is transferred and formed below that limit.

## 6. Key risks (S)

1. **Contact resistance.** The imec list still has it open. Contacts set the on-current for atom-thin channels. Without a low-resistance contact, the density gain is paid back in drive current.
2. **300 mm growth or transfer.** Imec transfers films; no fab has grown 2D films on 300 mm at production throughput. Residue-free transfer is open. Samsung has shown wafer-scale single-crystal MoS2 growth, but the coverage did not give the 300 mm throughput figure.
3. **Doping control.** Controllable doping of MoS2 and WSe2 is open.
4. **Reliability.** No long-term NBTI/PBTI data for 2D nFET/pFET at 125 C.

## 7. What must come true (for S to become G)

- Contact resistance at production-scale contacts on 2D channels, with a number.
- Residue-free transfer or direct growth at 300 mm, at production throughput.
- Controllable doping for both nFET and pFET.
- Reliability data at 125 C (10-year NBTI/PBTI).

## 8. Rulings (coordinator, Dec 15 13:35)

0. Name: "RibbonFET 3" as the brand, "2D CFET" as the descriptor.
1. Sub-10 nm gate kept as a target, labelled S, citing Desai et al., *Science* 2016 (1 nm gate).
2. Reading B for coexistence (section 5).
3. 85× decomposed per footprint (section 4): holds as S at the upper end of the cell-height range, with the 2D CPP term as the key bet. The result is stated as a range (4.0 to 4.55×) against the 4.5× needed.

## 9. Name and status

- **Brand:** "RibbonFET 3", with "2D CFET" as the descriptor (coordinator ruling).
- **Status:** S. Labels stay internal; roster text uses product voice.
- **Key bet:** the 2D-specific CPP shrink (≈1.3×). If atom-thin channels do not hold electrostatics at Lg ≈ 5–10 nm, the 85× falls to about 63–72×.
