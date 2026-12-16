# Kache Kore sizes: proposal awaiting Francis (Dec 17 2026)

Status: proposal. Francis decided X9 = 16 GB (card, Dec 17 03:33 PH, relayed by coordinator). Everything else below is scaled from that: 4× the V1 size, same family ratios. Per-SKU sizes are a proposal and await Francis. Sizes are by tier: SRAM hot tier on 04A, IGZO capacity tiers on 06E, with a third thin 06E tier if IGZO density lands below 4×.

Rule: V2 size = V1 size × 4 (X9 4 GB → 16 GB). Atom and Atom Ultra have no Kache Kore and stay at none.

## Per family (V1 range → V2 proposal)

| Family | V1 | V2 proposal |
|---|---|---|
| Core 500 | 0.5–3 GB | 2–12 GB |
| Core i500 | 1–4 GB | 4–16 GB |
| Core Ultra 500 | 2–4 GB | 8–16 GB |
| Core Xeon 500 | 3–4 GB | 12–16 GB |
| Atom 500 | none | none |
| Atom Ultra 500 | none | none |

## Per SKU (V1 → V2 proposal)

| SKU | Family | V1 GB | V2 proposal GB |
|---|---|---|---|
| C3-533U | Core 500 | 0.5 | 2 |
| C3-534H | Core 500 | 0.5 | 2 |
| C3-535V | Core 500 | 0.5 | 2 |
| C5-553U | Core 500 | 1 | 4 |
| C5-554H | Core 500 | 1 | 4 |
| C5-555V | Core 500 | 1 | 4 |
| C7-573U | Core 500 | 2 | 8 |
| C7-574H | Core 500 | 2 | 8 |
| C7-575V | Core 500 | 2 | 8 |
| C9-593U | Core 500 | 3 | 12 |
| C9-594H | Core 500 | 3 | 12 |
| C9-595V | Core 500 | 3 | 12 |
| I3-533H | Core i500 | 1 | 4 |
| I3-534HX | Core i500 | 1 | 4 |
| I3-535HK | Core i500 | 1 | 4 |
| I3-536F | Core i500 | 1 | 4 |
| I3-537T | Core i500 | 1 | 4 |
| I5-553H | Core i500 | 2 | 8 |
| I5-554HX | Core i500 | 2 | 8 |
| I5-555HK | Core i500 | 2 | 8 |
| I5-556F | Core i500 | 2 | 8 |
| I5-557T | Core i500 | 2 | 8 |
| I7-573H | Core i500 | 3 | 12 |
| I7-574HX | Core i500 | 3 | 12 |
| I7-575HK | Core i500 | 3 | 12 |
| I7-576F | Core i500 | 3 | 12 |
| I7-577T | Core i500 | 3 | 12 |
| I9-593H | Core i500 | 4 | 16 |
| I9-594HX | Core i500 | 4 | 16 |
| I9-595HK | Core i500 | 4 | 16 |
| I9-596F | Core i500 | 4 | 16 |
| I9-597T | Core i500 | 4 | 16 |
| U3-533U | Core Ultra 500 | 2 | 8 |
| U3-534H | Core Ultra 500 | 2 | 8 |
| U3-535HX | Core Ultra 500 | 2 | 8 |
| U3-536HK | Core Ultra 500 | 2 | 8 |
| U3-537V | Core Ultra 500 | 2 | 8 |
| U5-553U | Core Ultra 500 | 3 | 12 |
| U5-554H | Core Ultra 500 | 3 | 12 |
| U5-555HX | Core Ultra 500 | 3 | 12 |
| U5-556HK | Core Ultra 500 | 3 | 12 |
| U5-557V | Core Ultra 500 | 3 | 12 |
| U7-573U | Core Ultra 500 | 3 | 12 |
| U7-574H | Core Ultra 500 | 3 | 12 |
| U7-575HX | Core Ultra 500 | 3 | 12 |
| U7-576HK | Core Ultra 500 | 3 | 12 |
| U7-577V | Core Ultra 500 | 3 | 12 |
| U9-593U | Core Ultra 500 | 4 | 16 |
| U9-594H | Core Ultra 500 | 4 | 16 |
| U9-595HX | Core Ultra 500 | 4 | 16 |
| U9-596HK | Core Ultra 500 | 4 | 16 |
| U9-597V | Core Ultra 500 | 4 | 16 |
| X7-577HX | Core Xeon 500 | 3 | 12 |
| X7-578HK | Core Xeon 500 | 3 | 12 |
| X7-579HKX | Core Xeon 500 | 3 | 12 |
| X9-597HX | Core Xeon 500 | 4 | 16 |
| X9-598HK | Core Xeon 500 | 4 | 16 |
| X9-599HKX | Core Xeon 500 | 4 | 16 |
| A3-533U | Atom 500 | none | none |
| A3-534V | Atom 500 | none | none |
| A3-535UL | Atom 500 | none | none |
| A3-536UXL | Atom 500 | none | none |
| A3-537VL | Atom 500 | none | none |
| A3-538VXL | Atom 500 | none | none |
| A5-553U | Atom 500 | none | none |
| A5-554V | Atom 500 | none | none |
| A5-555UL | Atom 500 | none | none |
| A5-556UXL | Atom 500 | none | none |
| A5-557VL | Atom 500 | none | none |
| A5-558VXL | Atom 500 | none | none |
| A7-573U | Atom 500 | none | none |
| A7-574V | Atom 500 | none | none |
| A7-575UL | Atom 500 | none | none |
| A7-576UXL | Atom 500 | none | none |
| A7-577VL | Atom 500 | none | none |
| A7-578VXL | Atom 500 | none | none |
| A9-593U | Atom 500 | none | none |
| A9-594V | Atom 500 | none | none |
| A9-595UL | Atom 500 | none | none |
| A9-596UXL | Atom 500 | none | none |
| A9-597VL | Atom 500 | none | none |
| A9-598VXL | Atom 500 | none | none |
| P3-533H | Atom Ultra 500 | none | none |
| P3-534DX | Atom Ultra 500 | none | none |
| P3-535HL | Atom Ultra 500 | none | none |
| P3-536HXL | Atom Ultra 500 | none | none |
| P3-537DXL | Atom Ultra 500 | none | none |
| P3-538DXXL | Atom Ultra 500 | none | none |
| P5-553H | Atom Ultra 500 | none | none |
| P5-554DX | Atom Ultra 500 | none | none |
| P5-555HL | Atom Ultra 500 | none | none |
| P5-556HXL | Atom Ultra 500 | none | none |
| P5-557DXL | Atom Ultra 500 | none | none |
| P5-558DXXL | Atom Ultra 500 | none | none |
| P7-573H | Atom Ultra 500 | none | none |
| P7-574DX | Atom Ultra 500 | none | none |
| P7-575HL | Atom Ultra 500 | none | none |
| P7-576HXL | Atom Ultra 500 | none | none |
| P7-577DXL | Atom Ultra 500 | none | none |
| P7-578DXXL | Atom Ultra 500 | none | none |
| P9-593H | Atom Ultra 500 | none | none |
| P9-594DX | Atom Ultra 500 | none | none |
| P9-595HL | Atom Ultra 500 | none | none |
| P9-596HXL | Atom Ultra 500 | none | none |
| P9-597DXL | Atom Ultra 500 | none | none |
| P9-598DXXL | Atom Ultra 500 | none | none |
| P9-599HF | Atom Ultra 500 | none | none |

## Open
- Confirm the ×4 rule per family, or set per-SKU sizes by hand (Francis).
- Confirm the third thin 06E tier fallback applies if IGZO density lands below 4×.
- V1 inconsistency recorded in README §7: P9-599HF text mentions Kache, data has none.
