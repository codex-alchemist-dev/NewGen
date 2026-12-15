# Round 15: package fit checks (Atom 12 × 10 mm, Core i500 and Core Ultra 35 × 30 mm)

This is research only, not V2. Nothing here is decided, and every layout choice is Francis's. The numbers are in `atom_fit.py` and `atom_fit.out`. This check closes the open item left by round 8 (CAM1) and round 9 (radios).

## What V1 states
- **Package.** "Package Size 12mm × 10mm", FCBGA, non-socketed. This is on every Atom and Atom Ultra SKU page.
- **Tile count.** "Total Tiles on Package": 13 on A3-533U and 14 on P9-599HF. The 14A-E tiles are listed as "MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA".
- **Stated die areas.** Only two: Klangkerne at 18 mm², and SoRT at 7.2 mm², which is hybrid-bonded on Klangkerne. I re-grepped all 51 Atom and Atom Ultra family and SKU pages after the coordinator asked. They state no other tile size. The only "stacked" wording is SoRT on Klangkerne, through "ASSI 2.0 Advanced Stacked Silicon Interconnect — the 0.4µm-pitch hybrid bond used to stack SoRT on Klangkerne". The "Atom stack" wording on the family page means the product line-up, not a die stack.
- **Memory.** V1 says "LPDDR6X is Foveros-stacked directly on the Atom package" (`scripts/eventide-sku-model.js`). It has no Kache Kore and no HNPU.
- **Render boxes.** `assets/tile-sizes.js` sizes every other tile as an "authored estimate", calibrated so that relative sizes read true at X9 scale, including "legible floor" boxes. Summed for the 599HF, those render boxes come to ~430 mm², so they are not physical areas at Atom scale. I did not use them.

## Method
I started from the parts-based X9 tile areas in the floorplan thread's tile-node table (v2-docs, read-only). I scaled each one to the Atom configs in the V1 SKU model:
- LP Island by core mix, keeping 8 MB of L3.
- Druid by Xe4E count.
- MFX by 2 of 6 cores.
- BionzXR by 1 of 8 cores.
- Compact I/O and compact Killer S1 by V1's own compact-box ratios (0.31× and 0.45× area).
- Display at 2 of 6 ports.
- Thread Director at 1 director core, following Francis's HWTD card.

Every one of these scalings is an assumption (S). Usable area is the package minus a 0.5 mm edge ring and 0.15 mm die-to-die keep-out.

## Result

| | P9-599HF (14 tiles) | A3-533U (13 tiles) |
|---|---|---|
| V1 tile set, silicon | **145 mm²** | **130 mm²** |
| Planar usable on 12 × 10 | ~89 mm² | ~89 mm² |
| Planar fill, V1 tiles only | 163 % | 146 % |
| All proposed Atom additions | +9.8 mm² (+6.8 %) | +9.8 mm² (+7.6 %) |
| 14A-E share | 104 mm² | 104 mm² |
| 2-level stack (14A-E base under 06E/04A) | footprint 112 mm², 126 % | footprint 112 mm², 125 % |

1. **The proposed additions are not what decides the fit.** All of them together come to +9.8 mm²:
   - CAM1 camera PHYs
   - B4 UWB, Thread and NFC radios
   - C6 GNSS and NB-NTN
   - C9 Wi-Fi 8 readiness
   - B5 iSIM, C2 PQC and A3 lifecycle monitor in the PSM
   - A2 sensor front-end
   - A9 camera privacy engine
   - AUD2/B6 speaker DSP and haptics
   - ST4/ST5 inline storage crypto
   - test and trace hooks
   - XB6 Wi-Fi audio queue

   Almost all of this lands inside tiles Atom already has, so the tile count does not change.
2. **V1's own Atom tile set needs vertical stacking at these areas.** That is consistent with V1, which already stacks on Atom (LPDDR6X Foveros-stacked, SoRT on Klangkerne), and with Francis's stacking rule: anything can stack across nodes through FOveros 2.0. This is a finding about how the package is built. It is not a flaw in V1, because V1 gives no Atom floorplan.
3. **The 14A-E tiles drive the area.** They are 104 of the 145 mm², because 14A-E is the least dense node (14× vs 60× for 06E logic) and Klangkerne is fixed at 18 mm².
4. **Heat is not the limit on Atom.** At ~8 W over ~100 mm² (S), power density is ~0.08 W/mm², about 70× below the X9 2-tier CPU case (5.6 W/mm²). Stacking costs little thermally here. Power delivery through the stack and the bond yield are the real costs.

## Ways to close it (Francis's call; I recommend (a))
- **(a) A 3-level stack, keeping every node as it is.** The 14A-E tiles are split into two base tiers of ~56 mm² each:
  - Always-on tier: PSM, GNA, Klangkerne + SoRT, Killer S1.
  - Second tier: I/O, Display, MFX, 2DKR.

  The 06E/04A logic (~43 mm²) sits on top. 06E has no native monolithic tiers, so every bond in this stack is a FOveros 2.0 cross-node bond between separate dies, which is allowed. The footprint is ~56 mm², or 63 % of usable, which leaves ~33 mm² beside it for LPDDR6X, or the memory can go on top in a PoP-like arrangement. This keeps the node rule untouched. Its cost is more bond layers (yield; see MF3 in round 13: 97 % bond yield per interface would compound) and longer vertical power paths.
- **(b) An Atom-only re-node.** The digital part of the 14A-E tiles moves to 06E, at 4.3× logic density. I first assumed 60 % of the 14A-E area was digital, but that was too high: 14A-E holds the analog, RF and PHY tiles, and the floorplan's memory controller is ~82 % PHY. At a digital share of 20–40 %, the move saves only 16–32 mm². Silicon becomes 123–139 mm², which is still a 138–156 % planar fill, or 79–102 % in a 2-level stack. **(b) gains little over (a)**, still needs a stack, and bends the node rule.
- **Not recommended: shrinking Klangkerne or dropping tiles.** Klangkerne's 18 mm² is a V1 stated figure, and the tile list is V1.

## What would have to come true
- The X9-derived small-tile areas, mostly the 14A-E ones (PSM 19.5, compact I/O ~17.5, compact Killer S1 ~16.7, Display ~12.2), are within ~±30 % at Atom scale. If they were ~40 % smaller, a 2-level stack would fit without a third tier.
- FOveros 2.0 hybrid bonding stays the photonic tile-to-tile fabric in a stack. V1 already bonds SoRT onto Klangkerne through FOveros 2.0, so a vertical tile-to-tile bond on Atom has a V1 precedent.

## Core i500 and Core Ultra 500 (35 × 30 mm, `core_fit.py`)
These are the same method on V1's 35 × 30 mm package, with tiles as V1's SKU model places them. Core i500 has Kache Kore (1–4 GB), DDR6 and no ZAM, no LP Island and no NPUs. Core Ultra U has a compute tile, an LP Island, HNPU, BionzXR (2–4 cores), Kache Kore (2–4 GB) and ZAM (64–512 GB), and the HX parts add one Elementalist (E580 to E1080). V1 counts 12–13 tiles for i500 and 17–18 for U. The memory controller is not a V1 tile; I add it as area only.

- **Usable area.** 34 × 29 mm inside a 0.5 mm ring, less keep-outs, comes to ~947 mm².
- **Stacking assumptions.**
  - Kache Kore at 553 mm² of 06E silicon per 4 GB (floorplan), as FOveros-stacked 06E dies, in 2 or 4 tiers.
  - Elementalist logic on 2 native 04A tiers, scaled by Xe5 count from E1080's 309 mm².
  - ZAM at one die size (13.84 × 12.0 mm).

| SKU class | Footprint (Kache 2 tiers) | Fill | Kache 4 tiers | Notes |
|---|---|---|---|---|
| i3 (1 GB Kache) | 313 mm² | 33 % | 29 % | lots of room |
| i9 (4 GB Kache) | 535 mm² | 56 % | 42 % | Kache dominates |
| U3 / U3 HX (E580) | 583 / 689 mm² | 62 / 73 % | 54 / 66 % | fits |
| U9 (512 GB, 2 ZAM stacks) | 940 mm² | 99 % | 85 % | tight |
| U9 HX (E1080, 2 ZAM stacks) | 1,096 mm² | **116 %** | **101 %** | does not fit planar |
| U9 HX, 512 GB as ONE taller ZAM stack | 915 mm² | 97 % | **82 %** | fits only with Kache at 4 tiers |
| U9, ONE ZAM stack | 760 mm² | 80 % | 66 % | comfortable |

- **The additions are not the constraint.** All proposed additions (~15 mm² on Core Ultra) move fill by ~1–2 points.
- **Core i500 fits easily.** Even i9 is ≤56 %.
- **The U9 HX (E1080) is where the 35 × 30 mm package gets tight.** It fits at ~82 % only if:
  1. the 512 GB of ZAM is one taller stack, which is Francis's rule: "other products vary capacity by stack height, not die size"; and
  2. Kache Kore's 4 GB uses 4 FOveros-stacked 06E tiers rather than the X9's 2.
- **Planar fill ceiling.** Around 80–85 % is a practical ceiling once routing, the photonic zone and the power-delivery keep-outs are counted (S).

## Questions for Francis
1. Is the Atom package a stacked build? The options are (a) a 3-level stack with nodes kept (recommended), (b) an Atom-only re-node of 14A-E digital logic to 06E (gains little), or another choice of his.
2. For the U9 HX (E1080 in 35 × 30 mm), may Core Ultra carry its ZAM as one taller stack and Kache Kore as 4 stacked 06E tiers? If not, the U9 HX needs a larger package than V1's 35 × 30 mm.
