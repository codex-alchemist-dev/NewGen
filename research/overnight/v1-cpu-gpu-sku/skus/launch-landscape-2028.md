# What V1 Eventide meets at launch (2028 landscape)

This is research only, not V2, and gives numbers and dates only. Real roadmaps were web-checked on Dec 16 2026 (R35). Leaks are marked as leaks.

The SKU pages print "Launch Date Q2 2028" or "Q4 2028" (generator: Q(1 + n mod 4) 2028; tiers are 3/5/7/9, so only Q2 and Q4 occur, see LD-1) and the code-name line "Eventide · one-off generation, spiritual successor to Lunar Lake + Panther Lake". So the real competition is what ships in 2027–2028, not the 2025 parts most dossiers compare against (RTX 5090, 285K, B390, Snapdragon 8 Elite Gen 5).

## Real 2027–2028 roadmap (R35)

| Vendor | Part | When | What is known | Source |
|---|---|---|---|---|
| Intel (node) | **14A** | Risk production 2027, HVM 2028 | V1 prints "Intel 14A-E" for the ancillary tiles in 2028 | [TechPowerUp](https://www.techpowerup.com/351048/intel-14a-node-goes-into-risk-production-in-2h-2027-volume-production-in-2028), [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-commits-to-14a-mass-production-in-2028-as-its-sales-rise-25-percent-year-over-year) |
| Intel | Nova Lake | Late 2026 / 2027 | 18A (E-cores 18A and/or N2P), bLLC SKUs vs 3D V-Cache, no HT | [Wikipedia](https://en.wikipedia.org/wiki/Nova_Lake_(microprocessor)) |
| Intel | Razer Lake (incl. HX, -AX halo) | 2027 (leak) | Griffin Cove / Coyote Cove P + Arctic Wolf E; -AX with Xe3P iGPU | [Notebookcheck (MLID leak)](https://www.notebookcheck.net/Detailed-Intel-desktop-and-laptop-CPU-roadmap-reveals-resurrection-of-dead-feature-with-2nd-gen-Unified-Cores.1303066.0.html) |
| Intel | **Titan Lake** | 2028 (leak), mobile only | First "Unified Core" (Copper Shark) U/P/PX; Halo variant with large Nvidia iGPU | same |
| Intel | Hammer Lake | after Razer Lake (leak) | 2nd-gen Unified Core; SMT returns | same |
| Intel | Coral Rapids (Xeon) | 2028 | SMT returns (R22) | REAL-WORLD-CHECKS R22 |
| AMD | Zen 6 mobile (Medusa) | CES 2027 | TSMC 2 nm | [Tom's Hardware](https://www.tomshardware.com/uk/pc-components/cpus/amd-mobile-cpu-roadmap-leak-claims-zen-6-arrives-in-2027) |
| AMD | **Zen 7** (EPYC "Florence") | 2028 | "leading-edge process"; no counts disclosed | [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/amd-reveals-cpu-architecture-roadmap-through-2028-following-zen-6-venice-launch-zen-7-florence-to-debut-in-2028-alongside-diversified-product-family-confirms-zen-8-ravenna-in-development) |
| Apple | M7 Pro/Max; **M7 Ultra** | late 2027; 2028 | M7 base ~240 GB/s; M6 has no Pro/Max (Bloomberg via TNW) | [TNW](https://thenextweb.com/news/apple-m7-chips-skips-m6) |
| Nvidia | Rubin Ultra | 2027 | 4 compute chiplets, 1 TB HBM4E | [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-updates-data-center-roadmap-with-rosa-cpu-and-stacked-feynman-gpus-optical-nvlink-groq-lpus-with-nvfp4-and-nvlink-also-on-deck) |
| Nvidia | **Feynman** + Rosa CPU | 2028 | Logic die stacking, custom HBM (>1 TB/package expected), first NVLink with co-packaged optics | same; [Igor'sLAB](https://www.igorslab.de/en/starting-in-2028-nvidia-will-apparently-stack-true-logic-dies-in-feynman-for-the-first-time-turning-25d-into-a-thermal-tightrope-walk/) |

## V1 against that landscape

| V1 choice | 2028 real context | Mark |
|---|---|---|
| 14A-E ancillary tiles in a 2028 product | 14A reaches HVM in 2028 | **Backed**. The timing lines up. |
| 5 distinct CPU core classes with a hardware Thread Director | Intel's own 2028 direction (leak) is the opposite: Titan Lake merges P and E into one Unified Core | **Backed with a reading**. This matches Eventide's stated principle ("scalability through cores", opposite of scheduler simplification). Eventide is a deliberate counter-bet, not a lag. |
| Sunset Cove brings HT back to the P-core class | Coral Rapids (2028) and Hammer Lake (leak) bring SMT back | **Backed** (already F2 / R22). V1 lands with the real return. |
| FOveros 2.0: photonic tile-to-tile data on package | Feynman (2028) is Nvidia's first NVLink with co-packaged optics. That is optics between packages, not between tiles | **Backed, and ahead**. In the same year, V1 puts optics *inside* the package. |
| Stacked tiers (V1: SoRT on Klangkerne, ZAM stacks) | Feynman stacks logic dies for the first time (2028) | **Backed**. Stacking is mainstream in V1's launch year. |
| bLLC Kache Kore (U9 prints 4 GB) | Nova Lake has bLLC SKUs to answer 3D V-Cache (sizes unstated) | **Backed**. Intel's real direction matches. |
| X9 1–2 TB on-package ZAM | Rubin Ultra 1 TB HBM4E (2027); Feynman >1 TB expected (2028) | **Backed**. The capacity class matches a 2028 datacenter GPU, here in a laptop package. |
| "Successor to Lunar Lake + Panther Lake" in a 2028 slot | The real 2028 mobile slot is Titan Lake | Pointer only (**LS-1**). |

## Findings

- **LS-1 (pointer).** The real 2028 Intel mobile slot is Titan Lake (leak), not a Lunar/Panther Lake successor. This is a lineage line only; nothing on the SKU pages conflicts with it.
- **LS-2 (L, method).** Most V1 "×" claims and the dossiers here compare against 2025 parts (RTX 5090, 285K, B390). In V1's own 2028 launch year the comparison class is Feynman, Zen 7 and M7 Ultra. Their public specs are not out yet (no Feynman or Zen 7 numbers disclosed, R35), so today the 2025 anchors are the only checkable ones. The Elementalist V2 work already switched to next-gen (Rubin) comparisons.

## Extend openings

- **E-LS-a.** "Photonic *inside* the package in the year the industry's first co-packaged optics arrive *between* packages" (Feynman CPO NVLink, 2028).
- **E-LS-b.** "Five core classes when everyone else merges to one" (Titan Lake Unified Core, 2028 leak). This frames the HWTD as the reason Eventide can afford more core kinds.

## LD-1 (L, correction + product): two launch waves, set by a formula

- The generator sets `launchQ = "Q" + (1 + (tier.n % 4)) + " 2028"`. Tiers are 3, 5, 7, 9, so n mod 4 is 3, 1, 3, 1: **tiers 5 and 9 launch Q2 2028 (54 SKUs), tiers 3 and 7 launch Q4 2028 (53 SKUs)**. No SKU launches in Q1 or Q3. (This file and two others said "Q1–Q4"; corrected.)
- The pattern splits every family: U9 and U5 ship in Q2, U7 and U3 in Q4; X9 in Q2, X7 in Q4; the same for A, C, I, P.
- Real Intel launches usually bring the 9/7/5 tiers together and fill the 3 tier later (e.g. Core Ultra 200 launches). A 7-tier arriving two quarters after its 9 and 5 siblings has no close real precedent.
- *Reading:* the formula looks like a placeholder for "staggered launch" rather than a planned calendar.
- Question for Francis (Q68): keep the Q2/Q4 split, or set a real launch calendar (e.g. flagships + 7 first, 3-tier and phones later)?
