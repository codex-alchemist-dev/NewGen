# Eventide L0 cache, round 3 ("hyperspeed")

> **Status, Dec 18 2026:** Francis rejected all V2 proposals for now. Only items marked as his decisions stand; every other proposal and every coordinator ruling in this file is **REJECTED**. See [V1-AUDIT.md](V1-AUDIT.md).

Round 3 proposals for the L0. Speed items (H1–H7) are for UHP and DP. Efficiency items (E1–E3) are for UHE, which may skip power-hungry items but gets at least some new ones. Each item: what it does, benefit, cost, precedent, V1 and kept-V2 check, and locked-node flags. Proposals for the coordinator to card. Product voice.

## Summary

| # | Technology | Core | V1 / kept-V2 check | Flag |
|---|---|---|---|---|
| H1 | L0 arrays on a stacked SRAM tier above or below the decoders | UHP, DP | New | Ruled (proposed): SRAM-tier form under R2. Logic-on-logic parked |
| H2 | Frame-Time Lanes on the L0 read path | UHP, DP | Extends the Dec 16 Frame-Time Lanes decision | Decided (Francis, Dec 17): about 6% area on those paths |
| H3 | Wave-pipelined L0 array, two accesses per cycle | UHP, DP | New | Timing margin; needs a circuit check |
| H4 | Dual-path fetch on low-confidence branches | DP (idle fetch slots only) | New; related to kept LNEC ahead prediction | Decided (Francis, Dec 17): HWTD-gated, idle slots only |
| H5 | Fused macro-ops stored at fill | UHP, DP | New (no CPU page mentions macro-fusion) | Interacts with the µOP lines in Q1 |
| H6 | Second read port at core clock (replaces double-pump) | DP | New | Ruled (proposed) |
| H7 | Fetch-directed prefetch from the predictor | UHP, DP | Extends kept ahead prediction; distinct from I3 and Q6 (confirmed) | Prefetch energy |
| E1 | Drowsy ways under HWTD | UHE | New; uses 06E Vmin Ladder | Retention floor 0.30 V per 06E; overlaps the cold-state register rows |
| E2 | Predictive bank wake, with round-1 bank sleep, HWTD choosing | UHE | New; extends round-1 bank sleep | Ruled (proposed): keep both |
| E3 | Charge-recycling bitlines | UHE | Merged into Q7 | Ruled (proposed): one low-energy bitline item |
| Q3 | Way prediction | UHE, DP | Round 2 proposal | Unchanged |
| Q4 | Compressed L0 storage | UHE | Round 2 proposal | Unchanged |

## Speed (UHP and DP)

### H1. L0 arrays on a stacked SRAM tier (stacking rule R2)
- **What it does.** Moves the L0 arrays onto an SRAM tier stacked beside the decoders, so the decoder-to-L0 wires get shorter.
- **Benefit.** Shorter fetch wires. The 04A stacking note estimates wire delay at 50–100 ps per mm, so a shorter wire is a real cycle budget at 10 GHz. The size of the gain is not yet sized.
- **Cost.** Bond pitch and thermal path. Stacking rules say cooler SRAM sits under hot logic, one hot logic tier per footprint.
- **Precedent.** AMD 3D V-Cache; Intel Foveros Direct (cache die on logic); TSMC SoIC. All in the 04A stacking note.
- **Ruling (proposed, coordinator, Dec 17).** SRAM-tier form under R2. The logic-on-logic form is parked until process work settles, so no card.
- **Flag.** Rule R1 allows logic-on-logic only through CFET (S3), and the decoders are hot logic.

### H2. Frame-Time Lanes on the L0 read path
- **What it does.** Dirac-source lane cells on the L0 read path only, so the read reaches the UHP clock without raising the leakage of the whole core.
- **Benefit.** Faster L0 read on the critical path. Roster item 33 states the lane cells reach 6.5 GHz on P-core critical paths.
- **Cost.** About 6% added area on the paths where the cells sit. Lane leakage is about 5–15% of core leakage.
- **Precedent.** Roster item 33 (Dirac-source injection) and the Elementalist use on the V8 burst paths.
- **Decided (Francis, Dec 17).** Yes, on the L0 read path of UHP and DP, about 6% area on those paths. This extends his Dec 16 Frame-Time Lanes decision.
- **Check.** Francis's decision places Frame-Time Lanes on the Xe5 front end and the V8 burst critical paths (FRANCIS-DECISIONS, Dec 16). The L0 read on UHP is on the V8 burst path, so H2 fits inside that decision. It still extends the decided item to a new block, so it is flagged for Francis.

### H3. Wave-pipelined L0 array
- **What it does.** Two accesses share the array per cycle, with the second entering before the first finishes. Each access overlaps precharge and sense.
- **Benefit.** Doubles L0 bandwidth without a second port.
- **Cost.** The overlap needs timing margin at 10 GHz, and a wave-pipelined read is more sensitive to skew. Needs a circuit check before any figure.
- **Precedent.** Wave pipelining is a classic circuit technique. I did not confirm a specific SRAM paper by search; the precedent here is general, not cited.

### H4. Dual-path fetch on low-confidence branches
- **What it does.** On a low-confidence branch, fetch reads both target lines and the predictor picks late. Only idle fetch slots are used, gated by HWTD.
- **Benefit.** Removes the mispredict bubble on hard-to-predict branches.
- **Cost.** Extra L0 reads and fetch energy on every low-confidence branch. The benefit depends on how many of those branches are hard to predict.
- **Precedent.** Selective eager and dual-path execution: Klauser et al., polypath (ISCA 1998); Heil and Smith, dual-path instruction processing (1996); confidence estimation, Jacobsen, Rotenberg and Smith (MICRO 1996).
- **Decided (Francis, Dec 17).** Yes: HWTD-gated, idle fetch slots only.
- **Check.** Not in V1. Related to the kept LNEC ahead prediction, but a different mechanism.

### H5. Fused macro-ops stored at fill
- **What it does.** Compare-and-branch and load-and-op pairs are fused when the line is filled into L0, so decode is skipped for those pairs.
- **Benefit.** Fewer decode slots per instruction on hot code.
- **Cost.** Fusion logic at fill. Interacts with Q1's µOP lines, which must store the fused form.
- **Precedent.** Intel Core microarchitecture macro-fusion of compare-and-branch pairs, 2006 (AnandTech, "Smarter Decoding"; WikiChip MOP-Fusion). Re-checked by search per the coordinator's ruling.
- **Check.** No V1 CPU page mentions macro-fusion.

### H6. Second read port at core clock (replaces double-pump)
- **Ruling (proposed, coordinator).** A second read port on the L0 bank, at core clock. Replaces the double-pumped array.
- **What it does.** Two fetches read the L0 bank in the same core cycle, one per port.
- **Benefit.** Doubled read bandwidth on DP for four threads, without a 2× clock.
- **Cost.** Second-port area and wiring. Not sized.
- **Francis's current decision (not locked, Dec 17).** The second read port is on the 4-thread Sunset Cove build only. The 2-thread builds keep one port.
- **Why not double-pump.** DP max turbo is 5.2 GHz, so a double-pumped array runs at 10.4 GHz. That is the UHP V8 class, and the 10 GHz UHP burst is itself a V2 timing task. It is not feasible as stated.

### H7. Fetch-directed prefetch from the predictor
- **What it does.** The branch predictor runs ahead of fetch through a fetch target queue, and each predicted target line is prefetched into L0 before fetch reaches it.
- **Benefit.** Hides L0 misses on predicted paths.
- **Cost.** Fetch-target-queue storage, and prefetch energy on wrong-path predictions.
- **Precedent.** Fetch directed instruction prefetching, Reinman, Calder and Austin (MICRO 1999). Confirmed by search.
- **Overlap check.** Distinct trigger from I3 (HWTD, V8 window) and Q6 (profile hints). H7 is predictor-driven. It extends the kept LNEC ahead-prediction item rather than repeating it. Confirmed by the coordinator.

## Efficiency (UHE)

### E1. Drowsy ways under HWTD
- **What it does.** Idle L0 ways drop to a retention voltage under HWTD, keeping their contents, and wake when needed.
- **Benefit.** Cuts L0 leakage on idle ways without losing state.
- **Cost.** Wake latency; the drowsy level must stay above the SRAM hold voltage.
- **Precedent.** Flautner, Kim, Martin, Blaauw and Mudge, "Drowsy Caches: Simple Techniques for Reducing Leakage Power" (ISCA 2002). Confirmed by search.
- **Ruling (coordinator).** The retention floor is 0.30 V, per the 06E notes. No lower floor is assumed.
- **Check.** The 06E Vmin Ladder steps hot arrays at 0.20, 0.25 and 0.30 V. Overlaps the cold-state and pulse-latched register rows in the Lunar Eclipse notes.

### E2. Predictive bank wake
- **What it does.** Only the L0 bank the predictor points at is powered for the next fetch; the rest stay off.
- **Benefit.** Lower L0 power on UHE, using the predictor the core already has.
- **Cost.** A mispredicted bank needs a fast wake. Round 1's bank sleep used body-bias wake, which is in the microsecond range, too slow for this, so E2 needs a clock-gate-level wake for banks that are on the predictor's path.
- **Ruling (proposed, coordinator).** Keep both. A fast clock-gate wake for the predicted bank, and body-bias sleep for long idle, with HWTD choosing between them.

### E3. Charge-recycling bitlines
- **What it does.** Bitline charge from one access is reused by the next instead of being dumped to ground, cutting bitline energy per read.
- **Benefit.** Lower read energy on the UHE L0.
- **Cost.** Extra control circuitry and a slower precharge.
- **Precedent.** Charge-recycling SRAM and register files, ISLPED 2007 (the USC CS-RegFile paper). Confirmed by search by title and venue.
- **Ruling (coordinator).** Merged into Q7 as one low-energy bitline item.

## Carried from round 2 (unchanged)
- Q3 way prediction (UHE, DP). Q4 compressed storage (UHE).

## Locked-node flags (summary)
- **04A:** H1 (SRAM tier, R2), H2 (Frame-Time Lanes, roster 33), H3, H6 (rejected as stated), H7 use 04A logic and SRAM.
- **06E:** E1 uses the Vmin Ladder; E3 and Q7 touch the 06E bitlines.
- **Stacking rules:** H1 in its logic-tier form would breach R1. The SRAM-tier form is in R2.

## Open items

- H1 logic-on-logic form: parked until process work settles.

## Sources
- Reinman, Calder, Austin, "Fetch Directed Instruction Prefetching," MICRO 1999.
- Flautner, Kim, Martin, Blaauw, Mudge, "Drowsy Caches: Simple Techniques for Reducing Leakage Power," ISCA 2002.
- Klauser, Paithankar, Grunwald, "Selective Eager Execution on the PolyPath Architecture," ISCA 1998.
- Jacobsen, Rotenberg, Smith, "Assigning Confidence to Conditional Branch Predictions," MICRO 1996.
- Charge-recycling SRAM register file, ISLPED 2007.
- V1: Intel/Eventide CPU pages (Sunset Cove max turbo 5.2 GHz); HWTD page.
- V2: nodes/04A/STACKING.md (R1, R2, S1 to S3); nodes/04A/TECH-ROSTER.md (item 33); FRANCIS-DECISIONS.md (Frame-Time Lanes, Dec 16); nodes/06E/LOW-VOLTAGE-0.2V.md (Vmin Ladder); Lunar Eclipse v2-notes (ahead prediction, cold-state rows); Sunset Cove v2-notes (5.2 GHz).
