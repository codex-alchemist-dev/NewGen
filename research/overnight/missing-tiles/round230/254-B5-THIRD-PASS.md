# Round 230: B5 third pass (integrated SIM in the PSM)

Rank 27, status E (extends V1 Killer S1 5G). Research only, proposed; Francis decides.

## The assumption that could move
r174 cut confidence to 0.85 because no consumer phone ships iSIM; the proposed rule is iSIM primary plus eSIM profile support from the same PSM TRE (and a discrete eUICC footprint where needed). If even eSIM adoption on phones were stalling, the whole "SIM in silicon" direction would weaken.

## New evidence
- GSMA (1 May 2026), "eSIM mass market deployment moves from forecast to fact": GSMA Intelligence puts global **eSIM smartphone penetration at 5 % at end-2025, 10 % by end-2026**, doubling again in 2027; eSIM smartphone connections expected to outnumber removable SIMs by 2030; ~73 % of operators have launched commercial smartphone eSIM. **iSIM is not mentioned.**
- Searches for a commercial iSIM phone in 2026 return only the 2022-2023 Qualcomm/Thales/Vodafone demos and certification.

## What changes
- Confirms r174's split: the operator-facing format that is scaling fast is eSIM (SGP.22 consumer), while iSIM in phones is still not commercial. B5's "both formats from one PSM TRE" rule is the right hedge; carrier support for eSIM profiles is now near-universal (73 % of operators), so the eSIM profile path is the one that will actually be used at launch.
- Proposed wording: B5 = "embedded SIM function inside the PSM, presented as eSIM (GSMA SGP.22) today and iSIM where operators support it".

## Verdict
- Confidence kept at 0.85. Rank 27 holds; top 10 unchanged.
