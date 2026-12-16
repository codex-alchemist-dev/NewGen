# Round 240: B4=U1+T1+F1 third pass (UWB + Thread + NFC on the Killer S1)

Item: B4, rank 39, value 0.94, conf 0.8. Second pass: round188/197.

## Movable assumption
802.15.4ab status (r188: "not published as of Oct 2025; Dec 2026 status A"). If 4ab were badly stalled, the "4z now, 4ab upgrade" path would weaken. If it were approved, U1 could ship 4ab-native.

## Fresh source (G)
IEEE 802 LMSC list, Clint Powell (802.15 WG chair), 2 Feb 2026: "Conditions Met for LMSC Conditional Approval to Start SA Balloting of P802.15.4ab-D04". Recirculation LB227 closed 8 Jan 2026 at 91.89 % approval; "SA Balloting of the P802.15.4ab draft P802.15.4ab-D04 will now be initiated." A RevCom package was posted. No approval or publication date is given.

## What it changes
- 4ab entered SA ballot in Feb 2026 (G). Whether RevCom approved it by Dec 2026 is not confirmed (A). Typical SA ballot to RevCom is several months, so approval in 2026 is plausible but unverified.
- Rule unchanged and firmer: U1 ships 4z + FiRa, 4ab-ready in silicon (the D04 PHY is now stable), with 4ab sensing switched on by firmware once FiRa certifies it. Building the radio to D04 is low risk at 91.89 % approval.
- Reliability rule (Francis, 16 Dec): no twins or derating involved; ~3-4 mm2 of S1 additions is the only area question (Atom fit, still open). Compliant. A.
- No re-rank. Conf stays 0.8.
