# Round 188: B4=U1+T1+F1 second pass (UWB + Thread + NFC on the Killer S1)

> **Update (round 240):** Third pass: P802.15.4ab-D04 entered IEEE SA ballot in Feb 2026 (LB227 91.89%). Approval by Dec 2026 is unconfirmed. U1 is built 4ab-ready to D04 and ships 4z + FiRa. No re-rank. See round240/268-B4-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 39, value 0.94, conf 0.8 (unchanged since r131).

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for UWB, ultra-wideband, NFC, 802.15, Matter and Thread-as-radio (see the grep output in this round's log). Results match r131: the S1 is "Wi-Fi 7, Bluetooth 6.2 and 5G cellular with SONAR presence sensing". There is no UWB, Thread or NFC. G.

## New evidence
- **FiRa Consortium** (BusinessWire, Oct 21 2025; FiRa release PDF Sep 2025):
  - FiRa will update its specifications with "new features being introduced in the **forthcoming** IEEE 802.15.4ab standard", "building upon FiRa's existing IEEE 802.15.4z features to **ensure backward compatibility**", and "adding sensing capabilities".
  - Neither document gives an approval date or a certification timeline. G.
- Combined with r131's PAR extension (IEEE 15-25-0378, 2025), 4ab was still not published as of the last dated source (Oct 2025). Its status in Dec 2026 is not confirmed (A).

## What it changes
- r131's rule ("ship U1 as 802.15.4z, FiRa-certifiable, with a 4ab upgrade path") is now **the industry's own path**: FiRa is layering 4ab on 4z for backward compatibility. The rule moves from A to G.
- U1's sensing (presence and environment mapping) is the 4ab feature FiRa names. It stays framed as near-field centimetre sensing **next to** V1 SONAR, never as a SONAR fix (r131 rule).
- **No re-rank.** The 4ab delay was already priced into r131's confidence, and the new source confirms the mitigation rather than changing value.

## Rule (proposed, unchanged in substance)
- U1 ships as 4z + FiRa ranging, with 4ab sensing and narrowband assist added through firmware or a respin once FiRa certifies it.
- T1 Thread is shared with the 2.4 GHz front-end and acts as a border router only on charger.
- F1 NFC keeps its payment SE in the PSM (EMVCo burden shared with B5).

## Still open
- 4ab publication status in late 2026.
- Atom 12x10 mm package fit (~3-4 mm2 of S1 additions).
