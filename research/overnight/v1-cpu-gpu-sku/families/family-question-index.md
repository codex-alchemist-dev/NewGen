# Per-family index: which open questions and briefs touch each family (Dec 16, research only)

For when Francis starts work on one family: everything tonight's passes raised about it, in one place. Details live in the linked files; this is an index only. Family facts are in `families.md`.

## Core Xeon 500 (X7, X9 · 6 SKUs)

- Form factor: mobile vs FCLGA 1S–8S, UPI, datacenter cooling → `decisions/Q3-xeon-form-factor-evidence.md` (Q31, M18, TS-4).
- Dock contexts; X9-597HX and X7-577HX are multi-tile with no dock mode (DK-1) → `decisions/Q2-undocked-vs-docked-evidence.md`.
- GPU: E1080 agrees everywhere (H1); X7 single-tile E1080 shares a Device ID with U7's E980 (DID-1).
- V8 octets per tile (4 on X9) → `decisions/Q8-v8-scope-evidence.md`.
- Kache: X7 3 GB below U9/I9 4 GB → `decisions/Q10-kache-per-tier-evidence.md` (CA-2).
- NPU: only the X HKX parts reach the full 256-TOPS HNPU → `decisions/R1-npu-headline-evidence.md`.
- Launches: X9 Q2 2028, X7 Q4 2028 (LD-1, Q68).
- Backed: Xeon-only datacenter card set (CC-8); 288 SPE count; MT capacity per W (SM-2).

## Core Ultra 500 (U3–U9 · 20 SKUs)

- GPU lineup canon: U3/U5/U7 carry the SKU-model E580/E770/E980 → `decisions/H1-gpu-lineup-evidence.md`.
- Unleashed + GPU never together; HKX slot missing → `decisions/Q5-unleashed-plus-gpu-evidence.md` (Extend #42).
- NPU: family says "up to 256 TOPS", SKUs top out at 237; LPNPU 20–32 vs 88 elsewhere → R1 brief (H10, AI-6).
- V8 row on 2/4/6-UHP parts (U3/U5/U7) → Q8 brief.
- Kache U5 = U7 = 3 GB → Q10 brief.
- ST lead core (UHP vs DP) → `decisions/Q6-st-lead-core-evidence.md`.

## Core i500 (I3–I9 · 20 SKUs)

- No LP Island vs 9 rows needing LP cores, LPNPU or BionzXR → `decisions/Q4-core-i500-no-lp-island-evidence.md` (H9, TD-2, TD-5, NC-7, NC-8).
- Kache 1–4 GB on the "classic" tier → Q10 brief.
- F/T parts read as desktop (TS-2); Tj 100 °C.
- Cards naming LPNPU/NPU it lacks (CC-4).
- V8 on 4/6-UHP I3/I5 → Q8 brief.

## Core 500 (C3–C9 · 12 SKUs)

- Kache 0.5–3 GB, latency 12 ns (no Compute Tile) → Q10 brief.
- SoRT ladder: 1 cluster (6,144 ray-paths / 64 sources), below phones' 2 → `../skus/tooltip-check.md` TT-6, Q67.
- Cards naming UHP/DP and Compute Tiles it lacks (CC-1, CC-2).
- "2 Cores present" = two core types; real 4–9 cores (Extend #5).

## Atom Ultra 500 (P3–P9 · 25 SKUs) and Atom 500 (A3–A9 · 24 SKUs)

- Core counts and which part is the foldable → `decisions/Q7-atom-core-counts-evidence.md` (H5, M7, Extend #46).
- "Bigger Druid class" holds by name, not by cores (NC-10); BionzXR on Atom 500 (NC-9).
- Wi-Fi 7 vs 8 on the phone radios; dual Killer on DX → `decisions/Q9-wifi8-evidence.md`.
- Enterprise manageability (vPro, AMT, SIPP, VMD) on phones → `../skus/capability-cards-check.md` CC-5, Q69.
- Phones print "Thunderbolt Ports: Up to 4" (IO-4).
- Camera ceiling 160 MP vs a real 320 MP phone ISP (MV-3).

## All families

- Docked vs undocked spec basis → Q2 brief. Ruling order → `decisions/DEPENDENCIES.md`. SKU counts per option → `decisions/IMPACT.md`.
