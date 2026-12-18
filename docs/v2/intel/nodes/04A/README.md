**LOCKED — Dec 16 2026 20:48 PH (Francis). Any change needs Francis's explicit go-ahead.**

# Intel 04A process node: V2 research round 1

Status: research draft for the coordinator and Francis. No V1 page was edited. Every number marked **est.** is my estimate and needs checking. Physics claims go through the coordinator before they are relayed.

## 0. Where 04A is used today (V1 pages, read from `main`)

- **Eventide Compute Tile (UHP / DP / SPE cores)**: "Intel 04A · 0.4nm-class GAA", GaN-Si gate claim with "3x thermal conductivity", "voltage floor 0.35 V", PowerVia 2.0.
- **Elementalist E1080 (Xe5 GPU tiles)**: 04A + FOveros 2.0, 512-shader cores, Kache Kore (4 GB bLLC) on 04A.
- **X9 floorplan model** (`docs/v2/intel/eventide/packaging/floorplan-x9/fp.py`, `tiles_x9.json` → `nodes`): 04A = **85x logic, 12.3x SRAM, 0.08 energy/op** vs 22 nm.

There is no standalone 04A page on `main`. The node is described only through the tiles above.

## 1. Claims on the V1 pages that should not stay as written

| V1 claim | Problem | Proposed V2 wording |
|---|---|---|
| "GaN-Si gate material with 3x thermal conductivity" | No GaN or GaN-Si gate stack is in production. Gate stacks are high-k dielectric plus metal gate (HfO2 / TiN / W class). GaN's bulk thermal conductivity (~130 W/m·K) is below silicon's (~150 W/m·K), so "3x" is not a material property. | Remove. Replace with a real thermal lever (see G2: backside diamond spreader), marked speculative. |
| "0.4nm-class" | Angstrom naming is a marketing label. imec's roadmap ends at A3 (0.3 nm class) in 2038. Nothing public reaches 0.4 nm. | Keep as NewGen's name for the node, with a note that it sits beyond the published roadmap. |
| "Voltage floor 0.35 V" | SRAM minimum voltage (Vmin) usually sets the floor, not logic. This number needs an SRAM Vmin argument, which the page does not give. | Superseded by the 0.25 V floor (Francis, Dec 16), tied to the SRAM strategy in G3. |
| PowerVia 2.0 | Intel's backside power is PowerVia. It shipped on 18A (Panther Lake, 2026). "2.0" is a NewGen name. | Keep as NewGen's name, with the grounded precedent stated. |

## 2. Grounded precedent (checked this round)

**Intel**
- 18A is the first Intel node with RibbonFET (GAA) and PowerVia. Versus Intel 3 (same Arm sub-block): +25% performance at iso-voltage, −36% power at iso-frequency, 0.72x area. High-performance cell height 240→180 CH, high-density 210→160 CH. Source: Intel 18A details (Tom's Hardware).
- 14A is the next node and uses High-NA EUV. Intel's stated timing is risk production in 2027 (ruling, Dec 15).
- 10A (1 nm class): development starts late 2027. Intel has named no technologies for it.

**TSMC**
- N2 is in production. N2 HD SRAM bitcell **0.0175 µm²** (about 38 Mb/mm²). N3/N5 bitcell is 0.021 µm².
- A16 adds Super Power Rail (backside power), "ready for production in 2026". A14 arrives in 2028 with no backside power. A12 adds Super Power Rail to A14 in 2029.

**imec (2026 roadmap, via Tom's Hardware)**

| Node | Year | CPP (nm) | Cell height (nm) | Tracks | Cell area vs N2 (est.) |
|---|---|---|---|---|---|
| N2 (ref.) | 2025-26 | 48 | 132 | 6 | 1.00x |
| A14 | 2028 | 45 | 115 | 5.5 | 1.22x |
| A10 | 2030-31 | 42 | 98 | 5.5 | 1.54x |
| A7 | 2033 | 42 | 80 | 4.5 | 1.89x |
| A5 | 2035-36 | 42 | 64 | 4 | 2.36x |
| A3 | 2038 | 39 | 50 | — | 3.25x |

Cell area is CPP × cell height, computed from the imec numbers. CPP stops scaling at A10. CFET arrives around A7 (~2033), and imec says backside power is needed for CFET. Sequential CFET comes after and bonded CFET after that (A3).

**2D channels**
- imec, ASML and TSMC (VLSI 2026): complementary 2D transistors at **50 nm contacted gate pitch** on a 300 mm wafer. n-channel MoS2, p-channel WSe2 or WS2. On/off above 100,000, 94% of devices switched. Integration is "quasi-CMOS" (films transferred side by side). Unsolved: residue-free wafer transfer, low-resistance contacts, controllable doping, reliability.
- imec places 2D channels around 2041. IRDS puts them as early as 2034 (0.7 nm node).

**SRAM**
- The stall is real. N5/N3 bitcell 0.021 µm², N2 0.0175 µm². That is about 17% smaller in one generation.
- 22 nm SRAM bitcell is **0.092 µm²** (Intel 22 nm HD disclosure). That gives 0.092/0.0175 = **5.3x** SRAM density to N2.

## 3. Checking the fp.py figures

**Logic 85x vs 22 nm.** Intel 22 nm logic is **≈16.5 MTr/mm²** (Intel 22 nm disclosure); N2 ~313 MTr/mm² (TSMC public claim). Ratio ~19x for 22 nm → N2.
- 85x therefore needs about **4.5x more** beyond N2.
- imec's A3 path gives 3.25x cell-area over N2 (2038). If 04A gets a second CFET tier on top of A3 cells (est. up to ~2x more transistors per footprint), the sum is ~6.5x. That is the only published-roadmap route I can find that reaches 85x, and it lands after 2038.
- **Verdict:** plausible only as a late-2030s / 2040s node with two CFET tiers. Speculative. Roadmap-anchored estimate ≈ 19x × 3.25x ≈ **62x** if 04A were only A3-cell plus a single tier.

**SRAM 12.3x vs 22 nm.** This implies bitcell 0.092 / 12.3 = **0.0075 µm²**, which is 0.43x N2's cell. No node shrinks SRAM like this. The N5→N2 step was 17%.
- **Verdict:** not plausible on any roadmap. It needs a new cell architecture (stacked or 2D SRAM) or a different way to count density. Realistic anchored range: **6–8x** (est.).

**Energy 0.08 per op vs 22 nm.** No verified public figure. From the 18A data (−36% power at iso-frequency per generation, est. 0.6–0.7 per step), four nodes from 22 nm give roughly 0.1–0.2 (est.). 0.08 needs the 0.35 V floor. Energy goes as C·V², so 0.35 V vs 0.65 V is 0.29x. **Verdict:** aggressive, but only if the voltage floor holds. Anchored estimate ≈ **0.15** (est.).

## 4. Proposed V2 innovations

Labels: **G** = grounded (precedent exists, risk is only scale or cost). **S** = speculative (no precedent at this scale). Each lists what must come true.

**G1. Density by stacking, not shrinking (SRAM off the node).** Move the Kache Kore and GRF-L4 SRAM onto a hybrid-bonded SRAM tier made on a mature, dense-enough node. Logic stays on 04A.
- Precedent: AMD 3D V-Cache (SRAM die hybrid-bonded onto logic), TSMC SoIC, Intel Foveros Direct.
- Must come true: hybrid-bond pitch and yield at the cache I/O count; thermal path through the bonded SRAM (the SRAM tier is heat-sensitive); cost of an extra tier.
- Effect: 04A stops needing 12.3x SRAM. The Kache tile area becomes a stacked, not 04A, cost.

**G2. Backside diamond heat spreader in the power-delivery stack.** Add a CVD diamond film on the backside, next to the BSPDN, as a lateral spreader. This replaces the GaN-Si claim.
- Precedent: diamond heat spreaders on GaN RF and high-power parts; diamond-on-chip research.
- Must come true: a low-temperature (below ~400 °C, BEOL-safe) diamond deposition or transfer at wafer scale, with thermal conductivity well above silicon's ~150 W/m·K. Not established.
- Effect: lower peak temperature on the compute tile (the Unleashed hotspot is the CPU block, ~111–127 °C in the floorplan model).

**G3. SRAM Vmin attack to hold the 0.25 V floor (Francis, Dec 16; V1 said 0.35 V).** Keep the logic floor by making SRAM work at low voltage: redundancy, assist circuits, and a bit-cell that tolerates low Vmin.
- Precedent: SRAM assist and redundancy are standard in production at sub-0.5 V. Vmin is the known limit.
- Must come true: SRAM Vmin ≤ 0.35 V at the stacked cache size (G1 helps, since smaller arrays per tier have lower Vmin).
- Effect: keeps the energy path toward 0.08–0.15.

**G4. Sequential CFET as the second tier of logic (the only roadmap route to ~85x).** Stack an n-CFET tier on a p-CFET tier, in the A7 to A3 window.
- Precedent: imec A7 (~2033) and imec's CFET DTCO work; Intel and TSMC show CFET papers.
- Must come true: sequential CFET yield, backside power on both tiers, and a contact scheme; the 2033 date slips if any of these slips.
- Effect: the only lever that gets logic density to the 85x range.

**G5. 2D-channel LP island first (not on the 04A high-performance cores).** Put MoS2 / WSe2 channels on the low-power island, where lower leakage matters most and the speed limit does not.
- Precedent: the 50 nm CPP demo (June 2026), IRDS 2034.
- Must come true: wafer-scale transfer, low-resistance contacts, and doping. Unsolved per the source.
- Effect: the LP island moves off 06E to a 2D node later; does not change 04A's cores.

**S1 (dropped for now). Adiabatic logic for the LP island.** Energy recovery could cut energy/op further, but it is slow and has no product precedent at this scale. Recorded here, not proposed.

## 5. Downstream impacts (if 04A numbers change)

Current X9 values (fp.py, `tiles_x9.json`): Elementalist 300 mm² × 4; Kache Kore 414 mm² (4 GB, 1 tile); Compute tile 43 mm² × 4 (24 MB L3); 0.08 energy/op. Total ~3,290 mm².

| Change | Effect on X9 | Notes |
|---|---|---|
| SRAM 12.3x → 7x (anchored) | Kache Kore 414 → ~727 mm² (+~313 mm²); GRF-L4 under each GPU grows too | Area scales as 1/SRAM shrink. Largest downside. |
| SRAM 12.3x → 5.3x (N2 density, no 04A SRAM gain) | Kache Kore ~961 mm² if kept on 04A | This is why G1 matters: moving SRAM off 04A keeps Kache near its current size. |
| Logic 85x → 62x (anchored) | Logic area × 1.37: Compute tile 43 → ~59 mm² (+~64 mm² across 4); Elementalist 300 → ~411 mm² (upper bound, not all logic) | Re-pack all candidate layouts A–G. |
| Energy 0.08 → 0.15 (anchored) | Logic dynamic power ×~1.9 at equal throughput | Re-run HotSpot in gaming, CPU and Unleashed. The 2,000 W budget does not hold at the same clocks. |
| G2 diamond spreader | Lower peak in CPU block | Re-run thermal only if G2 is kept. |

The floorplan model's ZAM, fabric and 06E LP island numbers do not depend on 04A, except the 14A-E memory controller is on a different node.

## 6. Questions for Francis (see the decision card)

1. Which 04A baseline is the headline: the V1 numbers (85x / 12.3x / 0.08) as the headline, or the roadmap-anchored numbers (≈62x logic, ≈7x SRAM, ≈0.15 energy) with the V1 numbers as the moonshot?
2. Is moving SRAM to a stacked tier (G1) acceptable for 04A, given it changes the Kache Kore tile?
3. Replace the "GaN-Si / 3x thermal conductivity" claim with the backside diamond spreader (G2, speculative), or drop the thermal claim?

## 7. Open items

- Resolved (Dec 15): Intel 14A risk production 2027; 22 nm density and SRAM figures cite Intel's own 22 nm disclosures.
- Still open: every remaining "est." number. Stacking: see STACKING.md section 7. Spreader calc: RULINGS-AND-SPREADER.md.
