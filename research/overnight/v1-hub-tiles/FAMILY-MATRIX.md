# V1 Eventide: what each family actually contains (tile × family matrix)

Overnight research (not V2). The matrix combines three sources: `skus.json` (107 SKUs: cores, GPU, memory, Kache, V8), the hub family cards, and the six family pages. Where they disagree, both are shown.
Key: ✓ = present · ✗ = absent · ◐ = some SKUs / reduced · ⚠ = sources disagree.

| Tile / feature | Core 500 (12) | Core i500 (20) | Core Ultra 500 (20) | Core Xeon 500 (6) | Atom 500 (24) | Atom Ultra 500 (25) |
|---|---|---|---|---|---|---|
| Compute Tile | ✗ | ✓ (UHP+DP only; 4–8 UHP, 2–8 DP) | ✓ ×1 (≤ 8/4/36) | ✓ ×2 (X7) / ×4 (X9) | ✗ | ✗ |
| LP Island (UHE+LPE) | ✓ 2–4 + 2–5 | ✗ | ✓ 4+4 | ✓ 16+16 | ✓ 0–3 + 5–6 ⚠ hub "0-2 + 6-8" | ✓ 2–4 + 5–8 ⚠ hub "2× UHE" |
| Elementalist | ✗ | ✗ | ◐ HX only, ×1: **E580, E770, E980, E1080** | ✓ E1080 ×1/×2 (X7), ×2/×4 (X9) | ✗ | ✗ |
| Arc Druid | ✓ D310–D390 | ◐ D310–D390; F = none | ✓ | ✓ D390 | ✓ D310–D390 | ✓ D330–D390 |
| 2DKR | ✓ | ✓ | (not stated on family page) | (not stated) | ✓ | ✓ |
| HNPU | ◐ "low-power configuration" | ✗ ("HNPU and LPNPU both disabled") | ✓ up to 256 | ✓ 256 | ✗ | ✗ |
| LPNPU | ✓ 88 | ✗ (disabled) | ✓ | ✓ 88 | ✓ 88 | ✓ 88 |
| Kache Kore | ✓ **0.5–3 GB** (data only; pages silent) | ✓ **1–4 GB** (data only) | ✓ 2–4 GB | ✓ 3–4 GB | ✗ | ✗ |
| Memory | ZAM 32–72 GB, no DDR6 | DDR6 ≤256 GB, no ZAM | ZAM 64–512 GB + DDR6 ≤1 TB | ZAM 1 TB (X7) / 2 TB (X9) + DDR6 ≤1 TB | LPDDR6X 8–48 GB ⚠ hub "8-24" | LPDDR6X 12–56 GB ⚠ hub "12-28" |
| BionzXR | ✗ | ✗ | ✓ up to 4 cores | ✓ 8 cores | ⚠ family page "BionzXR + QuickSync ISP camera pipeline" vs hub "no BionzXR" | ✓ "Single BionzXR core (tiny)" |
| MFX | ✓ (hub) | ✓ | (not stated) | (not stated) | ✓ (hub "QuickSync MFX camera pipeline") | ✓ |
| IPU | (not stated) | ✓ ("IPU camera pipeline") | (not stated) | (not stated) | ✗? | ✗? |
| Killer S1 | (not stated) | (not stated) | (not stated) | ✓ | ✓ single, compact | ✓ single; **DX = dual** |
| Thread Director | (not stated) | (not stated) | ✓ | ✓ | ✓ | ✓ |
| AFFINITY | (not stated) | (not stated; no LPNPU co-pilot) | ✓ "Full … Supersaver → Unleashed" | ✓ "Full", ≤2,000 W docked | — | — |
| V8 HyperBOOST | ✗ | ◐ **4 HK SKUs** (data only) | ◐ 4 HK SKUs | ✓ | ✗ | ✗ |
| vPro / Pluton | — | — | — | ✓ | — | — |

## Findings
1. **Two Elementalist SKUs exist only in data:** the **E980** (Core Ultra U7-575HX) is not on the hub GPU lineup at all, and the E580/E770 desktop-class tiers show up as single tiles inside Core Ultra HX parts. The Core Ultra family page says "Up to ×1 Arc® Elementalist **E1080** (X-suffix only)", but only one of the four Ultra HX SKUs carries an E1080.
2. **Druid D330 and D360 exist only in data.** The hub lineup shows D390, D380 and D310. The data uses D310/D330/D360/D390 and never D380, so **D380 is on the hub but absent from every SKU.**
3. **The suffix "HX" means "Mobile with higher end GPU"** (hub suffix reference). Core i500 HX SKUs carry only a Druid (D310–D390), so for i500 the suffix contradicts its own definition.
4. **Xeon GPU split by suffix:** X7-578HK gets ×1 E1080 and X7 HX/HKX get ×2. X9-598HK gets ×2 and X9 HX/HKX get ×4. The hub card "Up to 4× Arc E1080" is accurate, but the family page's "4× Arc E1080" (line 7) reads as standard.
5. **V8 HyperBOOST on Core i500 and Core Ultra HK SKUs** (data `hasV8`) is never mentioned on those family pages or the hub. The catalog says V8 is "Unleashed AFFINITY™ only, requires external PSU + cooler", and Core i500 has no LP Island or LPNPU, which the AFFINITY co-pilot relies on.
6. **Atom 500 BionzXR:** the family page lists "BionzXR + QuickSync ISP camera pipeline", while the hub Atom card says "No HNPU, no Kache Kore, **no BionzXR**" and uses MFX for the camera. That's a direct conflict.
7. **Kache on Core 500 and Core i500** is in the data only (CROSS-CHECKS, DERIVED-NUMBERS §3).
8. Many tiles are simply **"not stated"** per family (IPU, Killer, PSM, Display, Klangkerne/SoRT, GNA). V1 never gives a full per-family bill of tiles.
