# Klangkerne V2 · Round 19: family facts re-checked against the V1 family pages (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


All Proposed. Where the generated SKU pages and a V1 family page conflict, the family page wins (per Francis, relayed, Dec 18). Every family fact from round 17 was re-checked against Intel/Eventide/Family/* on main.

| Fact used by Klangkerne | Source | Result |
|---|---|---|
| Atom / Atom Ultra: LPDDR6X, no ZAM, no DDR6, no Kache Kore, LPNPU only, camera pipeline | Family pages: "LPDDR6X primary memory — no ZAM, no DDR6", "no Kache Kore", "the phone tier's sole NPU", "BionzXR + QuickSync ISP camera pipeline" | Holds |
| Core i500: DDR6, no ZAM, no NPU, no LP Island, IPU camera | Family page: "Conventional DDR6 — no Z-Angle Memory", "No NPU — HNPU and LPNPU both disabled", "No Low Power Island", "IPU camera pipeline" | Holds |
| Core 500: ZAM, HNPU (low power) + LPNPU, no camera pipeline | Family page: "Z-Angle Memory (ZAM), on-package", "HNPU present in a low-power configuration", no IPU listed, "No BionzXR media cores" | Holds |
| Core Ultra / Xeon: ZAM + DDR6, HNPU + LPNPU | Family pages | Holds |
| Kache Kore on every family except Atom | Hub and CPU pages; Kache Kore V2 README (V1 sizes Core 500 0.5–3 GB, Core i500 1–4 GB, Core Ultra 2–4 GB; Francis's Dec 17 card sets V2 at 4× V1, non-X9 capped at 12 GB). The family pages for Core 500, i500 and Ultra simply do not list it. | Holds. Core i500 Horizon lines stay in Kache (≤0.3 mW, ≈3.5 mW total at 64 zones × 4). |
| SoRT cluster counts | Not on the family pages | SoRT thread's figures |

No Klangkerne figure changes.
