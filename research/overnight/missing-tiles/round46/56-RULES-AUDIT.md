# Round 46: audit of the live proposals against Francis's standing rules

Research only, not V2. Everything is **proposed**; Francis decides. Each rule below was checked against the live ranking (`ranking/rank_all.out`) and grepped across this folder.

| Rule (source) | Result |
|---|---|
| **ZAM is never gated** | Holds. PH1-Z option (a) keeps every array refreshed (06E-M retention + TCSR). PASR stays option (b) only, flagged in question 15. H1 narrows row activation and gates nothing. ST3 is a whole-system hibernate (question 9). |
| **Kache Kore stays central; locked B6c blocks don't move** | Holds. C1 works on Kache's tiers in place. A1 and C3 fit the existing B6c slack (round 2), and the morning set adds no tile (round 45). |
| **No coolant in the laptop, no chiller; 2 kW only on the canon VC-fin dock** | **One stale line fixed.** `03-CATEGORY-C-FUTURE-TECH.md` C5 said "chilled-dock only". It now reads duty-limited and power-matched on the canon VC-fin dock, and notes the merge into tile-tech Z3. TH2 already uses the canon 0.0023 K/W chain (round 31). |
| **Puretone: no hue moves** | Holds. D4 is luminance-only and opt-in; XB1 is merged into tile-tech DS1/DS2. |
| **Node rule** (busy compute 04A, always-on/mid-load 06E, analog/RF/PHY 14A-E) | Holds. A2 is on 06E, and C7 is flop state on 04A/14A-E tiles. MF4 and A3 live in the 14A-E PSM. The NVM they need is a 14A-E proposal-space item (round 44). ST1b's decoder cores on 06E are flagged as Francis's call. |
| **Scalability through cores** | Holds. A2 is a hub core; ST4 scales its engines per SKU (1 on Atom, 2 on X9); P3 turns HNPU partitions into HWTD cores. |
| **V1 numbers are canon** | **One slip fixed.** Round 11's PW1 used a 99 Wh X9 pack; V1 SKU/X9-599HKX says 70 Wh. Re-run: one 240 W EPR still leaves ~19 W to charge, so a 70 Wh pack needs ~3.6 h, and two EPR inputs give 1C (70 W) alongside Performance. PW1's verdict and the brief's figures are unchanged. |
| **Druid V2 is Francis's own topic** | Holds. Round 28 is context only. ST1b is decoder IP in the I/O tile for SKUs that have only Druid; it doesn't change Druid. |
| **"FOveros 2.0" spelling** | Holds: no "Foveros 2.0" anywhere in this folder. |
| **Never touch docs/v2, v2-docs, main or pages** | Holds: every push changed only `research/overnight/missing-tiles/` (the push check printed 0 every time). |

## Net effect
- Two fixes: PW1's pack is now V1's 70 Wh, and C5's stale "chilled-dock" wording is gone. No verdicts change.
- No live proposal breaks a standing rule.
