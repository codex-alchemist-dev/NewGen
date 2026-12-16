# Round 238: R1-R7 (+R8) third pass (RAS bundle)

Item: R1-R7, rank 37, value 1.05, conf 0.9. Second pass: round186/195.

## Movable assumption
r186: R8 (row-hammer management) costs ~10 % performance and ~18-21 % ZAM energy if done JEDEC-PRAC style, and moving the counter work off the array's critical path recovers most of that (S). If no design recovers it, R8 clashes with Francis's reliability rule (project notes, 16 Dec): **nothing that costs performance, efficiency or meaningful area**.

## Fresh source (G, preprint)
Nazaraliyev et al., "PRACtical: Subarray-Level Counter Update and Bank-Level Recovery Isolation for Efficient PRAC Rowhammer Mitigation" (arXiv 2507.18581, Jul 2025), abstract fetched:
- +8 % performance on average (up to 20 %) and -19 % energy versus the state-of-the-art PRAC approach.
- A centralised increment circuit, subarray-level counter update, and bank-level recovery isolation.
- Performance attacks degrade the system by <6 %.

## What it changes
- Moving counter updates off the per-row precharge path recovers most of PRAC's ~10 % / ~18 % cost (A: the baselines are not identical). That supports r186's base-die-counter rule (S -> A/G for direction).
- **Francis's reliability rule now applies.** R8 is only acceptable in a form with ~0 runtime cost. Proposed: base-die counters (array timing untouched) plus bank-level isolation, so only the attacked bank pays during recovery. Normal workloads see no tRC change.
- Also check against the same rule: R5 "lockstep HWTD root director" is a twin. Francis allows twins only at choke points (comb laser, regulator phase, PLL, fibre port). The HWTD root is arguably a choke point, but that call is his. Flagged, not changed.
- No re-rank. Conf stays 0.9.
