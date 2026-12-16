# Round 174: B5 second pass (integrated SIM in the PSM)

> **Update (round 230):** Third pass: GSMA (May 2026) eSIM phone penetration 5 % -> 10 %, 73 % of operators live; iSIM phones still not commercial. B5 presents as eSIM (SGP.22) today, iSIM where supported. Rank 27 unchanged (round230/254).

Research only; everything here is proposed. Francis decides. B5 was rank 24 (value 1.35, confidence 0.9, status E). It extends V1's 5G Sub-6/mmWave on the Killer S1, which has a modem but nothing that provides the SIM.

First audit: r119 (round119/124). It grounded B5 on the GSMA-certified Qualcomm/Thales iSIM in a Snapdragon 8 Gen 2 (Feb 2023), fixed the area to <1 mm², and added the SGP.18 / PP-0117 TRE certification requirement. Numbers re-checked across r1, r9 and r119.

## V1 check (first)
- r119's grep stands: 0 whole-word hits for SIM, eSIM, iSIM, eUICC or iUICC on any Intel/Eventide page. V1's Killer S1 ships 5G, so a SIM function is implied but not specified.
- The PSM is stated at "FIPS 140-3 Level 2" (a different scheme from PP-0117). Not a re-proposal.

## A/S numbers still open
| # | Number | Label after r119 | Status |
|---|---|---|---|
| 2 | <1 mm² in the PSM | A | Kept |
| new | **Market/operator readiness: iSIM is usable on consumer phones** | Implicit in conf 0.9 | **Weakest: checked this round** |

## Weakest item: is iSIM actually deployed on phones?
- 1GLOBAL (an eSIM/RSP provider, so a biased source; 7 Jan 2026) reports:
  - about **800,000 iSIM-connected devices worldwide in 2024**, cites Juniper for a >10× increase by 2028, and names **no iSIM phone** in commercial use;
  - it says iSIM is "untested in large-scale deployments and widespread consumer usage", that "Security standards are less defined than with eSIM", and that GSMA experts think iSIM is unlikely to replace eSIM "in the majority of cases";
  - a discrete eUICC is "usually around 5x5mm".
- The GSMA iSIM page did not load (client error), so its own figures are not used.
- **Result:** the silicon is proven (2023 GSMA certification). **Consumer-phone deployment is not** proven as of early 2026; volume is mostly IoT. That is an adoption risk, not a physics risk.
- **Proposed rule (trade-off up front):** ship B5 as the **primary** SIM on phone and cellular-laptop SKUs, and keep a pad-compatible footprint for a discrete eUICC (or the eSIM function hosted in the PSM's TRE) on SKUs or regions where operators won't onboard iSIM profiles. The silicon cost of B5 stays <1 mm². The fallback costs ~25 mm² of board area only where it is fitted.
  - Proposed: B5 supports **both** iSIM and eSIM profile formats from the same PSM TRE, so carrier acceptance decides which one is presented, not the hardware.

## Re-rank (documented)
- **Confidence 0.9 → 0.85.** iSIM silicon is certified, but there is no named consumer phone deployment and only ~0.8 M devices (mostly IoT) in 2024. GSMA experts expect eSIM to stay the majority.
- Impact and reach are kept. Value 1.35 → **1.28**. The top 10 is unchanged.

## Sources
- 1GLOBAL, "iSIM and the future of connected devices" (7 Jan 2026): https://www.1global.com/blog/mobile-operators/isim-and-the-future-of-connected-devices (fetched; eSIM/RSP vendor, biased; ~0.8 M iSIM devices 2024; no phone named).
- GSMA iSIM page: https://www.gsma.com/solutions-and-impact/technologies/esim/isim/ (fetch failed: client error).
- GSMArena Snapdragon 8 Gen 2 iSIM; GSMA SGP.18 v1.2 (via r119).
