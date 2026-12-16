# Round 75: "Start here" set on Core 500 (C9-594H) and Core i500 (I9-594HX)

This is research only, and everything here is proposed. The script is `core500_i500.py` and its output is in `.out`. Druid appears only as context; nothing here designs Druid.

**V1 inputs (SKU pages):**

| SKU | Family | Cores | Memory | L4 | Power on battery | Adapter | Unleashed |
|---|---|---|---|---|---|---|---|
| C9-594H | Core 500 | 9 | ZAM 72 GB | "~8 MB SRAM + 3 GB" | Supersaver 0.5 W, Efficiency 1.7 W, fanless | Balanced 9 W, Performance 15 W | Not available |
| I9-594HX | Core i500 | 16 | DDR6 256 GB, no ZAM | "~12 MB SRAM + 4 GB" | Supersaver 0.5 W, Efficiency 1.8 W | Balanced 64 W, Performance 115 W | Not available |

## Per item
| Item | C9-594H (Core 500) | I9-594HX (Core i500) |
|---|---|---|
| B1 tags | Ride ZAM ECC. Chipkill (Q17) would cost ~7.2 GB of the 72 GB | **DDR6's ECC layout is not public** (JEDEC preview, Nov 18 2026: 96 DQ, "in development"). Non-ECC DDR6 means a carve-out (8 GB of 256 GB, 3.1 %) plus a 16 KB tag cache, as in round 73. ECC DDR6 with a DDR5-like 8 check bits per 32 data bits would fit tags only by repacking SEC-DED into a wider code, as in round 62 |
| B1 in Kache (TEC-QED) | Zero area | Zero area |
| IGZO refresh at 0.2 s | 1.3-13 mW for 3 GB = 0.08-0.78 % of Efficiency | 1.8-18 mW for 4 GB (0.1-1.0 %), or 5-53 mW for round 51's 12 GB (0.3-2.9 %). **The highest share of any family**, so per-die tREF matters most here |
| MF1 | 9 scans a day | 16 scans a day; NPU known-answer tests drop to GNA only (round 49) |
| TH2 dock gate | No pad (no Unleashed, no V8) | No pad |
| DBG1 | Kache ring, with ZAM spill as the long mode | Kache ring, with DDR6 spill as the long mode |
| A2, A3, AUD1, C7→MF4, ST4+ST5 | Unchanged | Unchanged |

## Answer
- **Nothing in the set is harmful on either family.** TH2's dock gate does not apply to either one.
- **Core i500 has the same open point as Atom.** It has no ZAM, so B1 depends on a memory whose ECC/metadata layout is not public: LPDDR6 for Atom, DDR6 for Core i500. One question covers both: either reserve metadata bits in the NewGen memory spec, or accept the 3.1 % carve-out plus tag cache. **It joins Q17's Atom sub-point.**
- **Core i500 at 1.8 W Efficiency** is where IGZO refresh weighs most (up to 2.9 % if its V2 IGZO room is 12 GB). That adds to round 71's case for per-die retention profiling.

## Sources
- Wevolver, "JEDEC DDR6 preview" (Nov 18 2026): https://www.wevolver.com/article/jedec-ddr6-preview ("DDR6 ECC lines are not public"; 96 DQ; status "in development").

> **Update (round 82):** at the 0.3 pJ/bit basis, I9-594HX 12 GB refresh is up to 8.6 % of Efficiency (4 GB: 2.9 %). See round82/87-CROSS-FOLDER-CHECK.md.

> **Update (round 92):** DDR6 ECC layout is still not public (STH and Wevolver previews: "multiple ECC implementations", 4×24-bit unconfirmed). i500 conclusions stand.
