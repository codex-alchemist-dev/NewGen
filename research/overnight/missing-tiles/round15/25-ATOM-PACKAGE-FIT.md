# Round 15: Atom 12 × 10 mm package fit check

This is research only, not V2. Nothing here is decided, and every layout choice is Francis's. The numbers are in `atom_fit.py` and `atom_fit.out`. This check closes the open item left by round 8 (CAM1) and round 9 (radios).

## What V1 states
- **Package.** "Package Size 12mm × 10mm", FCBGA, non-socketed. This is on every Atom and Atom Ultra SKU page.
- **Tile count.** "Total Tiles on Package": 13 on A3-533U and 14 on P9-599HF. The 14A-E tiles are listed as "MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA".
- **Stated die areas.** Only two: Klangkerne at 18 mm², and SoRT at 7.2 mm², which is hybrid-bonded on Klangkerne.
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

  The 06E/04A logic (~43 mm²) sits on top. The footprint is ~56 mm², or 63 % of usable, which leaves ~33 mm² beside it for LPDDR6X, or the memory can go on top in a PoP-like arrangement. This keeps the node rule untouched. Its cost is more bond layers (yield; see MF3 in round 13: 97 % bond yield per interface would compound) and longer vertical power paths.
- **(b) An Atom-only re-node.** The digital part of the 14A-E tiles (assumed ~60 %) moves to 06E, at 4.3× logic density. Total silicon becomes ~107 mm², a 120 % planar fill, or ~60 % with a 2-level stack. The cost is that the same tile would sit on different nodes in different families, and it bends the node rule ("14A-E = analog/RF/PHY + unimportant non-scaling tiles"), so it needs Francis.
- **Not recommended: shrinking Klangkerne or dropping tiles.** Klangkerne's 18 mm² is a V1 stated figure, and the tile list is V1.

## What would have to come true
- The X9-derived small-tile areas, mostly the 14A-E ones (PSM 19.5, compact I/O ~17.5, compact Killer S1 ~16.7, Display ~12.2), are within ~±30 % at Atom scale. If they were ~40 % smaller, a 2-level stack would fit without a third tier.
- FOveros 2.0 hybrid bonding stays the photonic tile-to-tile fabric in a stack. V1 already bonds SoRT onto Klangkerne through FOveros 2.0, so a vertical tile-to-tile bond on Atom has a V1 precedent.

## Question for Francis
Is the Atom package a stacked build? The options are (a) 3-level with nodes kept, (b) an Atom-only re-node of 14A-E digital logic to 06E, or another choice of his.
