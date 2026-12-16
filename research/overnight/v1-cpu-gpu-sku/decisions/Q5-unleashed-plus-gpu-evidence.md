# TOP-10 #5 · Who gets Unleashed and the Elementalist GPU together? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: overview suffix legend and AFFINITY block, `scripts/eventide-sku-model.js` (SUFFIX_TABLE and its comment, TIER_TABLE `gpuLow/gpuHigh`), SKU pages. Related: Q30, Q49, M15, PW-1, and brief Q2 (dock contexts).

## 1. The short version

Below Xeon, **no SKU has both**. Core Ultra parts with an Elementalist tile (U3/U5/U7/U9 HX) are locked; Core Ultra and Core i parts with Unleashed (the eight HK SKUs, 300 W dock) have no Elementalist tile. Only the four unlocked Xeons (X7-578HK, X7-579HKX, X9-598HK, X9-599HKX) have both. V1's own suffix legend already defines the missing combination: **HKX = "Unlocked mobile with higher end GPU"**. The Core Ultra line simply has no HKX slot.

## 2. What V1 says

**Overview suffix legend (verbatim):** "H Mobile standard TDP · HX Mobile with higher end GPU · HK Unlocked mobile · HKX Unlocked mobile with higher end GPU".

**SKU model comment (verbatim):** "Only unlocked (K) SKUs can reach Unleashed AFFINITY, where V8 HyperBOOST and the top Elementalist tile count actually engage." (The same comment calls the flagship "175W Performance on-adapter"; the X9 SKU page says 176 W, see DK-2.)

**How the model assigns GPU tiles:** each tier has `gpuLow` and `gpuHigh`. H/HK get `gpuLow`, HX/HKX get `gpuHigh`.

| Tier | gpuLow (H, HK) | gpuHigh (HX, HKX) | Suffix slots that exist |
|---|---|---|---|
| U3/U5/U7/U9 | 0 | 1 | U, H, HX, HK |
| X7 | 1 | 2 | HX, HK, HKX |
| X9 | 2 | 4 | HX, HK, HKX |

So a Core Ultra HK lands on `gpuLow = 0`: unlocked, dock-capable, no Elementalist. A Core Ultra HKX would land on `gpuHigh = 1` with Unleashed: it is one slot the code pattern doesn't use.

**The 12 Unleashed SKUs:**

| Dock watts | SKUs | Elementalist tiles |
|---|---|---|
| 300 W | I3/I5/I7/I9-x5HK, U3/U5/U7/U9-x6HK | 0 |
| 750 W | X7-578HK | 1 |
| 1,100 W | X7-579HKX | 2 |
| 1,300 W | X9-598HK | 2 |
| 2,000 W | X9-599HKX | 4 |

**Example pair (same tier):** U9-595HX: E1080 ×1, "Overclocking: No — locked multiplier", Max Turbo 53 W, thermal "OEM-specified". U9-596HK: Druid D390 only, "Overclocking: Yes — UHP, DP, SPE; per-tile granular multiplier unlock", Max Turbo 43 W, thermal "Unleashed dock (liquid-assisted) or OEM cooler".

**V8 on locked parts:** both U9s list a V8 HyperBOOST clock "Unleashed AFFINITY™ only", but only the HK can reach Unleashed (see TOP-10 #8).

## 3. Readings V1 supports

1. **The gap is a missing slot, not a rule** (Backed with a reading). The legend defines HKX for any mobile line; the model's `gpuHigh` would give a U9 HKX one E1080 tile. Nothing in V1 says Core Ultra must not have it.
2. **Unleashed is for the CPU on I/U, and for CPU+GPU on X** (Backed). The 300 W dock on GPU-less HK parts is sized for V8 and all-core CPU work; the 750–2,000 W docks scale with E1080 tile count. The model comment ties "the top Elementalist tile count" to Unleashed.
3. **Unleashed as an any-K feature** (Extend). Overclocking rows ("per-tile granular multiplier unlock") read like a general K feature, which is how Intel's real K parts work.

## 4. Points that need a call

- **Add a Core Ultra HKX?** E.g. U9-597HKX (and U7/U5/U3 versions): one E1080 tile, unlocked, dock figure somewhere between the U HK 300 W and the X7-578HK 750 W. It would be the halo gaming laptop below Xeon.
- **Is Unleashed tied to the GPU, to V8, or to K?** Today: any K part gets a dock figure; GPU tiles only scale it on X.
- **One dock or many?** 300 / 750 / 1,100 / 1,300 / 2,000 W ratings imply different docks (or one dock that the chip caps). Pairs with brief Q2.
- **HK on X carries an Elementalist tile, HK on U does not.** Same suffix, different GPU outcome, because `gpuLow` differs by line.

## 5. Ways to settle it (options, not a ruling)

| Option | What it means |
|---|---|
| **A. Add Core Ultra HKX** | New U-line slot (4 SKUs, or U7/U9 only): E1080 + Unleashed. Fills the legend's definition; adds a halo laptop. |
| **B. Keep as is, explain** | State that below Xeon, the GPU and Unleashed are separate choices ("HX for graphics, HK for CPU"). Zero new SKUs. |
| **C. Unlock the HX GPU parts** | U HX parts become dock-capable too (no new codes); blurs the HX/HK split. |
| **D. Tie Unleashed to the dock product** | Unleashed = any part docked on a rated dock; K only governs overclocking. Dock rating set by the dock, capped per chip. |

## 6. Related

- decisions/Q2 (contexts and dock watts), power/tdp-vs-chassis.md (TS-1 HK vs HX order), INCONSISTENCIES.md M15, PW-1, DK-2.
