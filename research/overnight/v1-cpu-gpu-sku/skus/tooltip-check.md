# SKU-page tooltip check (Dec 16, research only, not V2)

The SKU pages attach 16 shared tooltip texts (the "?" help bubbles) to rows by keyword. This pass lists every tooltip-to-row pairing across all 107 SKUs (from the generator's row keys) and flags where a tooltip describes something the row, or the SKU, doesn't have. Numbers only; severity L unless noted.

## Findings

- **TT-1 (L): Generic tooltips sit on rows that say "Not present".** All 107 SKUs carry the Kache Kore, SoRT, BionzXR, DirectStorage and Wi-Fi tooltips even where the row value says the block is absent. Examples: Atom "Kache Kore™ L4 / bLLC: Not present" still explains Kache as "A large shared L4 / bLLC cache pool…"; Core i500 F "WiFi: Not present (Killer S1 tile disabled)" still gets the Killer S1 tooltip.
- **TT-2 (L): Tooltip mismatched to its row's subject.**

  | Row | Tooltip it gets | SKUs |
  |---|---|---|
  | Lithography (Efficiency — LP Island) | BionzXR ("industry's first shipping AV2 hardware encoder") | 107 |
  | Lithography (Ancillary) | 2D Kanvas Renderer | 107 |
  | HDR Support | BionzXR | 107 (incl. i500 and Atom 500, which have no BionzXR, see NC-7) |
  | Primary Memory Type (Atom, Atom Ultra) | Kache Kore ("A large shared L4 / bLLC cache pool") | 49, where Kache is "Not present" |
  | Primary Memory Type (Core i500) | ZAM ("Z-Angle Memory — Intel's on-package…") | 20, where the value is "no ZAM on this line" |
  | L3 (LP Island, shared) | Kache Kore | 38 |
  | Coordination (LPNPU row) | XMX5 ("matrix/AI acceleration units embedded in each Elementalist GPU tile") | 38, incl. Core 500 with no Elementalist |
  | Function (LPNPU row) | Thread Director tile | 87 |
- **TT-3 (L): Wi-Fi tooltip says "5G cellular" on every SKU.** "Intel × OPPO's Killer SignalBoost S1 wireless tile — Wi-Fi 7, Bluetooth 6.2 and 5G cellular with SONAR presence sensing" appears on all 107, including the 20 Core i500 parts whose Cellular row says "Not present". (CN-1/CN-2 cover Wi-Fi 7 and BT 6.2.)
- **TT-4 (L): DirectStorage tooltip names ZAM on every SKU.** "a staged data path from DDR6 through ZAM to the Kache Kore bLLC" on all 107. The row values are correct per family (Core i500: "NVMe → DDR6 → Kache Kore™ bLLC"; Atom: "UFS 5.0 → LPDDR6X … no Kache Kore staging tier"), so only the tooltip is generic.
- **TT-5 (names): three names for the SoRT-on-Klangkerne bond.** The tooltip says "via Foveros 2.0", the "Bond to Klangkerne" row says "Foveros 2.0 hybrid bond · 0.4µm pitch", and the SKU capability card calls it "ASSI 2.0 — Advanced Stacked Silicon Interconnect — the 0.4µm-pitch hybrid bond used to stack SoRT on Klangkerne". A 0.4 µm hybrid bond is a copper bond, distinct from the photonic FOveros 2.0 fabric, so this may be a separate interconnect V1 names ASSI 2.0. Which name stands is Francis's call (NC-6).
- **TT-6 (M, product): SoRT cluster ladder.** SKU rows give Core 500 laptops ×1 SoRT cluster, but Atom/Atom Ultra phones, Core i500 and Core Ultra ×2, and Xeon ×4. A phone has twice the audio ray-tracing clusters of a Core 500 laptop. The rows say "feature-uniform across tiers, ray budget quantity-scaled".
- **TT-7 (Backed): Thread Director tooltip matches V1.** "sub-100ns core/GPU/NPU placement decisions" agrees with the Thread Director page's <100 ns.

## Readings

- TT-1..TT-4 are one generator pattern: tooltips are keyed by row-name keywords, not by family. A per-family tooltip (or no tooltip on "Not present" rows) fixes all four. These are page-copy items, listed for completeness only.
- TT-6 is the one product question: should the SoRT count follow the family's audio ambition (phones ×2 for spatial audio) or the package class (laptop ≥ phone)?

Related: NC-6, NC-7, CN-1, CN-2; decisions/Q4 (i500), decisions/Q9 (Wi-Fi).
