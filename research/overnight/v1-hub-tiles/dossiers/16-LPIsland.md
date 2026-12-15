# Dossier 16 — Low Power Island (LP Island) tile

Source: `main` @ e240fba. Hub "— LOW POWER ISLAND · INTEL 06E —" (`HUB.txt:289-360`), catalog `lpisland`, `tile-sizes.js` (`LP_ISLAND_ANCHOR_CORES = 32`), CPU pages Lunar Eclipse/Darkmont (cores themselves are covered by the CPU research thread; this dossier is the *tile*), Druid page (06E/04A co-design), family cards, `skus.json`.

## 1. What it is
The always-on **Intel 06E** CPU tile carrying only UHE (Lunar Eclipse) + LPE (Darkmont) cores and an 8 MB shared L3. "First choice, not fallback": every thread starts here; the Compute Tile is "an optional upgrade". Present on every SKU except Core i500. Sits in an LP power cluster with Druid, BionzXR and LPNPU (separate dies).

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Catalog tagline | "Always-on. Always present. The tile that never sleeps." |
| Catalog short | "A self-contained low-power core tile — UHE + LPE cores only. Sits in a cluster of independent 06E/14A-E tiles (Arc Druid, BionzXR, LPNPU) that power up and down together but are physically separate dies." |
| Catalog detail | "The LP Island is present on every Eventide SKU — even fanless, GPU-less parts — and is the last domain to power down." / "The LP Island tile itself carries only these two core types — Arc® Druid (LP iGPU), QuickSync BionzXR (media) and LPNPU are separate, independently-clickable tiles that happen to share the LP power cluster." |
| Hub (UHE card) | "The Low Power Island can sustain all typical productivity, browsing, streaming, and communication tasks indefinitely with the Compute tile fully powered off." |
| Hub (LPE card) | "…enabling a world-first scenario where the system draws as little as 1–5W total under active light use." |
| Lunar Eclipse page | "Compute Tile Optional — LP Island Handles All Typical Work" · "The LP Island Is First Choice, Not Fallback" · "The Lunar Lake Principle — Carried Forward" · "UHE cores sit at Class 0 — First Assignment… Every thread begins its life on the LP Island." |
| Druid page | "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic." |
| Package diagram | "LP ISLAND / INTEL 06E · UHE+LPE" |
| Hub 06E list | "Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU" |

## 3. Facts
| Item | Value | Where |
|---|---|---|
| Node | Intel 06E (0.6nm-class FinFlex GAA) | hub, catalog |
| Cores | UHE + LPE only | catalog |
| L3 | 8 MB shared UHE+LPE | Lunar Eclipse, Darkmont pages |
| LPE clusters | 4-core, 1 MB L2 each | hub, catalog |
| Kache access | "Full-bandwidth photonic fabric… same memory hierarchy as Compute Tile cores" | Darkmont |
| Render size | 6.6×8.0 mm at 32 cores ×1.15² (06E) = 69.8 mm²; scales √(cores/32), floor 0.4× | tile-sizes |
| Per-family cores (skus.json, UHE+LPE) | Core 500: 2+2, 3+3, 4+4, 4+5 · Core Ultra: 4+4 · Xeon: 16+16 · Core i500: none · Atom: 0–3 + 5–6 · Atom Ultra: 2–4 + 5–8 | data |
| Hub family wording | Core 500 "Low Power Island (UHE + LPE)"; Core i500 "No Low Power Island"; Core Ultra "Full Low Power Island"; Xeon "Full Low Power Island"; Atom "0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz) + 6-8× Darkmont (LPE)"; Atom Ultra "2× Lunar Eclipse (UHE, 4.3-5.0 GHz) + 5-8× Darkmont"; HF "Foldable — 9-core 3+6" |

## 4. Connections
Thread Director (Class 0 first assignment), AFFINITY (Supersaver LPE only; Efficiency UHE+LPE primary), Kache Kore (innermost ring), Druid/BionzXR/LPNPU (LP cluster), Compute Tile (direct 06E↔04A bond), GNA/LPNPU wake.

## 5. Lineage
Lunar Lake's LP island / Meteor Lake LP E-cores explicitly ("The Lunar Lake Principle"). Darkmont = Panther Lake E-core rebinned on 06E.

## 6. Inconsistencies
1. **"Full Low Power Island" on Core Ultra = 4+4** in the data, while Xeon's "Full" = 16+16. "Full" means different things.
2. **Atom counts**: hub "0-2× UHE + 6-8× LPE" vs data up to **3** UHE and only **5–6** LPE; Atom Ultra hub "2× UHE" vs data 2–4 UHE.
3. **"Every Eventide SKU"** (catalog) vs Core i500 "No Low Power Island" (hub, family page).
4. **LP cluster membership**: catalog says the cluster is "06E/14A-E tiles (Arc Druid, BionzXR, LPNPU)" — all three are 06E; the 14A-E members (MFX, 2DKR, GNA) aren't named. LPNPU page puts 2DKR "on the same LP Island".
5. **"Last domain to power down"** vs Supersaver where *only* LPE cores are active (so LPE is last; UHE goes dark first).
6. **Direct 06E↔04A bond** (Druid page) vs hub: every tile-to-tile data path is photonic.

## 7. Derived
- Xeon LP Island 32 cores ≈ 70 mm² (render), i.e. bigger than a Core 500's whole CPU footprint; Core Ultra (8 cores) ≈ 35 mm² (√(8/32)=0.5 → 3.3×4.0×1.32).

## 8. Open questions
1. Standard LP Island sizes per family (4+4 / 16+16 / phone)?
2. Should Core i500 get a minimal LP Island so AFFINITY/TD co-pilot work?
3. Is the LP Island bonded to the Compute Tile (Druid page) or a photonic peer (hub)?
