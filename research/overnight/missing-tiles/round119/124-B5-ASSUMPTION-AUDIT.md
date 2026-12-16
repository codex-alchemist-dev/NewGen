# Round 119: B5 assumption audit (integrated SIM in the PSM)

Research only; everything here is proposed. Source: 02-CATEGORY-B §B5 (round 1), round9/18 (iSIM = B5). Status **E**: extends V1's 5G Sub-6/mmWave on the Killer S1 tile, which has a modem but nothing that provides the SIM. Confidence 0.9, value 1.35 (rank_all.out).

## V1 check first
- Every Intel/Eventide page was re-grepped for SIM, eSIM, iSIM, eUICC and iUICC as whole words, with style and script stripped. **There are 0 hits.** The only earlier "esim" matches were CSS class names on the Elementalist page.
- V1's Killer S1 ships 5G, so a SIM function is implied but not specified. **B5 is not a re-proposal.**

## In short
- **It is a shipping technology (G).** Qualcomm and Thales put an iSIM in a modified Snapdragon 8 Gen 2 (Feb 2023). It "integrates the SIM technology in the chipset in a space less than 1 sq mm", was "The world's first security certification of an iSIM by the GSMA", "eliminates the need for a separate physical space", and "draws less power".
- **Area fix.** Round 1 said "<0.5 mm²", but the shipping reference says "<1 sq mm". Use <1 mm² (A for the 14A-E PSM).
- **New certification requirement.** GSMA SGP.18 (v1.2, May 2025) gives "the certification methodology for Integrated eUICC based on the Protection Profile PP-0117". The integrated Tamper Resistant Element "SHALL be obtained either with GSMA eSA or with a SOG-IS CC (EUCC) CB".
  - V1's PSM is stated at "FIPS 140-3 Level 2", which is a different scheme and does not cover this.
  - The iSIM's TRE inside the PSM therefore needs its own PP-0117 evaluation. It also fits EGP's "keys never leave the PSM tile" model.
  - This is a programme cost, not silicon.
- **Verdict:** holds. Confidence 0.9 and value 1.35 are kept; no re-rank.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | SIM can live inside the SoC | **G** | Snapdragon 8 Gen 2 iSIM, GSMA-certified (GSMArena, Feb 2023). |
| 2 | Area | **A (fixed)** | "<1 sq mm" on a Qualcomm node. Round 1's <0.5 mm² is replaced by <1 mm². |
| 3 | Saves board space and power | **G** | Same source. |
| 4 | PSM's existing certifications suffice | **Wrong (fixed)** | SGP.18 needs a PP-0117 TRE certification via GSMA eSA or SOG-IS CC (EUCC). V1 PSM lists FIPS 140-3 L2. |
| 5 | Remote provisioning standard | **G (named)** | GSMA eSIM specs (SGP.22 consumer / SGP.32 IoT). Not re-read here. |
| 6 | Reach 4.5/6 | **Unchanged** | Phones, cellular laptops and tablets. |

## Changes (proposed)
- B5 area: <1 mm². Add "PP-0117 TRE certification (GSMA eSA or EUCC) for the PSM's iSIM enclave" as a programme requirement.

## Sources
- GSMArena, "Qualcomm and Thales announce commercially deployable iSIM in modified Snapdragon 8 Gen 2".
- GSMA SGP.18 v1.2 (Integrated eUICC security evaluation).
- The Thales press release failed to fetch (client error); not used.

> **Update (round 174):** Deployment check. As of 2026 there are ~0.8 M iSIM devices (2024, mostly IoT) and no named consumer iSIM phone; GSMA experts expect eSIM to stay the majority. Confidence 0.9 → 0.85. Proposed: the PSM TRE presents iSIM or eSIM profiles, plus an optional eUICC footprint where operators require it. See round174/179.
