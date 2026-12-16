# Sunset Cove (DP) V2 notes

Running notes for the Sunset Cove V2 design thread. Kept and Proposed items only. Product voice. No page plans. Nothing here is decided unless it is under **Kept** and marked with the approving source.

## V1 framing (verbatim from Intel/Eventide/CPU/SunsetCove/index.html)

- Tagline: "The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it."
- Breadcrumb: "Compute Tile · Intel 04A · DP Core · Architecture Deep Dive"
- Hero labels: "Intel 04A · 0.4nm-class GAA", "P-SMT · 2T Per Core · Returns", "10-Wide Decode — Widest On-Chip", "720-Entry ROB", "20 Disjoint Execution Ports", "No V8 HyperBOOST"
- Hero stats: "+38% IPC Over PTL P-Core" (highest IPC in lineup), "10W Decode Width" (widest on-chip), "720 ROB Entries" (deepest OOO window), "+92% MT Throughput vs PTL" (P-SMT · 2T · disjoint ports)
- Design philosophy: "The Sunset Cove Dense Performance core takes the opposite architectural bet from the UHP Solar Eclipse… Sunset Cove maximizes IPC — instructions per clock cycle — across every execution unit in the design."
- SMT section: "P-SMT uses disjoint execution port allocation… Each thread is assigned a dedicated subset of the 20-port execution array. There is no runtime arbitration between threads for port access, no contention latency, and no head-of-line blocking."
- Scenario card: "P-SMT Always Active — Unlike prior SMT implementations, P-SMT does not degrade single-thread performance due to disjoint port allocation. Both threads can run simultaneously at full execution width."
- Gen-on-gen block: "+38% IPC (single-thread), +92% MT throughput, +92% Perf/W (multi-thread), +44% ROB depth increase, +2.4× L2"
- Full spec (V1): base 2.1 GHz, max turbo 5.2 GHz, 2 threads per core, decode 10-wide, ROB 720, 20 ports, L0 128 KB, L1 256 KB, L2 6 MB, no V8 HyperBOOST, TD class 2 (IPC-Bound MT), AVX-512, AMX, VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE.
- Execution split (V1): per thread, 4 integer ALU, 2 FP/vector, 2 load, 1 store, 1 AGU = 10 ports per thread.

## Facts from the SKU pages (Intel/Eventide/SKU/*)

- DP per Compute Tile: 2 (U3, I3), 4 (U9, I5, I7 and U9-597V), 6 (X7, X9), 8 (I9). Families U5, U7 carry 2; I9 carries 8.
- X9-599HKX: 4 tiles, 24 DP total (6 per tile), 96 MB L3 total at V1 (12 MB per tile).
- DP base/max turbo is 2.1 / 5.2 GHz on every SKU page that states it.
- Node on SKU pages: "Intel 04A (0.4nm-class GaNSi GAA)". The core page says "0.4nm-class GAA". The two differ.

## Decided (do not re-propose)

- **Decode: 4×4 clustered, 16-wide; clusters split across the 2 SMT threads (8-wide per thread).** Keeps DP the widest core. Source: coordinator relay, Dec 16 (from the Elementalist V2 thread's kept list).
- **Caches: DP L0 instruction-side buffer 128 KB (V1 size); DP L1 512 KB (V1: 256 KB); DP L2 6 MB unchanged.** Source: Francis, Dec 16 (FRANCIS-DECISIONS.md, CPU caches entry).
- **Tile L3 24 MB per Compute Tile (X9 = 96 MB).** Source: Francis, Dec 16. This changes the tile, so it is recorded here for the DP path; it is not a DP-core item.
- **Power and clocks fully dynamic; every chip idles below 1 W.** Source: Francis, Dec 16. Applies to DP through AFFINITY and HWTD.
- **HWTD = scalable director cores.** Source: Francis (FRANCIS-DECISIONS.md).

## Proposed (awaiting coordinator ruling)

- **P1. Per-thread HWTD telemetry counters.** Per thread: ROB occupancy, busy cycles per port group, L0 hit rate, decode-cluster busy. Counters only, no datapath change. Basis: Francis wants sensors across the chip so HWTD has more information, with sensing shared as HWTD telemetry. Counter count and area not yet sized.
- **P2. Idle-sibling port release.** When one SMT thread is parked, its ports open to the active thread. Gating only. Depends on finding 1 below: it only matters if V1's fixed 10/10 split holds when both threads are live.

## Open questions for the coordinator

1. **P-SMT single-thread wording.** V1 says P-SMT "does not degrade single-thread performance" and gives each thread a fixed 10 of 20 ports. If a lone thread cannot use all 20 ports, single-thread throughput is capped at 10 ports and the wording is wrong. Which is the intent?
2. **Node label on the core page.** "0.4nm-class GAA" (core page) versus "0.4nm-class GaNSi GAA" (SKU pages). Node headline is locked; check which string the locked node text uses.

## Parked (fail the no-cost rule as written; need Francis's call)

- **Decode-cluster power gating** under HWTD. Efficiency gain at low load. Cost: wake latency (perf) and gate area. Would need the 128 KB L0 buffer to hide the wake.
- **Thread-tagged branch predictor entries.** Lets two threads share predictor state without a flush. Cost: tag bits (area). Lunar Eclipse V2 already uses domain-isolated predictor state (kept there), so the DP version would be the same idea.

## Mapped from approved decisions (not new items)

- **ECC and scrub on DP arrays** (ROB, rename, L0, L1, L2) follow the approved 04A soft-error decision: "ECC and scrub on memories, upset counters to HWTD telemetry, DICE-style hardened latches only at HWTD director state, regulator control and clock/PLL control." DP has no HWTD director of its own, so no DICE latches are added here.

## Ruling (coordinator, Dec 16 18:34 UTC)

- Finding 1 resolved: V1's "full execution width" is read as true. A lone thread gets all 20 ports when its sibling is parked. **P2 is the mechanism that delivers that claim.** It is an addition, not a correction.
- P1 approved. Findings 2 to 4 accepted as written.
- Scope: the no-cost rule covers reliability and security add-ons only. This is a V2 microarchitecture pass. Each item below gives gain, area and power cost, and precedent, for the coordinator to weigh.

## Proposed: microarchitecture pass (awaiting coordinator)

Figures marked "est." are first estimates to be sized, not measured. Gains are relative to V1 DP.

- **A1. Predictor upgrade: TAGE-class branch predictor with longer global history.** Gain: fewer branch mispredicts on IPC-bound code, which is the DP's core case. Area: larger tagged tables, est. low single-digit % of core area. Power: more lookups per branch, est. small. Precedent: TAGE (Seznec and Michaud, 2006), in most current high-end cores. Pairs with the ahead-prediction item kept on Lunar Eclipse (+4.4% IPC geomean at ~1.5× energy per prediction, ISCA 2025), so the same trade applies here.
- **A2. Load address and value prediction, domain-isolated (reuses the Lunar Eclipse kept design, same predictor state split per domain).** Gain: shorter load-to-use chains in pointer-chasing and interpreter code, which the DP's "runtimes and scripting" scenario depends on. Area: small predictor tables. Power: replay cost on mispredicts. Precedent: Apple M2+ (address), M3+ (value); SLAP and FLOP (2025) set the isolation rule.
- **A3. Memory renaming at rename (reuses the Lunar Eclipse kept design).** Store-to-load forwarding without going through the load pipe. Gain: lower latency on stack and spill traffic. Area: rename-side table, est. small. Precedent: AMD since Zen 2.
- **A4. Third load port per thread (2 to 3).** Gain: load-heavy loops, the main limit once the 16-wide front end is fed. Area: one more AGU and load-queue slice, est. a few % of the back end. Power: higher peak, est. small at average load. Precedent: Golden Cove runs three load ports (public).
- **A5. Retire width 16, to match 16-wide allocate.** Gain: removes a retire bottleneck when both threads commit together. Area: commit logic. Precedent: Skymont retires 16-wide from 9-wide decode (the Lunar Eclipse note cites this).
- **A6. Stride and IP-based prefetch, tagged per thread.** Gain: L2 misses on regular streams are fetched ahead. Area: small tables. Power: prefetch traffic. Precedent: Intel IP-stride prefetcher (public optimisation manual).
- **A7. Back-gate leakage trim on idle decode clusters (ties to the approved 04A dynamic back gate, 0.3 to 0.5 V swing).** Gain: cuts leakage of an idle cluster without losing state. Wake time is in the microsecond range for body bias, not the ns range of a clock gate. Area: back-gate routing, no added logic. Power: the saving applies only while the cluster stays idle. Precedent: forward and reverse body bias on FD-SOI.
- **P2 (addition, from the ruling). Idle-sibling port release.** When one SMT thread parks, its 10 ports open to the active thread, so one thread runs at full width (20 ports). Gain: single-thread IPC when the sibling is idle. Area: gating only, est. negligible. Power: no added power at steady state.

## Parked, with numbers (for coordinator weighing)

- **Decode-cluster power gating (under HWTD).** Break-even idle time is T_be = E_wake / P_leak_saved. The inputs are the per-cluster wake energy and leakage. Both come from a McPAT or CACTI run on the DP front end, which the v2-toolbox provides, but not yet run. Wake latency for a full power gate is est. tens to hundreds of cycles, so the 128 KB L0 would need to cover it. Next step: size both numbers and take an idle-time histogram from a DP-representative trace. Not run yet.
- **Thread-tagged branch predictor entries (no flush between threads).** Cost: tag bits, est. a small fraction of predictor area. Gain: avoids a flush on thread switch. Parked because it adds area without a measured gain.
