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

- **Cell density:** about 2× from CFET (n and p stacked in one footprint). This is the coordinator's figure and is labelled S. The imec roadmap already has CFET at A7 (2033) with cell height 80 nm; the 04A number is a target, not a published one.
- **Electrostatics:** 2D channels hold their gate control at very short lengths, where silicon fins and nanosheets lose it. The 2D result is 28–30 nm today.
- **Leakage:** a thin channel with a high-band-gap material lowers off-state current. Imec reports on/off above 1e5. Leakage numbers at 04A are not published.

**Correction for the coordinator:** the brief says "gate length below 10 nm". The precedent does not reach that (30 nm today). The page should say "scaling below the silicon limit, target 10 nm class, S", not state the sub-10 nm gate as shown.

## 4. How it backs 85x

The 85x figure is the logic scaling factor in `fp.py` (vs 22 nm), and it is not a sum of parts. CFET's 2× density is one input to that factor. The 2D channel supports the lower operating voltage and leakage that the energy factor (0.08 per op) depends on. Before the page quotes 85x as "backed by CFET", the coordinator must decide whether the 85x decomposition is in scope. This doc does not split the 85x.

## 5. Coexistence with the 2 monolithic tiers (coordinator ruling Q4)

This needs a ruling. CFET already stacks n over p inside one logic die. The "2 monolithic tiers" ruling stacks logic tiers in one die. Two readings:

- **A.** The two monolithic tiers are the CFET n and p device layers. Then the 2 tiers and the CFET are one structure. (Pick, for simplicity.)
- **B.** CFET is the lower pair, and a second monolithic logic tier sits above it. That is 4 device layers, and the thermal budget for the upper tier must stay under the imec top-device limit (below 525 C, Ion 220 uA/um, SS 72 mV/dec).

Thermal note: a 2D channel made after the CFET lower layer must be formed below that limit. The imec transfer flow does this, because the channel is transferred and not grown.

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

## 8. Open for the coordinator

- Name: "RibbonFET 3 / 2D CFET" is the proposal.
- Ruling on Q4 reading (A or B above).
- Whether the 85x decomposition is in scope for the page.
