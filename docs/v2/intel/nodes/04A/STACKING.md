# 04A core feature: stacking (round 1)

Status: research draft. Francis's point (Dec 15): stacking is broader than cache. On 04A, and on anything through FOveros 2.0 (less strong than 04A), any block can be stacked. Compute and GPU compute were meant to be stacked. Numbers marked **est.** are my estimates.

## 1. Three kinds of stacking

| Kind | What stacks | Precedent | Limit |
|---|---|---|---|
| **S1 SRAM tier** | SRAM die over or under logic | AMD 3D V-Cache, TSMC SoIC, Intel Foveros Direct | Bond pitch, cache latency. Grounded. |
| **S2 Die-on-die logic** | Logic die over logic die, hybrid bond | Foveros Direct (9 µm, Clearwater Forest), SoIC (6 µm) | Bond pitch, heat in each tier, power path through the stack. Grounded for logic on a base die; two hot active tiers are not shown. |
| **S3 Monolithic CFET** | n and p transistor tiers in one die | imec CFET, roadmap ~A7 (2033) | Sequential-process yield, backside power on both tiers. Speculative for 04A. |

S3 has no bond pitch, since the tiers are built in one flow. The 85x logic figure in README.md depends on it.

## 2. Bond pitch sets how much crosses a stack

| Bond pitch | Status (2026) | Connections per mm² (est., ideal grid) |
|---|---|---|
| 9 µm | Intel Foveros Direct, Clearwater Forest | ~12,000 |
| 6 µm | TSMC SoIC, production | ~28,000 |
| 4.5 µm | TSMC SoIC target, 2029 | ~49,000 |
| 3 µm | Intel Foveros Direct gen 2, undated | ~110,000 |
| 1 µm | CEA-Leti die-to-wafer, ECTC 2026 (research) | ~1,000,000 |
| 200 nm | imec / EV Group wafer-to-wafer (research) | ~25,000,000 |

Density scales with 1/pitch². 1 µm gives ~36x the connections of 6 µm. A 04A logic-on-logic interface needs **≤1 µm**, which is research-stage.

## 3. Heat is the binding limit

The 2025 arXiv study (arXiv 2508.02284, memory-on-logic) gives three points that apply here:
- Backside power (BSPDN) helps vertical conduction but replaces the logic silicon (~135 W/m·K) with a BSPDN layer (~71 W/m·K). Lateral spreading under the active layer drops.
- With concentrated workloads (5 µm resolution) BSPDN gives a **higher** peak than front-side power. Uniform maps hide this.
- The main heat path is the top heatsink. The tier farther from the lid runs hotter.

Est. consequences:
- Two active logic tiers double W/mm² in a footprint. X9's CPU block is 119 W on 43 mm² (2.8 W/mm²). Stacked, the same footprint carries ~5.6 W/mm², and the lower tier cannot reach the lid. Expect a peak well above today's 111–127 °C without a spreader.
- A backside diamond spreader (G2) becomes required for S2 and S3.
- Put the cooler, low-density tiers (SRAM, cache, I/O) under hot logic. Allow one hot logic tier per footprint until a spreader is proven.

## 4. Proposed 04A stacking rules

- **R1** High-performance 04A cores stack logic-on-logic only through S3 (CFET). GPU compute may use S2 with a spreader and at most one hot tier per footprint.
- **R2** SRAM stacks as S1 tiers: Kache Kore, GRF-L4, and L1/L2 base. This matches Elementalist V2's GRF-L4 plan and the X9 round-8 base die.
- **R3** Interface bond pitch target 1 µm for any S2 link. Research-stage; the page must say so.
- **R4** Every stacked tier states its heat path to the lid and its W/mm².

## 5. Carried to the page

- **Logic 85x** per logic tier (S3 dependent). **SRAM 12.3x** per SRAM tier (S1). **Energy 0.08 per op** per tier. All still speculative and conditional, as in README.md section 3.
- Per-tile layer counts are left to the floorplan stacking study and the Elementalist V2 thread.

## 6. What must come true

1. Sub-µm (at least 1 µm) die-to-wafer hybrid bonding in production, for S2.
2. Sequential CFET yield and backside power on both tiers, for S3.
3. A diamond or equivalent spreader on the backside stack at BEOL-safe temperature (G2).
4. Inter-tier cooling and a thermal model that resolves 5 µm workload hotspots.

## 7. Two levels of stacking on 04A (Francis canon, Dec 15 2026)

Francis's point: 04A has native stacking in its lithography process, and Foveros 2.0 can stack without a set limit, so stacked dies can be stacked again ("stackception"). Two levels follow.

### Level 1: monolithic tiers inside one die (native to the 04A process)
- Several device tiers are built in one wafer flow, with each upper tier formed on the one below. This is sequential 3D, the same family as sequential CFET (S3 above). Native means no bond pitch between tiers. The tiers are as close as the process can build them.
- **Precedent (G):** sequential 3D is published research (imec CFET, the "monolithic 3D" line of work). Production today stacks only memory tiers, not logic tiers.
- **Cap:** the number of tiers the process can build. Each upper tier needs a thermal budget low enough not to damage the tiers below. That cap is set by the upper-tier processing temperature and the alignment accuracy between tiers.
- **Must come true (S):** sequential low-temperature processing for each upper tier (dopant activation and gate formation at a budget the lower tier survives), alignment between tiers at the nanometre scale, and yield of each added tier.

### Level 2: hybrid-bonded die stacks through Foveros 2.0 (no set limit in the packaging)
- Finished 04A dies, each possibly with its own monolithic tiers inside, are stacked by hybrid bond. Foveros 2.0 is treated as having no fixed limit on the number of stacks, per Francis.
- **Precedent (G):** Foveros Direct (9 µm), SoIC (6 µm), AMD 3D V-Cache (one added die). Two or more stacked logic dies is **S**.
- **Practical cap, not the packaging:** heat and power delivery.
  - Each added stack adds W/mm² to the same footprint, and the lower stacks must send their heat through every stack above them, or through the sides. This is the limit that matters (section 3).
  - Each die needs a power path through its back (BSPDN) to reach the one below. Every extra level adds a backside layer that cuts lateral spreading (section 3, the arXiv finding).
- **Must come true (S):** an inter-tier cooling path (diamond interlayer or microchannel, see README G2 and the E-series microfluidics note), and a power network that feeds every level without a voltage drop that the logic cannot take.

### Stackception: a stacked die that is stacked again
- A die with Level 1 tiers inside, stacked on another with Level 1 tiers, is two levels deep. Each level is capped separately: tier count per die (process), stacks per footprint (heat and power).
- **Rule R5 (proposed):** the total W/mm² in any footprint is capped by the heat path to the lid, not by the number of tiers. Each stacked level states its own W/mm² and its heat path.

### Effects for the X9 model (for the floorplan thread)
- The floorplan currently counts one layer per tile. Under this section the logic tile can be N tiers (Level 1) and N dies (Level 2), with footprint set by the cap on heat, not by layer count. The stacking study should report W/mm² per level, not layer count.
- Elementalist's current 3-layer E1080 (logic, base, L3 SRAM) is a Level 2 stack. Level 1 tiers are not yet in its kept decisions.
