# Sunset Cove (DP) V2 notes

Running notes for the Sunset Cove V2 design thread. Kept and Proposed items only. Product voice. No page plans. Nothing here is decided unless it is under **Kept** and marked with the approving source.

**Status, Dec 18 2026 (coordinator relay of Francis):** "imma reject ALL of your proposals for now" and "all docs need to have their V1 technologies (unless superceded) written in." Francis's own decisions stand; every other V2 proposal in these notes is rejected for now. Whether the Dec 17 "Yes, approve all" list counts as his decision is with the coordinator, so that section is left in place and marked as held. The verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md); the V1 baseline is written in under "V1 baseline carried into V2" below.

## V1 framing (verbatim from Intel/Eventide/CPU/SunsetCove/index.html)

- Tagline: "The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it."
- Breadcrumb: "Compute Tile · Intel 04A · DP Core · Architecture Deep Dive"
- Hero labels: "Intel 04A · 0.4nm-class GAA", "P-SMT · 2T Per Core · Returns", "10-Wide Decode — Widest On-Chip", "720-Entry ROB", "20 Disjoint Execution Ports", "No V8 HyperBOOST"
- Hero stats: "+38% IPC Over PTL P-Core" (highest IPC in lineup), "10W Decode Width" (widest on-chip), "720 ROB Entries" (deepest OOO window), "+92% MT Throughput vs PTL" (P-SMT · 2T · disjoint ports)
- Design philosophy: "The Sunset Cove Dense Performance core takes the opposite architectural bet from the UHP Solar Eclipse… Sunset Cove maximizes IPC — instructions per clock cycle — across every execution unit in the design."
- SMT section: "P-SMT uses disjoint execution port allocation… Each thread is assigned a dedicated subset of the 20-port execution array. There is no runtime arbitration between threads for port access, no contention latency, and no head-of-line blocking."
- Scenario card: "P-SMT Always Active — Unlike prior SMT implementations, P-SMT does not degrade single-thread performance due to disjoint port allocation. Both threads can run simultaneously at full execution width."
- Gen-on-gen block (vs Panther Lake P-core, Cougar Cove): "IPC — single-thread +38%", "MT throughput +92%", "Perf/W (multi-thread) +44%", "ROB depth increase +2.4×". (Corrected Dec 18; the earlier line here was wrong.)
- Full spec (V1): base 2.1 GHz, max turbo 5.2 GHz, 2 threads per core, decode 10-wide, ROB 720, 20 ports, L0 128 KB (SKU pages: "128 KB instruction + 80 KB data"), L1 256 KB, L2 6 MB, no V8 HyperBOOST, TD class 2 (IPC-Bound MT), AVX-512, AMX, VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE.
- Execution split (V1): per thread, 4 integer ALU, 2 FP/vector, 2 load, 1 store, 1 AGU = 10 ports per thread.

## Facts from the SKU pages (Intel/Eventide/SKU/*)

- DP per Compute Tile: 2 (I3, U3, U5, U7), 4 (I5, I7, U9), 6 (X7, X9), 8 (I9). X7 = 12 DP (2 tiles), X9 = 24 DP (4 tiles). Atom 500, Atom Ultra 500 and Core 500 have no DP.
- X9-599HKX: 4 tiles, 24 DP total (6 per tile). V1 L3 is "12 MB / tile · 48 MB total". (Corrected Dec 18: this line wrongly said 96 MB at V1; 96 MB is the V2 figure.)
- DP base is 2.1 GHz on every SKU. Max turbo varies by suffix: T 4.5, V 4.6, U 4.7, H 4.9, F 5.0, HX and HK 5.1, HKX 5.2 GHz. Only X7-579HKX and X9-599HKX reach the core page's 5.2 GHz. (Corrected Dec 18.)
- Core i500 is UHP + DP with no SPE ("Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only"). Earlier lines in these notes that call i500 "DP only" are corrected below.
- Node on SKU pages: "Intel 04A (0.4nm-class GaNSi GAA)". The core page says "0.4nm-class GAA". The two differ.

## Decided (do not re-propose)

- **Decode: 4×4 clustered, 16-wide; clusters split across the 2 SMT threads (8-wide per thread).** Keeps DP the widest core. Source: coordinator relay, Dec 16 (from the Elementalist V2 thread's kept list).
- **Caches: DP L0 instruction-side buffer 128 KB (V1 size); DP L1 512 KB (V1: 256 KB); DP L2 6 MB unchanged.** Source: Francis, Dec 16 (FRANCIS-DECISIONS.md, CPU caches entry).
- **Tile L3 24 MB per Compute Tile (X9 = 96 MB).** Source: Francis, Dec 16. This changes the tile, so it is recorded here for the DP path; it is not a DP-core item.
- **Power and clocks fully dynamic; every chip idles below 1 W.** Source: Francis, Dec 16. Applies to DP through AFFINITY and HWTD.
- **HWTD = scalable director cores.** Source: Francis (FRANCIS-DECISIONS.md).

## V1 baseline carried into V2 (Dec 18 audit; quotes and pages in V1-AUDIT.md)

Every V1 Sunset Cove technology is part of V2 unless a decision above replaces it. Where one does, the replacement is named. Rows marked **gap** have no V2 ruling yet.

**Core and threads**
- Intel 04A, "0.4nm-class GAA" (SKU pages: "0.4nm-class GaNSi GAA"). Carried; node locked.
- DP — Dense Performance, "the IPC workhorse", IPC class "Highest on-chip", "instruction throughput per mm² is unmatched in the x86 landscape". Carried.
- P-SMT, 2 threads per core, disjoint port allocation "enforced in hardware", P-SMT thread arbiter. Carried on Sunset Cove-2T. Replaced on Core i500 by Sunset Cove-4T (4 threads).
- 20 execution ports; per thread 4 integer ALU, 2 FP/vector, 2 load, 1 store, 1 AGU. Carried on 2T. **Gap:** port split across 4 threads on 4T.
- "P-SMT Always Active … full execution width". Carried (idle-sibling release, coordinator ruling Dec 16).
- 720-entry shared ROB pool, rename T0/T1. Carried on 2T; about 1,024 on 4T.

**Front end and back end**
- Inst fetch "TBM 5.0 · dual-thread". Carried.
- "per-thread predictor". Carried, with ahead branch prediction added (Francis).
- 10-wide decode. Replaced by 4×4 clustered 16-wide (Dec 16 decision).
- µOP cache / Loop Stream Detector, "dual-thread aware". Carried.
- "RETIRE / WRITEBACK — UNIFIED", in-order commit, both threads. Carried.
- No V8 HyperBOOST. Carried.

**Caches and fabric**
- L0 extra-LLC 128 KB instruction. Carried (Francis, V1 size).
- L0 80 KB data (SKU pages). Carried. **Gap:** no other V2 doc mentions it.
- L1 I + D 256 KB. Replaced by 512 KB (Francis).
- L2 6 MB private. Carried. **Gap:** V1 sizes it for 2 threads; 4T shares it across 4.
- Compute Tile L3 12 MB per tile, 48 MB on 4 tiles. Replaced by 24 MB per tile, 96 MB on X9 (Francis).
- L4 Kache Kore™ bLLC, 4 GB, APU-shared, reached "via FOveros 2.0". Carried as DP's miss path; V2 Kache tiers live in the Kache docs.
- UHE↔DP migration with no bLLC coherency penalty (Lunar Eclipse page). Carried.

**ISA**
- AVX-512. Replaced in scope by APX + AVX10.2 at 512 bits on every core (Francis); V1's AVX-512 instructions stay, "UHP/DP only" ends.
- AVX2, VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE, AES-NI, SHA-NI. Carried.
- AMX, AMX-Tile, AMX-INT8, AMX-BF16, Deep Learning Boost, "Tile-based matrix multiply units on DP cores". Carried (FP16/FP8 declined by Francis).
- "Both hardware threads have dedicated access to full-width VNNI2 and AMX matrix acceleration units." Carried on 2T. **Gap:** 4T.
- AVX-512 and VNNI2 units "sized identically" to the SPE's. Carried.

**Clocks, dispatch and platform**
- Base 2.1 GHz, max turbo 5.2 GHz; SKU turbo ladder 4.5 to 5.2 GHz by suffix. Carried as V1 record; no V2 DP clock decision.
- Thread Director Class 2 — IPC-Bound MT; THROUGHPUT dispatch → DP. Carried.
- MESH/BVH Stage 1 (Symbiotic BVH Pipeline): top-tree rebuild/resort on DP under Performance/Unleashed, UHE fallback. Carried.
- AFFINITY: Performance and Unleashed "DP + SPE All active; full SMT"; DP gated under Balanced/Efficiency. Carried.
- Overclocking on HK/HKX: "UHP, DP, SPE; per-tile granular multiplier unlock". Carried.
- DP counts per SKU (see Facts above). Carried. **Gap:** Core i500 thread counts change under 4T (e.g. I9-593H 24 → 40).
- Workloads: productivity, runtimes and scripting, local AI inference, server-class MT on X500, compile fan-out. Carried.
- Gen-on-gen vs Cougar Cove (+38% IPC, +92% MT, +44% Perf/W MT, +2.4× ROB). Carried as V1 record. **Gap:** no V2 figures.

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

## Parked, with numbers (CLOSED Dec 16 19:05 UTC; see the closing section below)

- **Decode-cluster power gating (under HWTD).** Break-even idle time is T_be = E_wake / P_leak_saved. The inputs are the per-cluster wake energy and leakage. Both come from a McPAT or CACTI run on the DP front end, which the v2-toolbox provides, but not yet run. Wake latency for a full power gate is est. tens to hundreds of cycles, so the 128 KB L0 would need to cover it. Next step: size both numbers and take an idle-time histogram from a DP-representative trace. Not run yet.
- **Thread-tagged branch predictor entries (no flush between threads).** Cost: tag bits, est. a small fraction of predictor area. Gain: avoids a flush on thread switch. Parked because it adds area without a measured gain.

## Raptor-proof (proposed, awaiting coordinator)

Goal, from Francis: Sunset Cove must never show the 13th/14th-gen instability pattern. That pattern had two parts: excessive voltage requests, and a microcode-level fault that shifted Vmin and degraded chips. Hyper-Threading was not the root cause of the voltage failure. Each item below is either already kept or a new addition, with cost and precedent.

- **R1. Hardware Vmax clamp that firmware cannot override.** Fused in hardware, below the microcode layer. Cost: a comparator and fuse bank, negligible area. Gain: no firmware path can request a voltage above the clamp. Precedent: fused voltage limits in SoC power management (public). The 2024 Raptor Lake microcode voltage cap shows why it must sit below firmware, since a firmware cap can be patched out.
- **R2. HWTD voltage-request limits.** HWTD rate-limits and bounds every voltage request from the OS or firmware. Cost: HWTD logic, already present. Basis: HWTD telemetry is kept as scalable director cores. Gain: a runaway request is bounded before it reaches the rail.
- **R3. Ageing monitors feeding V/f (kept, node reliability work).** Ageing monitors feed HWTD and the Vmin ladder on 04A. Cost: zero beyond the approved sensors. Gain: Vmin tracks real degradation instead of a fixed guard band.
- **R4. Critical-path monitors (new).** Per-island timing margin sensors read the real critical path and steer V/f. Cost: small, sensor-level area, shared with the Island Sense Mesh already approved for 04A. Precedent: IBM POWER critical-path monitors (public).
- **R5. 105 °C self-heating cap (kept).** HWTD thermal control keeps Tj at or below 105 °C. Cost: zero, already approved. Gain: no thermal runaway from a high voltage state.
- **R6. P-SMT domain isolation (new, applies to Lunar Eclipse's kept domain isolation).** SMT sibling threads sit in one security domain. Predictor and port state are tagged by domain and flushed on domain change. Cost: tag bits and a flush on domain switch (perf cost on switch only). Precedent: Linux core scheduling (2020) keeps SMT siblings in one trust domain. The Lunar Eclipse kept design uses the same split.

## Erratum countermeasures for P-SMT (proposed, awaiting coordinator)

Source for the erratum, read Dec 16: Intel's Nov 2026 specification update (ADL095, RPL081, MTL085, ARL080). Mechanism: "an abnormal case where certain conditions, combined with slow instructions on one thread, can delay the other thread." Intel does not name the triggering instructions or the delay length. Status: "No Fix" (no silicon revision planned). Possible firmware mitigation. Sources: Tom's Hardware and TechSpot, Dec 2026.

- **E1. Per-thread starvation watchdog with bounded worst-case delay.** Each thread has a counter for cycles without progress, plus a comparator. When the bound is hit, arbitration forces fair service to the starved thread. Cost: one counter and comparator per thread, small. Gain: a worst-case bound that does not rely on luck. Precedent: IBM POWER SMT thread priority (public).
  - **Scope (coordinator ruling, Dec 16 18:59 UTC): every shared structure, not only the execution ports.** Covered: the ROB and allocation, fill buffers and MSHRs, the load and store queues, the decode clusters, and the L0/L1 ports. Each gets a per-thread minimum reservation, the same way the 10/10 port split works, and the watchdog enforces a bounded delay on each. Cost: one reservation field and one counter per structure per thread; est. small, to size.
- **E2. Formal verification of the SMT arbiter and shared-resource partitioning.** Proof that the arbiter is fair and that the port partition holds, before tape-out. Cost: verification effort, no silicon. Precedent: industry formal checks on arbiters and coherence RTL.
- **E3. Fixed 10/10 port ownership, plus the idle-sibling release (P2), as a structural fairness guarantee.** Each thread owns its ten ports while the sibling is live, so the sibling cannot take them. Cost: none beyond P2. Limit to state in the notes: ports are protected, but the ROB, fill buffers and L1 are still shared. E1 must cover those too.
- **E4. HWTD telemetry that flags thread-delay anomalies.** Extends P1 counters with per-thread delay histograms, so HWTD sees an anomaly before it becomes a fault. Cost: counters, part of P1. Precedent: HWTD telemetry itself (kept).
- **E5. Field-patchable arbiter policy.** Thresholds and priority rules for E1 sit in microcode-loadable registers. An erratum then gets a firmware path, which is what "No Fix" denied. Cost: a small register file. Keep it out of the datapath so there is no per-cycle cost. Precedent: microcode updates (public).

Open question for the coordinator: E3 protects ports only. Does the erratum's shared-resource delay also run through the ROB or the fill buffers? If so, E1 must watch those too, and E3 alone does not close the erratum.

## Parked items: closed with coordinator estimates (Dec 16 19:05 UTC)

Status: closed. These are coordinator estimates, not sourced figures. They come from the CACTI 7 array sizing below, plus the coordinator's scaling rules. No McPAT run closes them (the full-core and single-cluster McPAT runs did not finish).

**Method**
- CACTI 7 (built from the toolbox source) sized the cluster's three largest arrays at 22 nm: ROB slice, uop queue slice and L0 instruction buffer slice.
- Area scaled ÷9, access time ÷3, read energy ÷5 versus 22 nm (coordinator rule).
- Leakage scaled ÷10 on 04A (coordinator rule, assumes dual-Vt plus a dynamic back gate, the approved 04A design).
- Cluster logic (decoders, rename slice) estimated at about 2× the arrays. Coordinator estimate, not sized.

**Results, one decode cluster (coordinator estimates)**

| Item | 22 nm (CACTI) | 04A (scaled) |
|---|---|---|
| Arrays, area | 0.0041 mm² (sum of three) | about 0.0004 mm² |
| Arrays, access time | 0.09 to 0.23 ns | 0.03 to 0.08 ns |
| Arrays, read energy | 0.0008 to 0.0067 nJ | 0.00008 to 0.0013 nJ |
| Arrays, leakage | about 14 mW | about 1.4 mW |
| Cluster logic | about 2× arrays (estimate) | about 2× arrays |
| Cluster total | not stated | about 4 mW, about 0.012 mm² |

Note: the 04A area row shows arrays only, the total area of 0.012 mm² includes cluster logic.

**Break-even for decode-cluster power gating**
- Wake latency for a power-gated unit: about 10 to 100 cycles (Hu et al., 2004, coordinator citation).
- At the 10 GHz burst clock this is about 1 to 10 ns. Gating pays off for any idle stretch above about 10 ns.
- Caveat: Sunset Cove's V1 max turbo is 5.2 GHz, not 10 GHz. At 5.2 GHz the same 10 to 100 cycles is about 2 to 19 ns, so the break-even threshold roughly doubles. The 10 GHz figure is the UHP burst clock, not DP's.

**Thread-tagged branch predictor entries**: closed as parked, no new number. The tag bits fall under the same area scaling, and the coordinator's ruling is that it stays parked.

### SMT4 experiment: coordinator inputs (Dec 16 19:34 UTC), supersede the estimates above where they differ

- SPE area ≈ 0.12 of a UHP or DP core (kept density ≈ 8.3× SPE per UHP area). DP ≈ UHP area is accepted as a labelled assumption.
- SPE throughput per core ≈ 0.4 to 0.6 of a DP core (Skymont-class IPC, about 0.85 of a P-core, times a lower clock).
- SPE throughput per area ≈ 8.3 × (0.4 to 0.6) = **3.3 to 5.0**, against DP SMT4 at **1.00 to 1.24**. SPE wins clearly on Core Ultra 500 and Xeon 500. SMT4 pays only on Core i500 (UHP + DP, no SPE).
- The break-even from the earlier draft (a 9× density and 0.25 to 0.50 IPC ratio) is superseded by these inputs.
- V1 inconsistency, recorded: Venusmont is "4-wide decode" in one place and "8-wide · 4MB L2" in another. Owned by the Venusmont thread, not resolved here.

## SMT4 build: decisions and proposal (Dec 16 19:36 UTC)

**DECIDED for the SMT4 build (Francis, Dec 16 19:36 UTC, card: "Sure. Rob."):**
- ROB about 1,024 entries (V1 DP: 720). At 4 threads that is about 256 per thread.
- Core area cost: about +2 to +3% (coordinator estimate, not sized).
- Scope: the SMT4 build only. The 2-thread build keeps the V1 720-entry ROB as the record.

**Rejected:** 40 execution ports (+40 to 60% core area, coordinator estimate).

**PROPOSED (not decided; coordinator asks before merge):** two builds of one architecture.
- **Sunset Cove-4T:** Core i500 (UHP + DP tiles, no SPE). Four threads per core, ROB about 1,024.
- **Sunset Cove-2T:** Core Ultra 500 and Xeon 500. Two threads per core, ROB 720 (V1).
- Same ISA and microarchitecture. Only the thread state and register files differ.
- Precedent: IBM POWER9 ships SMT4 and SMT8 variants of one core. AMD Zen 4 and Zen 4c are one architecture in two configurations.

## Next round (Dec 16 19:50 UTC): front end and L0 references

Each item is checked against V1 first. None re-proposes V1 content.

**Front end**
- **F1. Ahead branch prediction (reuse of the Lunar Eclipse kept design).** V1 DP has per-thread predictors only and no ahead prediction. Benefit: IPC on IPC-bound code. Source of the figures: +4.4% IPC geomean, about 1.5× energy per prediction (ISCA 2025, as cited in the LNEC notes). The DP-specific gain is not measured. Cost: predictor energy, about 1.5× per prediction. Precedent: as LNEC. Status: proposed for DP.
- **F2. Micro-BTB, zero-bubble taken branches (reuse of the Solar Eclipse I2 item).** V1 DP has no micro-BTB. Cost: micro-BTB area and lookup power on every fetch, plus a flush penalty on a wrong target. Status: **proposed**. The Solar Eclipse notes list I2 under Proposed, not Kept. See the conflict flagged below.
- **F3. Staggered cluster wake at burst start (reuse of the Solar Eclipse P2 item).** Four clusters enable across a few cycles, which caps the di/dt step. Cost: a few cycles of ramp on short bursts. Status: **proposed**, and the Solar Eclipse notes list P2 under Proposed. Not the same mechanism as the decode-cluster power gate closed above. P2 limits current step at burst start; the power gate covers long idle stretches.

**L0 (references to the L0 decisions, docs/v2/intel/eventide/caches/l0/)**
- **Timing target.** Francis's target is a 0.2 ns L0 hit, one cycle at 5 GHz (ROUND4). The coordinator's estimate of the sum is 0.10 to 0.15 ns, which fits. At DP's V1 max turbo of 5.2 GHz the cycle is about 0.19 ns, and the high end (0.15 ns) still fits. Flag: ROUND4 sets the target at 5 GHz, not 5.2 GHz; the 6 GHz line in ROUND4 is not a DP figure.
- **Second L0 read port.** ROUND3 H6 (second read port at core clock, replaces the double-pump) is **proposed** for DP. The L0 doc ties the four-way partitioning (Q5) to SMT4, but does not tie H6 itself to SMT4. Flag: the SMT4 build's second port is an addition to H6, not a decided item.
- **Frame-Time Lanes on the L0 read path.** ROUND3 H2 is **decided** (Francis): about 6% area on those paths. ROUND4 lists it as decided with −10 to −20% of the array delay (coordinator).
- **Dual-path fetch.** ROUND3 H4 is **decided** (Francis) for DP: HWTD-gated, idle fetch slots only.

**Flags for the coordinator**
1. **I2 status conflict.** The L0 ROUND2 doc says "Kept (Solar I2, Lunar P4)". The Solar Eclipse notes list I2 under Proposed. F2 here is treated as proposed until that is settled.
2. **L0 decision dates.** The L0 docs date H2, H4, Q2, Q8 and Q10 as Dec 17. This note is dated Dec 16, and I have not changed those dates.
3. **Clock.** The L0 target is at 5 GHz. The coordinator's note says 5.2 GHz; the 5.2 GHz figure is DP's V1 max turbo, and I have used it for the cycle check above.

## DECIDED: two builds of the Sunset Cove architecture (Francis, card, Dec 16 2026, relayed Dec 16 20:22 UTC)

Francis chose "Two builds" on a card. This replaces the PROPOSED entry above.

- **Sunset Cove-4T:** Core i500 (UHP + DP tiles, no SPE; the earlier "DP-only" wording was wrong, corrected Dec 18). Four threads per core, ROB about 1,024 (about 256 per thread at 4T), about +2 to 3% core area (coordinator estimate).
- **Sunset Cove-2T:** Core Ultra 500 and Xeon 500 (DP plus SPE). Two threads per core, ROB 720 (V1).
- Same ISA and microarchitecture in both builds. Only the thread state and register files differ.
- Precedent: IBM POWER9 ships SMT4 and SMT8 variants of one core. AMD Zen 4 and Zen 4c are one architecture in two configurations.
- Still open: the SMT4 build's second L0 read port (H6) is a DP proposal, not part of this decision.

## DECIDED: ISA baseline for every Eventide core (Francis, Dec 16 20:53 UTC, relayed by coordinator)

Francis: "Also all the cores should probably have APX, and the latest Nova lake shit." Recorded as decided: every Eventide core gets the Nova Lake ISA baseline, **APX plus AVX10.2 with full 512-bit vectors**. Applies to both Sunset Cove builds (4T and 2T).

**What V1 already has on Sunset Cove (checked):**
- V1 page feature list: AVX-512, AMX, VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE.
- V1 SKU pages (X9-599HKX): AVX2, AVX-512 (UHP/DP only), AMX-Tile, AMX-INT8, AMX-BF16, AES-NI, SHA-NI.
- So V1 already has AVX-512 and AMX on DP. V1 has **no APX and no AVX10.2** on any Sunset Cove page.

**Gap the decision adds:** APX and AVX10.2 are new on Sunset Cove. Nothing is removed.

**Precedent:** Intel confirmed AVX10.2 and APX support for Nova Lake (TechPowerUp, Nov 13 2025): https://www.techpowerup.com/342881/intel-officially-confirms-avx10-2-and-apx-support-in-nova-lake
Coordinator ruling (Dec 16 20:54 UTC): Eventide's ISA is Francis's decision, not Nova Lake's. AVX10.2 at 512 bits on every Eventide core stands, whatever outside reports say. Only Intel's Nov 2025 confirmation is cited as precedent.

**V1 conflict, superseded by V2:** the X9 SKU line says "AVX-512 (UHP/DP only)", and the Venusmont page says it "retains full-width AVX-512 and VNNI2". Under this decision every core gets 512-bit vectors, so the "UHP/DP only" line must change. Logged in docs/v2/FUTURE-V2-PAGES.md.

## Francis's current decision: ahead branch prediction on both builds (Dec 16 21:37 UTC, relayed by coordinator)

- **Ahead branch prediction (the Lunar Eclipse kept design) on both Sunset Cove builds** (4T and 2T). Recorded as Francis's current decision, not locked.
- Basis: +4.4% IPC geomean and about 1.5× energy per prediction (ISCA 2025, as cited in the LNEC notes). The DP-specific gain is not measured.
- V1 check: V1 DP has per-thread predictors only ("BRANCH PRED per-thread predictor"). Nothing in V1 conflicts with this.
- Still open from the question set sent to the coordinator: the micro-BTB (F2) and the second L0 read port for the 4T build.

## Francis's decision: second L0 read port on the 4-thread build only (card, Dec 17 2026 12:17 UTC, relayed by coordinator)

- Question on the card: "Write your second-L0-read-port pick into the Sunset Cove docs?" Francis answered: "Yes, write it in."
- Decision: **a second L0 read port on Sunset Cove-4T only.** Sunset Cove-2T keeps the single-port L0.
- Status: Francis's decision, not locked. Source: the card tap "4-thread build only" (Dec 16 21:37 UTC) and this confirmation (Dec 17 12:17 UTC).
- The micro-BTB (F2) stays open.

## Extremes pass: every niche technology for Sunset Cove (PROPOSED, Dec 17 2026, relayed by coordinator)

Brief (Francis, Dec 17 12:20 UTC): push Sunset Cove to the extreme of its niche (IPC and multi-thread throughput per core). Re-read V1 first and do not re-propose what is there. Everything below is PROPOSED. No page plans.

**V1 check, done first.** The V1 page has none of these: move or zero-idiom elimination, fill buffers or MSHRs, runahead, value prediction, helper threads, criticality, FP16 or FP8, GFNI or VAES, perceptron, operand gating, fine-grained clock gating, ICOUNT, macro-fusion, TAGE, memory tagging, Load Slice Core. V1 has AMX, VNNI2, CET and the µOP cache, which are already there and not re-proposed.

**Not re-proposed here (already in other docs):** A1 to A7 (TAGE-class predictor, address and value prediction, memory renaming, third load port, 16-wide retire, prefetch, back-gate trim), P1 and P2, E1 to E5, R1 to R6, F2 and F3, the L0 items (H1 to H7, Q1 to Q11, S1 to S9), ahead branch prediction, the SMT4 ROB, the two builds, and the ISA baseline.

### Performance and IPC (proposed)
- **X1. Move and zero-idiom elimination at rename.** Register moves and zeroing take no ALU slot. Cost: a rename-side table, small. Precedent: move elimination, Intel Ivy Bridge (public).
- **X2. Criticality-aware issue.** Predicted critical µOPs issue first from the 720-entry window. Cost: a criticality predictor table, small. Precedent: Fields et al., ISCA 2001.
- **X3. Runahead on long misses.** When the ROB fills behind a miss, the core runs ahead to prefetch. Gain: memory-bound code. Cost: energy while running ahead and a restart cost. Precedent: Mutlu et al., HPCA 2003. Gated to the active thread's reserved ports (E1 scope).
- **X4. Load Slice Core path.** Address-generating slices go to a second, small in-order queue. Gain: memory-level parallelism at low area. Cost: a second issue queue. Precedent: Carlson et al., ISCA 2015. Overlaps A4 (third load port); pick one or both.
- **X5. Larger fill buffers and MSHRs with per-thread reservation.** More misses in flight, reserved per thread under E1. Cost: area, est. small to moderate. Precedent: standard in shipping cores; a specific citation still needed.
- **X6. Perceptron component in the branch predictor, beside TAGE (A1).** Better accuracy on hard branches. Cost: a multiply-accumulate per prediction, energy. Precedent: Jiménez and Lin, HPCA 2001; AMD Zen (public).
- **X7. Helper threads from the idle sibling.** When the sibling is parked or idle, it runs an address-only slice that prefetches for the active thread. Gain: pointer-chasing and irregular code. Cost: sibling ports (E3) and energy. Precedent: Zilles and Sohi, 2001. Only in parked or idle states, to limit erratum exposure.

### Multi-thread throughput (proposed)
- **M1. ICOUNT-style fetch with HWTD override.** Fetch from the thread with the fewest in-flight µOPs, unless HWTD overrides. Gain: MT throughput at no extra area. Cost: one counter per thread, already in P1. Precedent: Tullsen et al., ISCA 1996.

### Efficiency (proposed)
- **F-1. Operand (narrow-width) gating on integer ALUs.** Narrow operands switch fewer bits. Gain: ALU energy on common integer code. Cost: width detection per ALU, small. Precedent: Brooks and Martonosi, HPCA 1999.
- **F-2. Fine-grained clock gating per port, by occupancy.** Idle ports stop their clock on a per-cycle basis. Cost: gate cells, small. Precedent: standard in shipping cores.
- **F-3. Early physical-register release.** A register is freed when its last reader issues, which shrinks the live register set. Cost: tracking logic. Precedent: research literature; citation to be confirmed.

### Special-purpose throughput (proposed)
- **Z1. AMX-FP16 and FP8 for local inference.** Matrix throughput for low-precision inference on DP. Cost: matrix datapath area. Precedent: AMX-FP16, Granite Rapids (public).
- **Z2. GFNI and VAES.** Crypto throughput on the SIMD units. Cost: small. Precedent: Intel client parts from Ice Lake (public).
- **Z3. Hardware memory tagging, in the ARM MTE style.** PARKED (Francis, card, Dec 17 2026: "Keep it parked"). Kept out under the zero-cost security rule, since tag storage and a check on every access are a performance cost. Precedent: ARM MTE (public).

### Open for the coordinator
- X4 and A4 both target memory-level parallelism. Pick one, or define how they combine.
- Z3 has a per-access cost, so it cannot be treated as zero-cost.
- X3 and X7 both use idle or spare capacity. Their interaction with E1 and E3 needs a check.

## KEPT: every proposed item on Sunset Cove (Francis, card, Dec 17 2026 18:54 UTC: "Yes, approve all")

**HELD, Dec 18:** Francis rejected all proposals for now. Whether this card-approved list stands is with the coordinator. Nothing below is removed until that ruling.

Card question: "Mark every listed core technology as approved in the notes?" Card note: "All ~70 items move to Kept. Declined ones stay out." Francis chose "Yes, approve all" (relayed by coordinator). Everything still marked proposed in these notes moves here. Declined, parked and closed items stay out. Each entry is kept as written in its section above; the one-line label below is a pointer, not a new description.

**Front end and predictors**
- F1: ahead branch prediction, both builds (Lunar Eclipse kept design).
- F2: micro-BTB, zero-bubble taken branches (Solar Eclipse I2). Open flag: the L0 ROUND2 doc still says "Kept (Solar I2, Lunar P4)". That line must be fixed by the L0 thread, since this card approves the item, not the doc's wording.
- F3: staggered cluster wake at burst start (Solar Eclipse P2).
- A1: TAGE-class predictor with longer history.
- A2: load address and value prediction, domain-isolated (Lunar Eclipse design).
- A3: memory renaming at rename (Lunar Eclipse design).
- A4: third load port per thread. **Overlap:** with X4 below. Both kept; the coordinator's open question on how they combine stays open.
- A5: 16-wide retire.
- A6: per-thread stride and IP prefetch.
- A7: back-gate leakage trim on idle decode clusters.

**Scheduling, pipeline and IPC**
- P1: per-thread HWTD telemetry counters.
- P2: idle-sibling port release (delivers V1's "full execution width").
- X1: move and zero-idiom elimination at rename.
- X2: criticality-aware issue.
- X3: runahead on long misses, gated to the active thread's reserved ports.
- X4: Load Slice Core path. **Overlap:** with A4. Both kept.
- X5: larger fill buffers and MSHRs with per-thread reservation.
- X6: perceptron component beside TAGE (A1).
- X7: helper threads from a parked or idle sibling.
- M1: ICOUNT-style fetch with HWTD override.

**Efficiency**
- F-1: operand (narrow-width) gating on integer ALUs.
- F-2: per-port clock gating by occupancy.
- F-3: early physical-register release (citation still to confirm).

**Special-purpose throughput**
- Z1: AMX-FP16 and FP8 for local inference. **DECLINED** (Francis, card, Dec 17 2026 19:25 UTC: "Add FP16 and FP8 matrix math to Sunset Cove's AMX?" → "Skip it"). Stays out of Kept.
- Z2: GFNI and VAES.

**Reliability, security and erratum (P-SMT)**
- R1: hardware Vmax clamp the firmware cannot override.
- R2: HWTD voltage-request limits.
- R4: critical-path monitors.
- R6: P-SMT domain isolation.
- E1: per-thread starvation watchdog with bounded delay, covering every shared structure (the coordinator's scope ruling).
- E2: formal verification of the SMT arbiter and shared-resource partitioning.
- E3: fixed 10/10 port ownership plus idle-sibling release, as a structural fairness guarantee.
- E4: HWTD telemetry that flags thread-delay anomalies.
- E5: field-patchable arbiter policy.

**Two builds and ISA:** the SMT4 build's second L0 read port (4T only) was decided on the card earlier, Dec 17 12:17 UTC. Nothing else changes here.

**Not kept (stay out):** Z3 memory tagging (parked, card "Keep it parked"). Thread-tagged predictor entries (closed as parked, Dec 16 19:05 UTC). Decode-cluster power gating (closed with coordinator estimates, Dec 16 19:05 UTC). 40-port option (rejected, Dec 16).

**Note for the L0 thread:** the L0 items (H1 to H7, Q1 to Q11, S1 to S9) live in docs/v2/intel/eventide/caches/l0/ and are not part of this card. Their own "kept" labels need checking there.

## Gaming signature round: Branch Runahead on the idle SMT slot (PROPOSED, Dec 17 2026 20:39 UTC, relayed by coordinator)

Brief: Scout (data runahead) gives 0 to 5% on games. Look at Branch Runahead, which pre-computes the outcomes of hard-to-predict branches on a spare context. Everything here is PROPOSED. No page plans.

**Source numbers (Pruett and Patt, MICRO 2021; paper PDF at utw10235.utweb.utexas.edu/pub/PruettPatt_BranchRunahead.pdf)**
- Headline (Big configuration, unlimited storage): branch MPKI down **47.5%**, average IPC up **16.9%**.
- Mini (17 KB): MPKI down 43.6%, IPC up 13.7%. Core-Only (9 KB): MPKI down 37.5%, IPC up 8.2%.
- Targeted branches: misprediction rate down an average **55%** over TAGE-SC-L; an 80 KB TAGE-SC-L has a negligible effect on the same branches.
- Suites: SPEC CPU2017 Integer Speed, SPEC CPU2006 Integer, GAP. Only benchmarks with average MPKI above 2 were used. The paper does not report a games number.
- Chain cache: 32 chains (2 KB) for Core-Only and Mini; 1024 entries for Big. Runs on a dedicated Dependence Chain Engine.
- Baseline core in the paper: 4-wide issue, 256-entry ROB, 92-entry reservation station, 3.2 GHz, 64 KB TAGE-SC-L. Sunset Cove's window is 720 entries, wider than the paper's core, so the paper's gains are an upper reference for DP, not a direct prediction.

**Estimate for games on Sunset Cove (coordinator estimate, not measured)**
- Assumption: games are branch-heavy in AI, physics broadphase and script dispatch, but their hard branches are fewer and less pointer-chained than SPEC int and GAP. The MPKI>2 filter in the paper already picks the hard cases.
- Sunset Cove starts with a stronger predictor than the paper's baseline: TAGE-class (A1), perceptron beside it (X6), ahead prediction (F1). That leaves fewer hard branches to target.
- Range: **2 to 8% IPC on games**, with the Big-configuration figure of 16.9% as the ceiling on SPEC-like code and the Core-Only figure of 8.2% as the low end. Games do not reach double digits on this estimate.

**Scout and Branch Runahead as one engine**
- Proposal: one runahead engine on the idle SMT slot (X7 scope, parked or idle sibling only) runs both data runahead (Scout) and branch runahead (dependence chains of hard branches).
- Shared cost: one chain engine and one small chain cache. Branch Runahead's 2 KB Core-Only chain cache is the reference size.
- Gate: the engine runs only when the sibling is parked or idle, so E1 and E3 reservations hold on the active thread.

**If games stay under 10%: next-best gaming idea on the idle slot**
- Slipstream-style redundant execution (Purser, Sundaramoorthy and Rotenberg, ASPLOS 2000): the idle context runs a reduced copy of the stream, and the active thread verifies it. Gain: fewer stalls on predictable paths; gaming gain unmeasured. Cost: the second context's energy and the verify path. Citation to confirm before the page.
- Flag: not verified against the paper in this round. Treat as a lead, not a number.

**Open for the coordinator**
- The 2 to 8% games range is an estimate. A games trace would settle it: branch MPKI on a representative frame, split by hard-branch share.
- The Scout 0 to 5% figure is the coordinator's. I did not find Scout's basis in docs/v2, so I have not checked it.

## Gaming round, follow-up: next-best idea, combined Scout plus Branch Runahead (PROPOSED, Dec 17 2026 20:41 UTC, relayed by coordinator)

All PROPOSED. Estimates are coordinator-style estimates, not measured. No games trace exists yet.

**1. Combined Scout plus Branch Runahead.**
- Mechanism overlap: both fix the same stall class, a long-latency load that a hard branch or a dependent miss waits on. Branch Runahead pre-computes the branch outcome. Scout pre-fetches the data. A mispredict behind a missing load is fixed by both, so the gains do not add.
- Estimate: Scout 0 to 5% and Branch Runahead 2 to 8% on games. Their sum is 2 to 13%. Removing the overlap (30 to 50% of the smaller share, by assumption) gives **about 3 to 10% combined on games**, midpoint near 6%.
- Conclusion: not double digits on current estimates. The combined engine is a cost saving (one engine, one chain cache), not a large new gain.

**2. Candidate ideas for the idle SMT context (games).**
- **(a) Helper-thread prefetch of pointer-chasing entity and ECS data.** An idle sibling runs the entity-index walk ahead and prefetches component arrays. Mechanism precedent: helper threads (Zilles and Sohi, 2001, already the X7 item). Games-specific benefit: ECS data is laid out in arrays, so the miss pattern is more regular than linked objects, which limits gain. Estimate: **2 to 6% on games**, unmeasured. Overlap with X7 and Scout; it would be a use of the same engine, not a new one.
- **(b) Precomputing the physics broadphase on the helper context.** The broadphase for frame N+1 is computed from frame N positions on the idle sibling. Gain: shorter critical path on the main thread. Cost: a stale-data risk, because a fast object can move between frames. It needs a correction pass, which removes part of the gain. Estimate: **1 to 4% on games**, large uncertainty. It also changes the game's timing model, so it belongs with the engine owner and not in the core spec.
- **(c) Slipstream-style redundant execution (Purser, Sundaramoorthy and Rotenberg, ASPLOS 2000).** The idle context runs a reduced stream, and the active thread verifies it. Estimate on games: 2 to 5%. Citation and numbers not yet checked against the paper; treat as a lead.

**Recommendation to the coordinator (not a decision):** the best games candidate is (a), because it reuses the helper engine already proposed as X7 and adds no new hardware. (b) carries a timing-model risk and should be carded before it is kept. (c) needs its paper checked.

**Sources checked this round**
- Branch Runahead numbers: Pruett and Patt, MICRO 2021 (PDF cited in the Gaming round section above).
- Scout: "hardware scout" is a Sun-era data-prefetch mode with its own patents. I did not find a published games number for it, so the 0 to 5% figure is the coordinator's and is unverified here.
- Entity-component-system cache behaviour: general game-engine data-layout sources only (Unity DOTS guidance on cache misses). No peer-reviewed games-specific number was found.

**Open for the coordinator:** a games trace (branch MPKI and miss stalls per frame, split by hard-branch share and by ECS versus linked data) would settle all of the games figures in this section.

## Triple-mode Scout on the idle context: front-end mode added (PROPOSED, Dec 17 2026 20:42 UTC, relayed by coordinator)

All PROPOSED. Docs only. Estimates are marked; sourced figures are marked with their source.

**Modes (HWTD picks the mode per phase from top-down counters):**
- **Data mode:** DVR, as already proposed (Scout).
- **Branch mode:** Branch Runahead chains (Pruett and Patt, MICRO 2021; see the gaming round above).
- **Front-end mode (new):** the idle context walks ahead along the main thread's predicted control flow and prefetches i-cache lines and BTB entries. Precedent: FDIP, Boomerang, Shotgun, EIP. Difference: a whole spare context can run much further ahead than a fetch-directed prefetcher on the main thread.

**(a) Front-end-bound share of a game main thread**

Sourced, from Chips and Cheese (Zen 4 gaming characterisation, and the Zen 5 gaming run):
- Games are described as "overwhelmingly frontend bound" and "overwhelmingly latency bound", with the back end "primarily memory bound". No exact top-down percentage is in the text (the charts are images).
- L1i misses: 17 to 20 MPKI on ESO and CoD Cold War; 20 to 30 MPKI in the second article.
- Op-cache delivery averages about 6 micro-ops per cycle against 8 needed. Decoders average just under 4.
- Front-end latency stalls the renamer 11 to 12 cycles on average.
- Branches: one every 4 to 5 instructions; accuracy over 97%; 4 to 5 mispredicts per 1000 instructions, which wastes 13 to 15% of core throughput on the wrong path.
- Demand-load L3 hit rate 55 to 68% (second article, Palworld, CoD Cold War, Cyberpunk 2077 by order).

Estimate (coordinator-style, not sourced): front-end latency is about **30 to 50%** of game cycles on a 32 KB-L1i core. The exact top-down share is not published in text, so this is the weakest number in this section.

**Caveat for Sunset Cove specifically:** Sunset Cove has a 128 KB L0 instruction buffer, a µOP cache and a 512 KB L1. Those cover more of a game's instruction footprint than the Zen 4 numbers above assume. The i-miss MPKI on DP is likely lower, which shrinks the front-end gain. Not measured.

**(b) Gain per mode on games (estimates)**
- **Front-end mode:** if front-end latency is 30 to 50% of cycles and the engine covers 20 to 40% of it after the L0 and µOP cache, gain is about **3 to 8%**.
- **Data mode (DVR, Scout):** coordinator figure 0 to 5%, unverified here. The L3 hit rate suggests some memory stall, but not enough to raise it.
- **Branch mode:** 2 to 8% (as in the gaming round). Upper bound check: the 13 to 15% wrong-path waste sets a ceiling; reaching 8% would mean covering more than half of it.

**(c) Combined on games, triple mode vs Scout alone**
- Sum of the three ranges: 5 to 21%. Scout alone: 0 to 5%.
- Overlap: the front-end, branch and data modes all target stalls behind the same long-latency work, so overlap is 30 to 50% of the smaller shares (assumption, as in the earlier round).
- Triple-mode combined on games: **about 5 to 18%**, midpoint about 10%. The upper half reaches double digits, but only if the front-end share holds at 40% or more, and that share is not sourced.

**What would settle it:** a top-down trace of one game frame on a Sunset Cove-class model (or Zen 4 as a proxy) split by front-end latency, bad speculation and memory-bound share. Chips and Cheese publishes the data as charts; the underlying counters would be needed.

**Sources:** Chips and Cheese, "Hot Chips 2023: characterizing gaming workloads on Zen 4" and "Running gaming workloads through..." (both fetched Dec 17 2026). Branch Runahead: Pruett and Patt, MICRO 2021. FDIP, Boomerang and Shotgun: citations found in search, numbers not yet checked against the papers, so no speedup figures from them are used here.
