# 04A transistor: 2D-channel CFET (proposal, label S)

Status: proposal to the coordinator, from Francis's choice (Dec 15 13:34). Not merged until the coordinator OKs it.

## 1. The choice

Stacked n/p CFET with atom-thin channels: MoS2 nFET over WSe2 pFET (WS2 as an alternative pFET). It is the successor to 14A's RibbonFET 2.

**Proposed name:** "RibbonFET 3 / 2D CFET". The word "RibbonFET" continues the Intel line, and "2D CFET" says what changed. The coordinator picks the final name.

## 2. Precedent (what exists today)

| Item | Precedent | What it shows | Gap |
|---|---|---|---|
| Complementary 2D on 300 mm | imec, ASML, TSMC, June 2026 (VLSI 2026). Tom's Hardware: [imec, ASML and TSMC build complementary 2D transistors at 50 nm pitch on a 300 mm wafer](https://www.tomshardware.com/tech-industry/semiconductors/imec-asml-and-tsmc-build-complementary-2d-material-transistors-at-50nm-pitch-on-a-300mm-wafer) | n-MoS2 and p-WSe2/WS2 at 50 nm CPP, one standard 0.33-NA EUV exposure, channel length down to 28 nm, on/off above 1e5, 94% of transistors switching | Residue-free transfer at production throughput, fab-compatible low-resistance contacts, controllable doping, long-term reliability. Quasi-CMOS: films are transferred side by side, not grown in one flow |
| Intel 2D GAA | Intel, IEDM 2024. Tom's Hardware: [Intel 2D transistors at IEDM 2024](https://www.tomshardware.com/pc-components/cpus/intel-looks-beyond-silicon-outlines-breakthroughs-in-atomically-thin-2d-transistors-chip-packaging-and-interconnects-at-iedm-2024) | Molybdenum TMD gate-all-around NMOS and PMOS, 30 nm gate length, NMOS drive about 2× the next-best published result (Intel's claim) | No absolute on-current and no contact resistance published in the coverage |
| CFET demos | Intel, Samsung and TSMC 3D-stacked transistor demos, IEEE Spectrum: [Intel, Samsung, and TSMC demo 3D-stacked transistors](https://spectrum.ieee.org/cfet-intel-samsung-tsmc) | Stacked n over p works in silicon; TSMC reports smaller SRAM cells from CFET | Silicon CFET only; not 2D |

Limits of the precedent, to say on the page: the best 2D result is a 30 nm gate, and the best channel-length result is 28 nm. No sub-10 nm 2D gate has been shown.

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
| Pitch scaling (CPP, M0) and DTCO track reduction | **needed: ≈1.8–2.05×** | Not yet derived; this is the open term |

Product check: 2.0 × (1.10 to 1.25) = 2.2 to 2.5×. To reach 4.5× the pitch and DTCO term must supply 4.5 / (2.2 to 2.5) = **≈1.8 to 2.05×**. That term is the least supported one: the imec roadmap goes from N2 to A3 in 3.25× total cell area (2038), so ~2× from pitch and DTCO after N2 is more than the published roadmap shows. **Shortfall to report:** if pitch and DTCO deliver only the roadmap's ~1.5×, the per-footprint total is about 3.3–3.8× beyond N2, i.e. about 63–72× vs 22 nm instead of 85×.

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

1. Sub-10 nm gate kept as a target, labelled S, citing Desai et al., *Science* 2016 (1 nm gate).
2. Reading B for coexistence (section 5).
3. 85× decomposed per footprint (section 4); the shortfall is reported, not hidden.

## 9. Open (for the coordinator)

- Name: "RibbonFET 3 / 2D CFET" is the proposal.
- Ruling on Q4 reading (A or B above).
- Whether the 85x decomposition is in scope for the page.
