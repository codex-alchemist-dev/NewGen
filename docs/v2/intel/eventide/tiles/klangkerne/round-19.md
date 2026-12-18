# Klangkerne V2 · Round 19: family facts re-checked against the V1 family pages (Dec 18 2026)

All Proposed. Trigger: the generated SKU pages are partly wrong; where they conflict, the V1 family page wins (per Francis, relayed, Dec 18). Round 17 took its family facts from the SKU model and pages. This round re-checks every one against Intel/Eventide/Family/* on main.

## 1. Check

| Fact used by Klangkerne | Family page says | Result |
|---|---|---|
| Atom / Atom Ultra: LPDDR6X, no ZAM, no DDR6 | "LPDDR6X primary memory — no ZAM, no DDR6" | **Holds** |
| Atom / Atom Ultra: no Kache Kore | "no Kache Kore" | **Holds** |
| Atom / Atom Ultra: LPNPU only | "LPNPU AI, 88 TOPS … the phone tier's sole NPU", "No HNPU" | **Holds** |
| Atom: camera pipeline | "BionzXR + QuickSync ISP camera pipeline" | **Holds** |
| Core i500: DDR6, no ZAM | "Conventional DDR6 — no Z-Angle Memory" | **Holds** |
| Core i500: no NPU, no LP Island | "No NPU — HNPU and LPNPU both disabled", "No Low Power Island" | **Holds** |
| Core i500: camera | "IPU camera pipeline" | **Holds** |
| Core 500: ZAM; HNPU + LPNPU | "Z-Angle Memory (ZAM), on-package"; "HNPU present in a low-power configuration"; LPNPU 88 TOPS | **Holds** |
| Core 500: no camera pipeline | Lists no IPU tile and "No BionzXR media cores" | **Holds** (sourced to the family page now) |
| Core Ultra / Xeon: ZAM + DDR6; HNPU + LPNPU | Ultra: "Z-Angle Memory + optional DDR6 expansion", "HNPU up to 256 TOPS + LPNPU"; Xeon: "HNPU 256 TOPS + LPNPU 88 TOPS" | **Holds** |
| **Kache Kore on Core 500, Core i500, Core Ultra** (round 17: "yes", from SKU pages) | Not listed on those family pages. Listed only for Xeon ("Built From … Kache Kore"); Atom explicitly none | **Not relied on.** Only Xeon is taken as having Kache. |
| SoRT cluster counts per family | Not on the family pages | Left to the SoRT thread, which owns SoRT hardware figures |

## 2. Figures that change (Core i500 only)

Round 17 put Core i500's Horizon Tail delay lines in Kache. Without relying on Kache they go where Atom's go: the first ≈8 zones in Klang Core memory (≈230 KB), the rest in DDR6.

- 56 zones × 4 listeners from DDR6: 31 MB/s × 56/64 ≈ 217 Mbit/s × 8–12 pJ/bit ≈ **1.7–2.6 mW**. Whole Horizon Tail at 64 zones × 4 listeners ≈ **4.9–5.8 mW** (≈3.5 mW on ZAM, ≈3.9–4.1 mW on Atom).
- Typical scene (8–16 far zones): 8 zones fit on-tile; 16 zones add ≈0.25–0.37 mW, so it stays **≈1–2 mW**.
- Deep-cut break-even stays ≈0.6–0.8 s (round 17 already used DDR6 as the worst case; the "less from Kache" alternative is dropped).
- Long-IR partition streaming stays ≈0.2 mW per channel from DDR6.

Nothing else changes: Core Ultra and Xeon use ZAM, Core 500 uses ZAM, and Atom never had Kache.

## 3. Rule
Read the V1 family page first for any per-family fact. Use the SKU pages or model only for what the family page does not state, and mark it as such.
