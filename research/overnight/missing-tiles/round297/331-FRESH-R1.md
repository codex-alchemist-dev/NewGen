# 331 · Freshness pass, rank 27 (after the C9 drop): R1 (tail-aware radio batching)

**Item:** HWTD/LP Island gives the Killer S1 a "radio-awake" hint, so background traffic rides the radio tail that is already open instead of opening a new one. Standby saving about 3 mW of 18.9 mW. Confidence 0.6 (r118: OS Doze already batches, so R1's saving is incremental). Proposed only; Francis decides.

**Kept-decision check (first):** grep of origin/v2-docs docs (*.md) for rTWT, target wake, doze, coalescing and tail-aware batching finds nothing kept. Not covered.

**New since r231 (RRC_INACTIVE shortens the tail but does not remove it):**
- 3GPP Release 19 (5G-Advanced) specifies a low-power wake-up signal (LP-WUS): a separate very-low-power receiver listens for paging in idle/inactive states, so the main radio can sleep longer (EURECOM/arXiv 2507.10207, 2025; 3GPP TR 38.774).
- LP-WUS cuts the cost of *listening between* transfers. R1 cuts the *number of tails*. They stack rather than overlap: fewer, fuller tails plus cheaper sleep between them.

**Trade-off (up front):** if a Killer S1 V2 modem adopts LP-WUS, the idle floor drops, so R1's ~3 mW becomes a larger share of a smaller standby budget. The absolute saving is unchanged. Whether the S1 modem gets an LP-WUS receiver is a Killer S1 radio question for Francis, not part of R1.

**Verdict:** no re-score. R1 stays at value 1.20, now rank 27.

Sources: https://arxiv.org/html/2507.10207v2 ; https://www.eurecom.fr/en/node/4912032 ; r231 (Ericsson/Telia RRC_INACTIVE trial, telecoms.com, 2021)
