# 04A named technology roster (page content, draft)

Status: draft for coordinator review, label S where noted. Merges three sources: V1 04A named tech (Intel/Eventide/index.html, "Intel 04A Half-Nanometer Performance Node" section and the Kache Kore and V8 HyperBOOST sections), the round-2 surpass list (ROUND2-LEDGER-SURPASS-QUESTIONS.md section 2), and the 14A-E parity map (section 6). Rulings from Dec 15 are applied: keep both names for 04A; GaNSi as the composite; 2 monolithic tiers (reading B); "10 GHz effective" as throughput; Kache tiers = SRAM + IGZO gain-cell; sub-10 nm gate as a labelled target.

Tags: **G** = precedent exists; **S** = speculative. "V1" marks a V1 named technology kept on 04A.

| # | Name (Intel-style) | What it does on 04A | Precedent | Numbers | Tag | Source |
|---|---|---|---|---|---|---|
| 1 | 0.4nm-class GaNSi gate (GaNSi gate material) | Gate and substrate material; thermal spreading | GaN-on-diamond and GaN devices (precedent for the material family) | Thermal conductivity 3× Si (V1); composite; peak 850 W/m·K (V1, S) | G (family) / S (composite) | V1 + ruling Q2 |
| 2 | 4-stack nanosheet GAA | Four stacked nanosheets, fully gated | RibbonFET 2 on 14A; RibbonFET 1 on 18A | V1: 4-stack | G | V1 + parity 3 |
| 3 | RibbonFET 3 / 2D CFET | Stacked n over p, MoS₂ nFET over WSe₂ pFET, atom-thin channels | Intel 2D GAA (IEDM 2024, 30 nm gate); imec/ASML/TSMC 2D complementary (June 2026, 28 nm channel, on/off > 1e5, 94% yield); silicon CFET demos (Intel, Samsung, TSMC) | About 2× cell density from CFET (S); sub-10 nm gate as target (Desai 2016, 1 nm gate); 2D CPP shrink ≈1.3× | S | Francis choice; CFET-2D.md |
| 4 | Native monolithic 2-tier logic | Second logic tier built on the first under the thermal budget | imec/Soitec top device below 525 °C (Ion 220 µA/µm, SS 72 mV/dec, 10-yr NBTI/PBTI at 125 °C) | Up to 2× devices per footprint | G (device) / S (04A integration) | Surpass 1; ruling Q4 reading B |
| 5 | 2D channels on the LP island | Lower-leakage channels on the 06E LP island first | Imec complementary MoS₂/WSe₂ (2026) | Leakage numbers not published | S | Surpass 7 |
| 6 | Sub-threshold Vt control ±2 mV, 0.35 V minimum | Near-threshold operation at 0.35 V | NTV research; SRAM assist in production | 0.29× energy from 0.65 V to 0.35 V (V², S) | G (research) / S (04A Vmin) | V1 + surpass 11 |
| 7 | PowerVia 2.0 backside PDN | Power delivered from the backside, freeing front routing | Intel PowerVia on 18A; TSMC A16 Super Power Rail (2026) | 18A worst-case droop about 10× lower (Intel brief) | G (PowerVia) / S (2.0) | V1 + surpass 3 |
| 8 | PowerDirect 2 | Backside power to source and drain | PowerDirect on 14A | Lower droop; cell height gain (part of 1.1–1.25×) | G (power) | Parity 1 |
| 9 | Backside signal | Signal routing on the backside | Research only | Cell-height gain 1.1–1.25× (S) | S | Surpass 3 |
| 10 | Ruthenium local interconnect | Ru at M0 and local wiring | Imec Ru lines at 16 nm pitch, 656 Ω/µm (40% of structures met target) | Lower M0 RC for 2-tier cells | G (demo) / S (volume) | V1 + surpass 4 |
| 11 | MoSi₂ contact | Silicide contact, V1 named | Silicide contacts are established; MoSi₂ specifically is not shown | No number set | S | V1 |
| 12 | Graphene interconnect (intercalated) | Next interconnect metal after Ru, for narrow lines | Research only | No number set | S | Francis's brief ("Ru/graphene") |
| 13 | High-NA EUV (EXE:5200B) | Single-exposure patterning at tight pitch | EXE:5200B installed for 14A (Dec 2025) | Basis for 2-tier cell patterning | G | Surpass 5 + parity 2 |
| 14 | Hyper-NA EUV | Next scanner generation for the 04A pitch | No product | Tighter pitch | S | Parity 2 |
| 15 | Omni MIM 2 (next-gen MIM) | Higher-density decap for stacked tiers | Omni MIM on 18A (397 fF/µm²) | Target above 397 fF/µm² (no number set) | G (18A) / S (04A target) | Parity 5 |
| 16 | ASSI 2.0 hybrid bond at 0.4 µm | Die-to-die bond for same-size dies | Foveros Direct (9 µm, Clearwater Forest); CEA-Leti 1 µm die-to-wafer; imec/EVG 200 nm W2W (research) | 0.4 µm = about 6.25× the connections of 1 µm (S) | G (1 µm) / S (0.4 µm) | V1 + ruling Q5 |
| 17 | Stacked SRAM on a 06E base | SRAM on mature 06E base, hybrid-bonded under 04A logic | AMD 3D V-Cache, TSMC SoIC, Foveros Direct | 04A stops carrying SRAM (avoids 8–12× over N2) | G | Surpass 9 + round 8 |
| 18 | Kache Kore SRAM + IGZO gain-cell tiers | One SRAM hot tier, then IGZO 2T0C gain-cell tiers in BEOL, retention of seconds, hot-line promotion | imec IGZO 2T0C; Kioxia OCTRAM | About 3–4× all-SRAM capacity (target) | G (IGZO) / S (Kache target) | Francis Q3 ruling |
| 19 | Bonded diamond spreader | Diamond wafer bonded to the device layer | CVD poly-diamond (1,500–2,000 W/m·K); GaN-on-diamond bonding | 3× Si (450) grounded route; 850 S (boundary resistance) | G (3× Si route) / S (850) | Surpass 8 + ruling |
| 20 | Microfluidic cooling inside logic tiers | Removes the stacked-tier heat cap | In-chip microfluidics shown in logic dies (Microsoft 2025) | No number set | S | Surpass 13 |
| 21 | Turbo Cells 2 + V8 HyperBOOST | Peak frequency inside thermal budget, octet bursts | 14A Turbo Cells (Intel headline; article body not yet read) | V1: 6.0 GHz max turbo, 10 GHz burst (throughput), ~8–40 ms | S (verify source) | V1 + parity 4 |
| 22 | Solar Eclipse 6.5 GHz clock route | Max-turbo route on the UHP core: backside power, 2-tier short wires, top-bin parts | Backside power precedent (row 7) | 6.5 GHz max turbo (ruling) | S | Francis ruling (13:20) |
| 23 | 04A-P (same-rule derivative) | Derivative on the same rules so IP reuses without redesign | 18A-P design-rule compatible with 18A (Intel VLSI 2026) | Derivative risk production about 2 years after 04A (cadence, S) | G (18A-P) / S (04A-P) | Parity 6 + 11 |
| 24 | 04A-E (extended yield variant) | Yield variant for ancillary tiles | 14A-E (Kelleher, SPIE 2024) | +5% over 04A (target) | G (14A-E) / S (04A-E) | Parity 12 |
| 25 | Analog and PHY kept on 14A-E / 06E | Digital only on 04A; analog and PHY stay on mature nodes | Siemens EDA; SemiEngineering | Keeps 04A area for logic | G | Parity 8 |

## Coverage check

- Required by the coordinator: RibbonFET 3 (2D CFET) = row 3; native monolithic tiers = row 4; PowerDirect successor + backside signal = rows 8 and 9; Ru/graphene interconnect = rows 10 and 12; Hyper/High-NA = rows 13 and 14; bonded diamond spreader = row 19; Kache SRAM + IGZO tiers = row 18; next-gen MIM = row 15.
- V1 named technologies on 04A: GaNSi (1), 4-stack nanosheet (2), PowerVia 2.0 (7), ASSI 2.0 (16), Ruthenium and MoSi₂ (10, 11), Kache Kore (18), V8 HyperBOOST (21). Nothing from V1 is dropped; the V1 "sub-0.5nm gate" wording is not a technology and is reworded (ledger row 7).
- Superseded: the gain-cell eDRAM 2–3× estimate (surpass 10) is replaced by row 18 (IGZO tiers, 3–4×).

## Questions (naming and framing only)

1. **Name of the 2D transistor on the page:** "RibbonFET 3" as the brand with "2D CFET" as the descriptor (ruled). Confirm that it is used on the page in both places.
2. **Two "PowerVia" names:** V1 says "PowerVia 2.0" and the parity map says "PowerDirect 2". Pick one name for the backside power of 04A. My suggestion: PowerDirect 2 for the S/D route, PowerVia 2.0 as its V1 name, if the page needs both.
3. **Kache product name:** keep "Kache Kore" as the product, with the SRAM + IGZO tiers as its technology (row 18), or rename the tech to a separate name.
