# 346 · Freshness pass, rank 38: PH1 (phone-tier budget inside V1 Connected Standby)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** hold a phone-class standby budget (~10.5 mW, r132) inside V1's Connected Standby, so a sleeping Eventide device drains like a phone. Proposed only; Francis decides. Confidence 0.7 since r241 (measured 5G module DRX 21.9-34.8 mW vs the 6 mW assumed).

**Kept-decision check (first):** Francis kept "every chip idles below 1 W" with fully dynamic power (FRANCIS-DECISIONS.md l.11, l.20). That is an idle (screen-on, nothing running) ceiling about 100x above PH1's standby target, so it does not cover PH1. The new memory V2 notes record ZAM idle today at ~6.4 W, mostly refresh, against V1's 0.5 W Supersaver floor (NOTES.md l.110). That is PH1-Z's problem (ZAM sleep refresh), and PH1 depends on it being solved. Not covered.

**Freshness, a new link inside this research:** the largest line in PH1's budget is modem DRX. r297 found 3GPP Release 19's low-power wake-up signal (LP-WUS), where a tiny separate receiver listens for paging so the main modem can sleep (arXiv 2507.10207). LP-WUS is aimed at exactly this idle/inactive paging power. If the Killer S1 cellular path adopts an LP-WUS receiver, the cellular-attached target becomes reachable again; without it, r241's doubt stands. Wi-Fi-only and LP-tier budgets are unaffected.

**Trade-off (up front):** LP-WUS needs network support as well as a device receiver, so it helps only where operators deploy Rel-19 features.

**Verdict:** no re-score; conf stays 0.7 until the S1 LP-WUS question is answered. PH1 stays rank 38. The S1 LP-WUS question (from r297) now covers both R1 and PH1.

Sources: origin/v2-docs FRANCIS-DECISIONS.md l.11, l.20; eventide/memory/NOTES.md l.110; https://arxiv.org/html/2507.10207v2 ; r241 (Jorke/Schippers/Wietfeld, IEEE CCNC 2025)
