# SoRT V2 open questions (for the coordinator)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Each has a recommendation. None is decided.

**Q1. Does one SoRT die = one cluster?** V1 prints one 7.2 mm² die with ×1/×2/×4 clusters by tier; N2 (Francis, Dec 16) set four dies as two 2-high stacks on X9, based on a floorplan note that read V1's four clusters as four dies. *Recommendation:* read it as one cluster per die on every tier: Core 500 = 1 die; Atom, Atom Ultra, Core i500, Core Ultra = 2 dies side by side (14.4 mm² fits the 18 mm² base); Xeon 500 = 4 dies as N2's two 2-high stacks. N2 stands as decided and V1's "7.2 mm² die" stays true on every SKU. With S4, "cluster" becomes "die of sound cores".

**Q2. Atom tier.** V1 gives phones ×2 (twice Core 500) and they have no Kache Kore. *Recommendation:* keep ×2 for Atom Ultra; ask whether Atom 500 should match Core 500 (×1). S5's on-die cache gives Atom's BLAS a home either way.

**Q3. Break V1's "One cache. One exception."?** *Answered Dec 17: Francis chose "Go to ~85×" (R4 + Atom 1 MB store favoured, still proposed; see round-2-energy.md §9a).* S4 needs S5 (a ~4 MB treelet cache per die). This changes a stated V1 principle. *Recommendation:* yes; the new line can be "Each die keeps the neighbourhood; the world stays in bLLC." Francis's call.

**Q4. Headline numbers.** S4 gives about 100× V1's ray budget at V1's TE power (estimate). *Recommendation:* hold any headline until the ~20 pJ/step figure is checked (a CACTI-style SRAM read plus box-test energy estimate scaled to 04A).

**Q5. Who owns AcoustX and Sonoral V2?** S10 (multi-listener, hearing queries) and S8 (64-sample blocks) need spec changes; the V2 doc tree has audio/sonoral.md and audio/acoustx.md. *Recommendation:* this thread covers Sonoral and AcoustX as SoRT's implementation and API, unless Francis wants them separate.

**Q6. Cross-thread with Klangkerne V2.** S7 (decay envelopes into the FDN), S8 (64-sample convolution), S11 (runtime Tiefton feed) and S12 (mics) need the Klangkerne thread to agree. *Recommendation:* coordinator relays S7, S8, S11, S12 to that thread.

**Q7. V1 arithmetic fixes.** LUT is 1 KB, not 8 KB; 412 mW peak and "~118 mW" only fit one cluster; "22 ray-steps per 9 ns" vs 96M steps/s; 6.5 vs 6.4 ms. *Recommendation:* log in the page-fix list; V2 numbers replace them anyway.

## Coordinator rulings (Dec 17, coordinator, not Francis)
- **Q1:** agreed, one cluster per die. Recorded as proposed, for Francis's report.
- **Q3:** Francis's call; S5 stays proposed.
- **Q4:** ~20 pJ per step (plausible range 10–30 pJ on 04A/06E-class logic) and ~100× rays at V1 power both hold. Both are labelled estimates.
- **Q5:** no. This thread stays on SoRT; Sonoral and AcoustX are not assigned. S10's API side (multi-listener, hearing queries in AcoustX) is out of scope here; only the SoRT hardware side stays.
- **Q6:** exact questions for the Klangkerne thread were sent to the coordinator.
- **Parking S11–S13:** confirmed.

## Klangkerne V2 thread items (via coordinator, Dec 17)
- **K4 (zero-delay partitioned convolution):** no change to SoRT's handoff rate or format (one parametric IR per block). Proposed addition: SoRT flags per block which tap range changed (early, late, or both) so Klangkerne re-transforms only the affected partitions. Cost: a few bits per block in the IR Assembler. Proposed.
- **K8 (Room Fit):** (a) virtual scenes: Klangkerne reads SoRT's .ablx proxy in place in bLLC; (b) real room: Klangkerne owns measurement and fit. **Fixed (Dec 17, Klangkerne V1 check):** Sonoral says "SoRT never arbitrates: its scheduling domain is the audio block, alone, always." So SoRT traces candidate rooms only when no AcoustX title holds SoRT, never alongside live audio; otherwise the fit runs on Klangkerne's Klang Cores. This replaces parked S12; the room-capture idea lives with Klangkerne. Proposed.
- Conflicts #3 (412 mW vs 420/840 mW) and #5 (LUT 1 KB, not 8 KB) are to be listed the same way on both threads.
