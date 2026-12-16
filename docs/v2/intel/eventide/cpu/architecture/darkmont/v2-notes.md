# Darkmont V2 notes (from the Design Darkmont V2 thread)

Status: working notes, nothing decided beyond the items marked Kept. Proposed items await the coordinator and Francis. Product voice; no page plans.

## V1 framing (verbatim from Intel/Eventide/CPU/Darkmont/index.html)

- Hero: "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps."
- Badges: "INTEL 06E LP ISLAND", "PTL E-CORE REBIN", "−80mV UNDERVOLT BIN", "SUB-µW IDLE / CLUSTER", "LOWEST POWER x86 CORE IN PRODUCTION".
- Stats: "0.18W Min Power / Core, Lowest in lineup"; "1–5W System Active Draw, LPE island only"; "3.0 GHz Max Turbo, on Intel 06E node"; "−72% Min Power vs PTL E-Core, Same IPC class, fraction of power".
- Section titles: "The Core That Never Sleeps", "Rebinned for Minimum Power", "Efficiency by Design", "Darkmont in Context".
- Core identity: "Darkmont is not a performance core that happens to be efficient — it is an efficiency core purpose-built for always-on operation."
- Rebin: "rebinned onto Intel 06E with a certified −80mV undervolt bin, achieving power floors that redefine what an x86 core can do at idle."
- Certification: "The −80mV undervolt certification is not a user-applied overclock — it is a factory-validated bin."
- Routing: "Darkmont handles everything it can before any other core wakes up." Escalation goes to UHE Lunar Eclipse on the same LP island, then to the Compute Tile.
- Pipeline: "Darkmont's pipeline is architecturally identical to the Panther Lake E-core … At the same voltage and frequency, Darkmont on 06E delivers +22% IPC over the identical architecture on Panther Lake's 14A node."
- Omissions: "The pipeline explicitly omits AVX-512, AMX, and P-SMT — these are deliberate exclusions, not limitations."
- Gen-on-gen (vs PTL Darkmont on 14A): min power/core −72%, system idle −60%, IPC +22%, node efficiency +48%.
- Cache: "Four LPE cores share a 128 KB L1 cluster cache and a 1 MB L2 cluster cache"; "8 MB LP Island shared L3"; "4 GB Kache Kore™ bLLC via FOveros 2.0 photonic fabric".
- Specs (V1 table): min power 0.18W (06E) vs 0.65W (14A); max turbo 3.0 GHz vs 2.8 GHz; IPC 1.22× vs 1.0×; SMT none; V8 HyperBOOST not supported; power-gate latency <1 ns; sub-µW idle per cluster.
- Workload map (V1): background sync ~0.3W, email ~0.2W, music ~0.4W, clock/timers ~0.18W, Wake-on-Voice ~0.5W, notifications ~0.2W, thermal management ~0.18W, system telemetry ~0.25W.
- Ambient layer: "The LPNPU and Darkmont together form the 'ambient intelligence layer' of the Eventide APU" (88 TOPS always-on LPNPU link).

### V1 facts that need a check before any V2 text uses them

1. Decode width: V1 gives none. It says only "PTL E-core width". The "9-wide, Skymont-derived" figure in other V2 notes is not in V1 and was not found in the sources checked (chipsandcheese ITT 2025 article and TechInsights Darkmont page give no decode, rename, retire or ROB numbers). Do not state a width until sourced.
2. Process: V1 places Darkmont on "PTL 14A" with a 06E rebin for the comparison column. Real-world Panther Lake and Clearwater Forest ship Darkmont on Intel 18A (TechInsights, Oct 2025). Flagged for the coordinator and Francis; V1 is not overruled here.
3. "Lowest power x86 core in production" is a superlative with no source in V1. V2 copy should not repeat it without one.
4. The "+22% IPC" and "−72%" figures are V1 claims at the 06E-vs-14A comparison. They carry into V2 only as V1 values unless re-derived.

## Kept

- **Shader-compile job class on Darkmont.** HW Thread Director steers shader-compile work to Darkmont cores so compiles never preempt game threads. Present on every SKU, including Atom. Source: Elementalist V2 decisions (shader-compile.md).
- **Darkmont has no L0.** Per the Elementalist V2 decisions, the L0 instruction-side buffer applies only to UHP (96 KB) and DP (128 KB). Darkmont keeps its V1 cache hierarchy.
- **Cache hierarchy at V1 sizes.** L1 128 KB per 4-core cluster, L2 1 MB per cluster, unchanged (Francis, Dec 16, cache decision).
- **Fully dynamic power and clocks.** AFFINITY and HWTD adapt to the environment; every chip idles below 1 W (Francis, Dec 16).
- **Node-level items inherited from 06E.** Per-island regulators, Vmin ladder, back-bias re-tune, ECC and scrub on memories, −55 to 125 °C external range with Tj ≤ 105 °C self-heating cap. Darkmont sits on the 06E low-voltage island, so these apply. Source: docs/v2/intel/nodes/06E/.

## Proposed (awaiting coordinator, then Francis)

All proposals are additions. None changes a V1 spec. None is listed as zero-cost until the area number is in.

- **P1. Cluster as the scalable unit.** The 4-core cluster is the block a package instantiates N times, and HWTD consolidates work onto the fewest clusters. This applies the Eventide core principle ("scalability through cores") to Darkmont. V1 already consolidates work onto few clusters and gates the rest, so this adds a scaling rule, not hardware. Cost: none expected. Basis: V1 "Efficiency by Design".
- **P2. Per-cluster activity and thermal counters into HWTD telemetry.** Each cluster reports activity, power-gate state and local temperature to HWTD. This is the sensors-everywhere idea Francis asked for, applied to the always-on island. Cost: counter area, not yet sized. Needs an area figure before it is called zero-cost. Basis: the approved Island Sense Mesh sensors on 06E.
- **P3. Cluster power-gate ageing counters.** Count power-gate cycles and leakage drift per cluster and feed them to the 06E/04A ageing monitors, so the Vmin ladder and back-bias re-tune respond to real wear. Fencing stays on real failure only. Cost: counters as in P2. Basis: Francis's 30-year rule (margin plus idle self-healing, no runtime cost).
- **P4. Always-on integrity check on one Darkmont cluster.** While the big cores sleep, one cluster reads the HWTD sensor logs and the security-tile alarms. Darkmont is idle most of the time, so the check costs little time budget. Cost: the cluster's active time, which must be measured. Basis: the approved security tile and HWTD telemetry.

## Sourced context for the front end (Skymont, not Darkmont)

These figures are for Skymont, the Lunar Lake and Arrow Lake E-core. Darkmont's own widths are still unsourced. Source: Chips and Cheese, "Skymont: Intel's E-cores reach for the sky".

- Decode: three clusters of 3-wide decoders, 9 instructions per cycle. Measured fetch peak 48 B/cycle; each cluster capped near 16 B/cycle.
- Rename and allocate: sustained 8 per cycle, so rename, not decode, limits throughput.
- ROB 416 (Crestmont 256). Last-level BTB 8K targets (Crestmont 6K). First-level BTB 1K entries, zero-bubble taken branches, no second taken branch per cycle.
- No micro-op cache and no loop buffer. The fetch and decode path is the only delivery route.
- L2 4 MB per cluster; per-core L2 bandwidth doubles.

## Bolder pass: candidates with gain, cost and precedent (coordinator request, Dec 16)

Scope from the coordinator: the no-cost rule covers reliability and security add-ons, not core design. Each candidate lists its gain, its cost and its precedent. Costs are not sized yet; no candidate is called zero-cost.

- **B1. Shadow-branch recovery in the decode path (Skia-style).** Darkmont decodes the unused head and tail bytes of cache lines the prefetcher already fetched, and keeps the direct unconditional branches and returns it finds in a small side buffer, looked up in parallel with the BTB.
  - Gain: ~5.7% geomean speedup over an 8K-entry BTB on 16 front-end-bound applications, and ~2% more than spending the same storage on the BTB. Authors' gem5 simulation, Golden Cove-like core. Not measured on silicon. About 75% of BTB-missing branches already sit in lines fetched earlier.
  - Cost: a 12.25 KB side buffer in the authors' configuration, to be scaled to Darkmont. Extra decode energy on lines that hold no useful branch. Both unsized.
  - Why it suits compile: shader compilers are large-footprint, branchy and cold-code heavy, which is the front-end-bound profile.
  - Precedent: Skia, arXiv 2408.12592.
- **B2. Compiler-injected instruction prefetch (AsmDB-style).** The shader compiler inserts prefetch hints ahead of I-cache misses on hot compile paths. Darkmont needs one hint encoding and a small prefetch queue.
  - Gain: AsmDB claims a 90% cut in I-cache misses, measured on warehouse-scale workloads, not on compilers. No speedup figure in the abstract. Compile-path gain unknown until tested.
  - Cost: hint encoding (an ISA decision), a small queue. Power cost small. Area unsized.
  - Precedent: AsmDB, Google and Stanford, front-end stalls in warehouse-scale computers.
  - Option (coordinator, Dec 16): set the hint from the HWTD or driver compile job rather than from a new instruction. The compile job already runs on Darkmont, so the hint needs no new ISA encoding. Trade-off: the driver must know the hot paths, so profile data must come from the tiered-compile counters.
  - Needs an ISA decision only if the hint is encoded in the instruction stream.
- **Considered, not proposed:**
  - Wider rename (the 8-wide limit is Skymont's, and Darkmont's rename width is unsourced). Area cost large; route through the coordinator once sized.
  - Compile-friendly bitset units (Francis's separate idea). Area cost; routed separately.
  - Second taken branch per cycle. Predictor cost; no precedent in these sources.

## Checked against V1, not proposed: predictive wake for compile bursts (Dec 16)

Coordinator asked to check V1 Thread Director first. Found in V1 (Intel/Eventide/Technology/ThreadDirector/index.html and Tile/LPNPU/index.html):

- "Predictive Core Preparation" and "Pre-staging eliminates OS scheduler latency entirely": the LPNPU forecasts runqueue state and pre-stages cores before threads arrive.
- LPNPU "signals ... a dispatch hint, and pre-stage[s] frequency".
- Darkmont is the fallback for any task that does not fit SPE, and LPNPU wake-up triggers the LP E-core cluster.
- Tile sleep and wake orchestration: "proactive wake from LPNPU predictions".

So a compile-burst wake-ahead is V1 behaviour. Nothing new is added here.

Complementary, not a conflict: V1 Thread Director routes software builds ("DP and SPE fan out across the compile; UHP takes the linker's critical path"), meaning compiler plus linker. The kept Elementalist V2 item is a separate HWTD job class for GPU shader compiles, steered to Darkmont. Both stand. No Francis item needed (coordinator ruling, Dec 16).


## Caution: Darkmont is a 06E rebuild (Francis, Dec 16)

- Eventide Darkmont is the Panther Lake E-core rebuilt on Intel 06E, like 14A-E is a rebuild. It differs from Intel's shipping Darkmont (18A), so Intel's own figures do not transfer.
- Keep the rebin identity: the 0.18 W min power per core, the factory −80 mV bin, the always-on LP-island role.
- Add only things that do not redesign it. Anything that changes the pipeline, widths or cache sizes needs Francis's go-ahead, not a Darkmont-thread proposal.
- Reference only: Intel's successor E-core is Arctic Wolf, announced for Nova Lake (Core Ultra 400). Tom's Hardware and Wccftech report it as Intel's confirmed Nova Lake E-core architecture. Reported launch is staggered, with the flagship possibly late 2027, so a late-2026 date is not confirmed. Source: Tom's Hardware, "Intel's next-gen Nova Lake and Diamond Rapids microarchitectures get official confirmation".

## Considered and not proposed

- Ahead branch prediction (+4.4% IPC at ~1.5× energy per prediction, ISCA 2025). Energy cost breaks the Darkmont rule. Kept only for Lunar Eclipse and above.
- Memory renaming and load address/value prediction. Area and energy cost; not an efficiency-core fit.
- Wide bitset units for compile liveness and interference. Area cost; Francis's separate idea, routed through the coordinator, not proposed here.
- AVX-512, AMX, P-SMT. Excluded by V1 on purpose.
