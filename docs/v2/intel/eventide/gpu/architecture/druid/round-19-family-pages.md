# Round 19: family facts re-checked against the V1 family pages

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> Corrected in round 20 (round-20-atom-bandwidth.md): at 3 W the Atom frame is memory-bound, not power-bound. With D30 both dies run 8 cores at 21.8–22.1 fps and the render fills the frame (41–44 ms). The 22.7 fps and 14.8/18.5 ms below are superseded.

Ruling (Dec 18): the V1 SKU pages were generated and partly wrong; where they conflict, the **V1 family page wins** (`Intel/Eventide/Family/<family>/index.html` and the family cards on `Intel/Eventide/index.html`). Every family fact used in round 18 and in `DRUID-V2-REPORT-R2.md` was re-checked.

## 1. Confirmed by the family pages (no change)

| Family | Family page says | Druid figures that rest on it |
|---|---|---|
| Atom 500 | "LPDDR6X primary memory — no ZAM, no DDR6"; "No Compute Tile, no Elementalist, and no Kache Kore"; "No HNPU" | LPDDR6X traffic, D29, no Kache RT, no HNPU assist |
| Atom Ultra 500 | Same: LPDDR6X, no Kache Kore, "No HNPU on this line" | Same |
| Core 500 | "No Compute Tile — LP Island only"; "HNPU present in a low-power configuration"; "Z-Angle Memory (ZAM), on-package, fanless"; Arc Druid + 2DKanvas | ZAM allocation, HNPU assist (low-power), fanless envelope |
| Core i500 | "no LP Island, no NPU, no ZAM"; "Arc Druid iGPU only … (F-suffix removes it entirely)"; "Conventional DDR6" | DDR6 traffic cap, no HNPU assist, no Druid on F |
| Core Ultra 500 | "Arc® Druid LP iGPU always present"; "HNPU up to 256 TOPS"; "Z-Angle Memory + optional DDR6" | ZAM allocation, HNPU assist |
| Core Xeon 500 | "Arc® Druid LP iGPU always present"; "HNPU 256 TOPS"; Kache Kore in "Built From" | Same |

## 2. Conflict: the family page wins

| Fact | SKU pages | Family page | Change |
|---|---|---|---|
| Atom vs Atom Ultra Druid size | A9 = D390 and P7/P9 = D390 (same top die) | Atom 500: "Compact LPiGPU (Arc Druid)"; Atom Ultra: "**Bigger Arc Druid class than Atom 500**" | **Proposed default: Atom 500 tops out at D360 (A9); D390 only on Atom Ultra.** Lineup is still an open decision. |
| Atom memory capacity | Up to 48 GB (A9), 56 GB (P9) | 8–24 GB (Atom 500), 12–28 GB (Atom Ultra) | Not used in any Druid figure. Noted only. |

What the Atom change does to the figures:
- At 3 W both dies sit below their floor knee (D360 ~7.1 W, D390 ~8.9 W, round 13), so **fps is the same: 22.7 fps** Cyberpunk Ultra 1080p at 3 W, ~7.6 fps/W.
- Render time is longer on the narrower die: all cores at the 0.20 V floor, **18.5 ms on D360 vs 14.8 ms on D390** (×20/16). Still well inside a 33 ms frame at 30 fps.
- The 3 W traffic row (47 GB/s, 80% of the bus) does not change: traffic follows watts, not die size. It is relabelled "Druid at 3 W (Atom ceiling)".
- Phone battery (§5 of round 18) already used Atom Ultra P7/P9 on D390: unchanged, **5.5–10.2 h**.
- A3 low end (D310) unchanged.

## 3. Silent on the family pages (kept, now marked as SKU-page values)

The family pages do not give these, so the SKU-page values stay, as the best available, with the hub page used where it gives a figure:

| Value | Source | Note |
|---|---|---|
| Memory speed | SKU: LPDDR6X-9800, DDR6-9000. Hub memory section: "DDR6-9600+ / LPDDR6X-10400" | Bandwidth now quoted as a range: **Atom 58.8–62.4 GB/s**, **i500 216–230 GB/s**. Atom's 47 GB/s need is 75–80% of the bus; i500 cap (DDR6 ≤ ~60% of bus) still needs Kache to absorb ~50% at 22 W. |
| Kache size per family | SKU: Core 500 0.5–3 GB, i500 1–4 GB, Core Ultra 2–4 GB, Xeon 3–4 GB | Family pages name "no Kache Kore" only on Atom. Hub: Kache Kore is the central tile "every tile attaches to". Kept. |
| Package power | SKU: Atom A3/A5 1/2 W, A7/A9 2/3 W, Atom Ultra 3–7 / 5–12 W | Family pages give "0.05 W idle floor" (Atom) and "extreme battery life" only; hub battery envelope 0.5–45 W. Kept. |
| Druid "max ~3W active", 18.5 Wh phone pack | SKU pages | Kept. |

## 4. What holds

Nothing in the PPW chain (4.03× lead, 3.05× derived low case, 3.43× with uncounted levers), D26–D29, the cold-wake figures or the i500 cap rested on a SKU-only fact that the family pages contradict. The one change is the Atom 500 top die (proposed D360), which moves render time at 3 W, not fps or energy.
