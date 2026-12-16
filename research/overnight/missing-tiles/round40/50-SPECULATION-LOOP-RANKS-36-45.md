# Round 40: speculation loop on ranks 36-45, plus the ECC reconciliation

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `ecc_budget.py` / `.out` ((A) = assumption).
Items not looped before: R1-R7, P3, H1, B4, PH1, DSP3, CAM1 and A5. R2 is new in round 26 and C5 was merged in round 35, so neither is looped here.

## R1-R7 RAS bundle vs B1 tags: the round 33 conflict was too pessimistic
- **Round 6 already found the precedent.** AmpereOne keeps memory tags *in* the ECC bits and still corrects whole-chip faults: SymbolECC-64-14+2, "99.98 % unbounded-fault correction even with tags in the ECC bits" (arXiv 2511.17773, verified in SOURCES-VERIFICATION).
- **Why round 33 got it wrong.** Round 33 assumed only 64 spare bits per 64 B line (12.5 %, DDR5-like). Under that budget, chipkill + tags + MAC did not fit.
- **My reading of the notation (A).** 64 data bits + 14 check + 2 tag bits is 25 % redundancy, or 128 spare bits per line. That holds 112 chipkill-class check bits + 16 tag bits exactly.
- **Cost.** At fixed raw dies, usable ZAM falls ~10 % (2,048 → ~1,843 GB). Alternatively, keep 2 TB usable with ~11 % more raw bits per stack.
- **P1's MAC stays in its own table**, as round 33 proposed, so it never competes for ECC bits.
- **Question 17 is re-framed:** chipkill-class ZAM with tags in the ECC bits is possible (AmpereOne precedent, G). The choice is the ~10 % capacity cost (or ~11 % more raw bits). The cheaper option is SEC-DED-class ECC with tags at 12.5 %, and with no chipkill.
- R1-R7 stays E (FOveros 2.0 V2 lane spare map covers R5 sparing).

## Other items
| Item | Overlap found | Status |
|---|---|---|
| P3 HNPU partitions as HWTD cores | complements tile-tech T2 Dispatch Ledger and N2 Draft & Verify; fits the "scalability through cores" principle | stays E |
| H1 ZAM row-grain activation | no tile-tech equivalent (Z2 refresh steering and Z7 class-of-service are different jobs) | stays N |
| B4 UWB + Thread + NFC | complements tile-tech W3 (round 35) and REACH-DOWN R10 (round 36) | stays N |
| PH1 phone budget inside V1 Connected Standby | extends V1 Connected Standby by its own definition; complements tile-tech R4-4 | N → **E** |
| DSP3 display-pipe scaler/colour engine | complements tile-tech DS1 Puretone Mapper and 2DKR K5 linear-light composition | stays N |
| CAM1 in-chassis camera ports | complements tile-tech I1; XB4 Hexa video depends on it (round 39) | stays N; value up |
| A5 DLB inside the HWTD | V1 lists DLB on the Xeon SKU pages; complements tile-tech C1 Hardware Task Rings | N → **E** (extends V1 DLB) |

## Net effect
- Question 17 is re-framed: chipkill + tags is feasible at ~10 % capacity.
- Two re-labels, N → E (PH1, A5).
- CAM1's value goes up because XB4 now depends on it.
