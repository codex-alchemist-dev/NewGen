# Round 186: R1-R7 (+R8) second pass (RAS bundle)

> **Update (round 238):** Third pass: PRACtical (arXiv 2507.18581) recovers +8% perf / -19% energy over PRAC via subarray-level counters and bank-level recovery isolation, supporting base-die counters. Under Francis's Dec 16 reliability rule (no performance/efficiency cost), R8 must be the ~0-runtime-cost form; the lockstep HWTD root twin is flagged for his choke-point call. No re-rank. See round238/265-R1-R7-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 37, value 1.05, conf 0.9. Status E (FOveros 2.0 lane spare map covers the lane-sparing part). r130 added **R8 = RFM/PRAC-class row-hammer management in the ZAM controllers** at "~0 area".

## V1 re-check
r130's grep stands (ECC inline on the hub; Run Sure MCA recovery, mirroring and rank-sparing on Xeon SKU pages only; no scrub, poison, chipkill, retry or row hammer). No V1 page has changed since. G.

## New evidence: PRAC overheads (G)
"Understanding the Security Benefits and Overheads of Emerging Industry Solutions to DRAM Read Disturbance" (arXiv 2406.19094v3, ETH SAFARI):
- PRAC (JEDEC DDR5 update, April 2024) keeps a per-row activation counter. A back-off signal forces RFM.
- Overheads at today's threshold NRH = 1K: **9.9 % (max 13.1 %) system performance, 18.5 % (max 22.7 %) DRAM energy**.
- NRH = 64: 11.8 % / 20.8 %. NRH = 20: 84.7 % performance and **13x energy**.
- Much of the cost comes from longer tRP/tRC (counter update on precharge) plus preventive refreshes.

## What it changes
- **r130 understated R8.** "~0 area" is still right, but R8 is **not ~0 cost**: a JEDEC-style PRAC on ZAM would cost ~10 % performance and ~18-21 % of ZAM energy. At the kept 192 W (20 TB/s) that is **~35-40 W**, the same size as H1's ~36 W saving. A (applying DDR5 ratios to ZAM).
- That makes **H1 and R8 coupled**. Grain-select halves nothing about counter updates, but fewer, smaller activations (H1) mean fewer counted activates on streaming traffic, and the ZAM base die can hold the counters (no tRC penalty in the array). S.
- **No re-rank.** Bundle cost (1.5) is die and design effort, which R8 still barely adds to. The runtime overhead lands as a trade-off, not a value change, and it applies to every DRAM-class memory, so leaving it out is not an option for a 2 TB part.

## Rule (proposed, replaces r130's bare R8)
**R8 = base-die activation counters.** The ZAM logic base die tracks per-row (or per-subarray) activations and issues targeted refresh itself, so:
- the DRAM array's tRP/tRC stay unchanged (PRAC's main cost);
- the counters sit next to H1's grain-select logic, which already sees every activate;
- the threshold is set per ZAM die from test data and stored in the PSM-signed config.

Precedent direction: PRACtical (arXiv 2507.18581, title only, not fetched) moves counter updates to the subarray level.

## Still open
- The ZAM row-hammer threshold (no V1 data).
- Whether Francis wants R8 always-on or threshold-adaptive.
