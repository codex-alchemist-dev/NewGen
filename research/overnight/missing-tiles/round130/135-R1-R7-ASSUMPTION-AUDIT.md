# Round 130: R1-R7 assumption audit (RAS bundle)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: R1-R7 (round6/15 lines 30-41), rank 37: R1 MCA recovery beyond Xeon; R2 poison bit in FOveros 2.0 flits and Kache lines; R3 patrol scrub of ZAM/DDR6; R4 symbol ECC (chipkill-class) + ZAM PPR + spare TSVs; R5 lockstep HWTD root director; R6 FOveros 2.0 CRC + retry + wavelength/lane sparing; R7 Kache SRAM + IGZO tier ECC.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first, re-run)
- "ECC" 196 hits: hub "ECC Yes — Xeon 500 class inline ECC"; "ECC Inline Error Correction". G.
- Xeon only (6 SKU pages, e.g. X9-599HKX): "Intel Run Sure Technology RAS feature set for mission-critical uptime — machine-check recovery, memory mirroring, and rank-sparing". G (verbatim).
- **No hits** for scrub, poison, chipkill/SDDC, retry, row hammer. "lockstep" appears once, in Sonoral audio ("run in lockstep with traversal"), not RAS. G.
- Kept decisions: FOveros 2.0 PROPOSED-TECHNOLOGIES #7 "Lane spare map" already covers R6's lane sparing (so R6 = CRC + retry + wavelength sparing only); MC holds 2 ECC ZAM controllers; Q17 (ECC + tag placement per family) is open with Francis; HWTD spare director cores = redundancy (Francis card). G.
- Round 6's V1 reading holds. Not a re-proposal.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| HBM3 **mandates on-die ECC** (272 data + 32 check = 304-bit word), per-pseudo-channel severity reporting, and **ECS (error check and scrub) in self-refresh** | G | Synopsys HBM3 technical bulletin |
| HBM3 adds **RFM/ARFM refresh management against row hammer** | G | same |
| UCIe and HBM specify **spare lanes**; failing lane swapped, repair stored in e-fuse/OTP, BIST/loopback test; UCIe-3D proposal reserves 2 modules to repair one failure cluster | G | Semiconductor Engineering, "Chiplet Interfaces Embrace Failures" |
| Intel Xeon RAS (MCA recovery, patrol scrub, ADDDC/SDDC, poison) | G (titles: Intel Xeon 6 RAS paper, Lenovo LP1711) | intel.com / lenovopress |

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| R3: 2 TB patrol pass per 24 h = **23 MB/s, ~0.22 mW** at 1.2 pJ/bit | G (arithmetic) | Confirmed. Note: HBM3-style ECS in self-refresh may do part of this in-die for free (G) |
| R4: AmpereOne SymbolECC-64-14+2 99.98 % unbounded-fault correction with tags in ECC bits | G (round 6) | Not re-fetched |
| R5: one spare director core ~0.85 mm2 of 6.8 mm2 TD tile on X9 | A | TD tile size is the floorplan's x4 assumption |
| R7: IGZO tiers need a stronger code than SECDED (multi-level, seconds retention) | A/S | Kept tier tech says seconds retention; code strength not modelled |

## 4. Gap found in this audit: row hammer
- **Neither V1 nor R1-R7 names row-hammer protection for ZAM.** HBM3 already adds RFM/ARFM (G), and round 94 notes TDX "Ci" integrity covers RowHammer-class faults on Xeon only. Proposed: add **R8 = RFM/PRAC-class row-hammer management in the ZAM controllers**, every ZAM family. ~0 area (controller logic + DRAM counters, A). Pairs with H1 (row-grain activation changes the hammer pattern; S).

## 5. Trade-offs (up front)
- Every R item costs metadata bits; R2 poison and R4 symbol ECC compete with B1 memory tags for the same ECC/metadata budget (Q17). G.
- R5 lockstep halves the useful spare-core pool on small SKUs (Atom has 1 director core: no lockstep there). G (Francis card) / A.
- R6 retry adds latency on a fabric whose hop is ~2.6-2.9 ns; one retry ≈ one round trip. A.

## 6. Ranking
Kept at **1.05** (rank 37). HBM3 and UCIe show RAS of this kind is now baseline for stacked memory and chiplets, which supports 0.9 confidence; R8 is added inside the bundle without changing cost (~0 area). No change to rank_all.py.

## 7. What would have to come true
1. Francis answers Q17 (ECC + tag placement), which sets R2/R4 bit budgets. Open.
2. ZAM dies support ECS-in-self-refresh and RFM-class counters (HBM3 does). A.
3. IGZO tier code chosen after retention data. S.

> **Update (round 186):** PRAC costs 9.9 % performance and 18.5 % DRAM energy at NRH 1K (arXiv 2406.19094). R8 is ~0 area but **not ~0 cost**: ~35-40 W on ZAM at 20 TB/s (A). Re-specified as base-die activation counters coupled with H1. No re-rank. See round186/195-R1-R7-SECOND-PASS.md.
