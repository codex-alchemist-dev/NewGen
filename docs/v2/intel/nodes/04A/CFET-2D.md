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

Francis approved three changes together on a card: Sb(01-12) contacts, three stacked 2D sheets per device, and heavy contact doping. Logged post-lock in DECISIONS-LOG.md and FRANCIS-DECISIONS.md. Coordinator review of the numbers below is pending.

**Contact resistance (planning figure)**
- Li et al., *Nature* 613, 274 (2023), Sb(01-12) on monolayer MoS2: lowest measured Rc **42 Ω·µm**, at channel density about 3×10¹³ cm⁻² (quantum limit 29.6 Ω·µm at that density). **Average reported: 209 Ω·µm.** The paper's ab initio work says the low value needs back-gate-induced doping of the contact region.
- Planning figure: the **209 Ω·µm average**, undoped, as the honest baseline. The Bi figure (123 Ω·µm) stays as history.
- Route to ~50 Ω·µm (NewGen, inferred, not demonstrated): an electrostatic contact gate under each contact, fed from the backside power network. With EOT 0.6 nm, C ≈ 5.8 µF/cm² and n = CV/q ≈ 3.6×10¹³ cm⁻² per volt, so about 0.8–1 V gives the 3×10¹³ of the Li et al. low value. The Li et al. back-gate used 10 V (their ab initio case), so 1 V is an extrapolation.
- Doping precedent: chloride doping of MoS2 reaches a record **0.5 kΩ·µm** (Yang et al., arXiv 1406.4492, 2014). That is ten times worse than the 50 Ω·µm planning figure. Doping alone does not reach ≤10 Ω·µm on this precedent.
- The ~50 Ω·µm planning figure with the contact gate is the coordinator's estimate. No measured gated-contact Rc was found.

**Drive with three sheets**
- TSMC IEDM 2022 (paper 34.5): monolayer MoS2 GAA nanosheet nFET, 40 nm Lg, about **410 µA/µm at 1 V**. Single sheet. Stacking was not demonstrated.
- The ×2.5 per footprint for three sheets is an assumption. It allows for shared-contact series loss. No stacked-2D precedent was read.
- Derived Ieff: imec baseline 0.3–0.4× target at Rc 42 Ω·µm (arXiv 2607.12707). At ×2.5: **0.75–1.0× target** at Rc 42. At Rc 50 the baseline sits lower, and the contact gate is needed to hold the 0.75–1.0 range.

**Parasitic capacitance (energy, not density)**
- Cell area does not change with capacitance, so the penalty sits in energy and speed. imec DoE4 total capacitance rises from about 0.05 fF to about 0.09 fF (×1.8), with parasitic overhead 2–2.5× channel capacitance. The energy line carries the ×1.8.

**Cell height with three sheets**
- Sheets stack in z, not in the cell's track height, so the 70.4 nm cell (section 4) stands. The cell is about 1.41× imec's 50 nm DoE4 cell, so it is conservative against that DoE.

**85× density figure: 5.0–6.0× beyond N2 (recorded), unchanged.** The density figure is geometry and is unaffected by the contact, stack or capacitance terms.

**Closed as derived (coordinator, Dec 16):**
1. Ieff: 0.75–1.0× target from the three-sheet stack, with the contact gate closing the remainder.
2. Energy: carries the ×1.8 capacitance overhead.

**Internal record:** the ×2.5 stack and the 0.8–1 V contact gate are extrapolations, not demonstrations. The TSMC precedent is single-sheet. The Li et al. back-gate used 10 V. These stay in this internal doc and not on any page.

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
