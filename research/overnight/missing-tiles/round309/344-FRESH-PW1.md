# 344 · Freshness pass, rank 36: PW1 (dual-EPR input aggregation)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** combine two USB PD EPR inputs (2 x 240 W) into one laptop, framed since r187 as dock-side dual-port aggregation, "based on ROG Flux power allocation" (r239). Upstream of the kept per-island regulators; platform-power owner is open question 5 in FRANCIS-QUESTIONS.md. Proposed only; Francis decides.

**Kept-decision check (first):** no EPR, USB PD or 240 W text in origin/v2-docs docs (only on-die backside power delivery, a different thing). Not covered.

**Freshness since r239 (Aug 2026: no shipping two-input aggregation; ROG Flux per-port budget):** no new USB PD revision above 240 W found; the latest coverage still treats 240 W EPR as the ceiling. The EU common-charger rule for laptops took effect on 28 Apr 2026, making USB-C the baseline for laptop charging (Altium). That widens the pool of EPR chargers PW1 can draw from but adds no aggregation precedent.

**Trade-off (up front, unchanged):** on a 2 kW docked X9 even 480 W of USB-C is a small share; PW1 matters for undocked and travel use on 176 W-class SKUs, which is why reach stays 3.

**Verdict:** no re-score. PW1 stays rank 36.

Sources: r239 (Engadget 31 Aug 2026; Notebookcheck ROG Flux 24 Aug 2026); https://resources.altium.com/vi/p/after-eu-laptop-charger-deadline-usb-c-becomes-design-baseline ; https://plugable.com/blogs/news/what-is-240w-usb-extended-power-range-epr
