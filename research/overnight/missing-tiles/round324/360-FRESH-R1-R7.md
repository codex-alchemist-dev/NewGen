# r324 — Freshness pass, rank 46: R1-R7 (RAS bundle)

Note: R1-R7 here is the RAS bundle (row 21), not the radio item R1 (tail-aware radio batching, row 52), which r297/r311 already covered.

**Status:** extension. Most of the bundle is already kept (r264): ECC + scrub on IGZO/ZAM/SRAM with upset counters to the HWTD covers patrol scrub and Kache ECC; HWTD spare director cores + DICE latches cover the lockstep-root role (R5 withdrawal remains a Francis question); the FOveros 2.0 lane spare map covers link sparing. Fresh grep of v2-docs: no "poison", "chipkill", "SDDC", "lockstep" or "patrol" anywhere; memory/NOTES.md l.71 lists related ZAM items only. So the two remaining new pieces are unchanged: **poison containment** and **chipkill-class ZAM ECC**. Proposed, Francis decides. No re-score (value 0.60).

## Trade-off first
Chipkill-class (symbol) ECC on ZAM needs more check bits per access or wider codewords than plain SECDED, which costs ZAM capacity or bandwidth, and Francis's reliability rule forbids anything that costs performance or meaningful area. The route that fits the rule: strong codes only where a whole-die or whole-channel failure would otherwise lose data, decoded off the fast path (fast-path detect, slow-path correct). Poison containment is near-free logic (a poison bit carried with the line, so one bad line kills one task, not the machine).

## What is new
- **arXiv 2512.18152 (Dec 2025), "Making Strong Error-Correcting Codes Work Effectively for HBM in AI Inference":** argues strong ECC on HBM can be made cheap enough for inference work. It directly supports the "strong code without a speed cost" route above. I have only the title and abstract-level view; no figures claimed.
- **Semiconductor Engineering, "RAS and Telemetry in HBM4 for Data Centers":** HBM4 adds RAS and telemetry hooks; this matches the kept HWTD upset-counter path and the aHBM base-die telemetry noted in r320.

## Effect on R1-R7
Unchanged score. The two remaining pieces now have 2025-26 HBM precedent; frame the ZAM code as "fast-path detect, slow-path correct" to meet the no-performance-cost rule.

Sources: https://arxiv.org/abs/2512.18152v1 ; https://semiengineering.com/maximize-uptime-and-improve-tco-ras-and-telemetry-in-hbm4-for-data-centers/ ; origin/v2-docs eventide/memory/NOTES.md l.71 ; rank_all.py row 21 (r264 comment).
