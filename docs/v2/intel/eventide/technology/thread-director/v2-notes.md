> **REJECTED (Francis, Dec 18 11:03 UTC): every V2 proposal in this file is rejected for now.** That covers P2–P11, the round 10–13 items and every "default taken". Francis's own decisions still stand: scalable director cores (Atom 1, X9 ~8, one root, spares), fully dynamic power and clocks with every chip idling below 1 W, HWTD gating everything, and sensors shared with HWTD telemetry (see `../../FRANCIS-DECISIONS.md`). See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1. Section 7 of that file restores V1 on every proposal-only point (wake 1–10 ns, DVFS 10–100 ns, tile gate <1 µs, PPW +42/+44/+56/+64%, dispatch Classes 0–3, GNA as LPNPU pre-filter, LPE alive in standby, and every V1 role) and overrides any conflicting figure below.

# Hardware Thread Director (HWTD): V2 notes, round 1

Status: round 1 for the coordinator. Nothing here is decided. Every item is PROPOSED unless it says "kept" or "approved" and cites the decision.
Scope: the in-fabric scheduler tile V1 calls "Thread Director" (TD), including AFFINITY enforcement and the MESH/BVH dispatch class.
Physics and figures: the coordinator checks them. Figures marked *assumption* are inputs chosen in this thread, not sourced values.

## 0. Rules this round follows

- Read V1 first: the TD page, the hub, the five CPU pages, the GPU pages (Druid, Elementalist, 2D Kanvas), the LPNPU, ZAM, HNPU, Darkmont and Lunar Eclipse tile pages, and the SKU pages (107 carry a "Thread Director Scheduling Classes" row).
- Independent per-unit scheduling and power-cutting any unit are V1 givens. Not re-proposed.
- HWTD gates everything. Nothing here says "envelope gated". AFFINITY is an instruction to HWTD.
- Items already kept or proposed on other V2 pages are referenced, not re-proposed (section 4).
- No page plans. These are technologies and figures only.

## 1. V1 framing (verbatim quotes)

Source pages: `Intel/Eventide/Technology/ThreadDirector/index.html` (TD page), `Intel/Eventide/index.html` (hub), CPU pages `Darkmont`, `LunarEclipse`, `SolarEclipse`, `SunsetCove`, `Venusmont`, GPU pages `Druid`, `Elementalist`, `2DKanvas`, tile pages `LPNPU`, `HNPU`, `ZAM`, `KillerS1`, `Display`, SKU pages.

Identity and role (TD page):
- "The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency."
- "The Thread Director lives inside the FOveros 2.0 interconnect fabric — a smart mux/demux layer between cache, cores, GPU command queues, and I/O."
- Hub: "Dedicated silicon scheduler tile. Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency."

Latency table (TD page, "Decision Type / Latency"):
- Packet steering (Killer S1 fabric) <1 ns
- Core wake / sleep 1–10 ns
- Frequency & voltage scale 10–100 ns
- GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns
- Full tile power-gate (FOveros 2.0) <1 µs
- "OS scheduler tick (reference) ~1,000,000 ns"

OS-side comparison figures on the same page, which do not match each other (section 2, C4):
- Hero: "decisions land 1,000–10,000× faster than any scheduler tick"
- Stat strip (cells): "<100ns" / "Decision Overhead" / "500× faster than OS scheduler context switches"
- Comparison table: HW Thread Director "<100ns", OS Scheduler "~10-50μs"

Five core classes (TD page and hub):
- UHP "Flagship P-cores on Intel 04A… 32 cores (4×8-core tiles) · 10 GHz HyperBOOST"
- DP "Balanced P-cores with SMT… 24 cores · 5.2 GHz max turbo"
- SPE "Ultra-dense E-cores… 288+ cores · Intel 04A · 9-core clusters"
- UHE "Efficiency-first cores on Intel 06E… 16 cores"
- LPE "Always-on LP Island cores… 16 cores · Intel 06E · Always-on"

Dispatch classes (CPU pages):
- Solar Eclipse (title / text): "Frequency-Bound Dispatch" / "Only frequency-bound threads routed to UHP. Thread Director classifies by instruction profile, not manual hints."
- Sunset Cove: "Class 2 — IPC-Bound MT. Thread Director routes threads here when instruction-level parallelism is high…"
- Venusmont: "HW THREAD DIRECTOR · CLASS 3 — PARALLEL DENSITY DISPATCH"
- Lunar Eclipse: "TD dispatch priority Class 0 — First Assignment"
- Darkmont: no TD class number on the page; it is the LP Island and always-on cluster.

Thread classification (TD page, step 01): "Classify as latency-bound, throughput-bound, or memory-bound — per cache line, per frame, per packet." Inputs named: "instruction mix, branch behavior, and memory access profiles."

Prediction channels (TD page): GPU channel "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark. Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives." CPU channel: hints and history learning. Network channel: SYN/ACK cadence and TCP windows. Power channel: "Near the thermal ceiling, arbitration turns conservative before throttling can happen."

MESH/BVH dispatch class (TD page): Stage 1 "Top-Tree Rebuild / Resort… Routed to DP · Sunset Cove under Performance / Unleashed AFFINITY"; Stage 2 "Leaf-Level Bounding-Box Refit… Routed to idle SPE · Venusmont where present; on tiers without SPE it falls back to idle LPE · Darkmont." Quote: "never SPE-exclusive".

AFFINITY (TD page):
- "AFFINITY™ is the contract between the OS, the Thread Director, and every tile on the package."
- Battery: "0.5W – 45W envelope" with SUPERSAVER 0.5–5W, CASUAL 1–12W, BALANCED (capped) 15–45W. Adapter: "15W – 175W envelope", BALANCED and PERFORMANCE 55–175W. Dock: "Up to 2,000W envelope", PERFORMANCE+ 175–300W and UNLEASHED up to 2,000W, V8 HyperBOOST enabled.
- Note: V1 uses "envelope" as a power range. V2 keeps that wording out of any gating claim.

Tile power-cut and display (TD page): "FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely." "The panel simply does not refresh until content changes."

Co-pilot (TD page, LPNPU tile): "the LPNPU (88 TOPS, <1.4W, always-on) runs Intel's on-chip workload prediction model…" and "proactive core preparation: frequency scaling, voltage adjustment, and cache pre-warming before threads become runnable."

Claimed results (TD page, "Measured Impact"): PPW uplift by workload Gaming +42%, Compilation +44%, Rendering +56%, ML Inference +64%; stat "+48% Average PPW Improvement"; "97% Performance Retention"; "34% Throttling Reduction".

Data sheet (TD page): Process node "Intel 04A"; Decision latency "<100 nanoseconds"; GPU dispatch class "MESH/BVH · 2-stage (DP/UHE → SPE/LPE)"; AFFINITY envelope "0.5W – 2,000W (SKU-dependent)"; Power draw "~2-3W Typical".

SKU pages (checked X9-599HKX and U3-537V): X9 "Total Physical Cores 376", "Total Logical Threads 400", UHP 32, DP 24, SPE 288, UHE 16, LPE 16. U3-537V: UHP 2, SPE 9, UHE 4, LPE 4. SKU row (label / text): "Thread Director Scheduling Classes" / "A dedicated in-fabric scheduling tile making hardware-native, sub-100ns core/GPU/NPU placement decisions."

GPU pages: Druid "Adaptive clock stepping… 32-step adaptive ladder", per-shader power gating. Elementalist: MESH/BVH fallback "(DP under Performance/Unleashed, UHE under Balanced/Efficiency)… an extension of Thread Director's existing profile-aware dispatch". 2D Kanvas: "The Eventide driver stack implements hardware-level API routing that separates 2D and 3D rendering at the command level."

Node decisions already read into V2 (not V1): Francis, Dec 16: "Power and clocks fully dynamic: AFFINITY and HWTD adapt to the environment; every chip idles below 1 W." Francis, HWTD decision (FRANCIS-DECISIONS.md): "HWTD = scalable director cores (Atom 1, X9 ~8, one root, spares)."

## 2. V1 conflicts and questions (for the coordinator)

Coordinator rulings on round 1 (relayed Dec 17, 21:00Z). Nothing below is decided by this thread:
- C1, C2/Q3, C6/Q2, C4, C5 and C7 go on Francis's morning list. Not settled here. On C6, the reliability rule allows twins only at choke points (comb laser, regulator phase, PLL, fibre port), so HWTD spares may fit as a control choke point. Francis decides.
- C3/Q4 mapping, recorded as the coordinator asked: HWTD decides in under 100 ns (V1's "500× faster"). The 10–50 µs figure is the OS context switch. The 1 ms figure is the OS scheduler tick. An OS figure is never used for HWTD.
- P2 scope and leakage caveat: applied in section 3.
- Open figures: Atom sized (P1) and island count sized (P4).


These are V1 facts that disagree with each other or with V2 docs. Each needs a ruling. None changes a V1 spec until ruled.

- **C1. HWTD node.** The hub's Thread Director row says "Process node Intel 14A-E (scheduler logic)". The TD page data sheet says "Process Node Intel 04A". Which node carries the HWTD logic?
- **C2. Core count.** The TD page hero and stat strip say "372 CPU Cores Orchestrated". The X9-599HKX SKU page says "Total Physical Cores 376", and the class counts (32 + 24 + 288 + 16 + 16) sum to 376. Proposed correction: 376, which is a V1 spec change and needs a ruling.
- **C3. OS latency baseline.** V1 gives three OS-side figures: "~1,000,000 ns" tick, "~10-50μs" context switch, and "1,000–10,000×" and "500×" ratios. The 500× ratio matches 100 ns against 50 µs. The 1,000–10,000× ratio matches a 1 ms tick. Pages should pick one baseline. The HWTD figure is <100 ns in every case. The OS figure is not an HWTD figure.
- **C4. PPW average.** The stat strip says +48% average. The four bars (+42, +44, +56, +64) average +51.5%. Either the mix weighting is not stated, or one figure is stale.
- **C5. Class numbering.** Lunar Eclipse is "Class 0", Solar "Class 1", Sunset "Class 2", Venusmont "Class 3". The TD page defines five core classes but the LPE class is not numbered anywhere. Needs a number or a note.
- **C6. Spares versus no spare cores.** Francis's HWTD decision says "one root, spares". Francis's reliability rule (Dec 16) says "no spare cores" for anything that costs area. Does "spares" mean HWTD director cores only? Needs a ruling. See Q2.
- **C7. Burst clock.** Solar Eclipse peak clock is 6.0 GHz (CPU page, peak chart). The TD page and X9 SKU give "10 GHz" as V8 HyperBOOST "effective" throughput from octet firing. Consistent if "effective" stays in the copy. Flagged so pages do not state 10 GHz as a core clock.

Questions for the coordinator:
- Q1 (C1): which node is HWTD on, 04A or 14A-E?
- Q2 (C6): do HWTD spares count against the "no spare cores" rule? Proposal: spares are HWTD director cores only, they are small, and the reliability rule is not broken. Needs Francis's call if the coordinator says no.
- Q3 (C2): may the 372 figure become 376 on the TD page? It is a V1 spec figure.
- Q4 (C3): which OS baseline do pages use for the "× faster" claim? Recommend "<100 ns against a ~10–50 µs OS context switch" and no ratio.

## 3. Proposals (PROPOSED, with figures)

Each proposal says what it changes in V1. None of P1–P4 changes a V1 spec.

### P1. Director-core sizing for HWTD (fits the approved "scalable director cores" decision)

What: a sizing rule so HWTD's director cores scale with the core count, not with a fixed box. The rule is: director-core count = ceil(peak decision rate × decision time / target utilization).

Inputs:
- Decision time: 100 ns per decision (V1 bound "<100 ns").
- Peak event rate per core: 10,000 events per second in steady interactive load (*assumption*: one wake, class change or frequency step every 100 µs per core).
- Burst rate: 100,000 events per second per core during a V8 HyperBOOST window start (*assumption*: 10× steady).
- Target utilization: 50% per director core, so one core can absorb a second core's worth of load if its neighbour fails. Note: this is headroom, not a spare core (see C6).

Worked numbers, X9 (376 physical cores):
- Steady: 376 × 10,000 = 3.76 M events/s × 100 ns = 0.376 director-core seconds per second. That is 0.38 of one core, or 4.7% of eight.
- Burst: 376 × 100,000 = 37.6 M events/s × 100 ns = 3.76 cores busy. Across 8 director cores that is 47%, which is under the 50% target.
- Result: 8 director cores hold the X9 burst at 47% of capacity. Fewer than 8 fails the 50% target during V8 windows. (Superseded: 9 directors PROPOSED and the per-unit count of 13%, sections 3b and 3d.)

Atom (sized, from the Atom SKU pages: A3 6 cores, A5 7, A7 and A9 8 physical cores): at 8 cores the steady load is 8 × 10,000 = 80,000 events/s × 100 ns = 0.008 director-core seconds per second; the burst is 0.08 cores. One director core runs the Atom at about 8% of its time in a burst, which matches Francis's decision of "Atom = 1".

Counting conflict (for Francis): the decision wording "X9 = 8 (one per compute tile, one per E1080, one root)" sums to 4 + 4 + 1 = 9. The tile catalog (tiles_x9.json) says 8 director cores. The sizing above uses 8. The reading to confirm is whether the root is one of the eight or a ninth.

Gain: the scheduler stops being a fixed box; a new core type or a bigger package just adds director cores by the formula. Consistent with the principle "scalability through cores". No change to V1 latency.

Cost and risk (area superseded: the V2 floorplan gives 6.8 mm² for 8 directors on 06E, section 3b): the tile catalog sizes the director block at 24 mm² on N3B (8 cores, 4× the assumed V1-era tile, which is itself assumed). That area figure is a floorplan assumption, not a measurement. The formula assumes events are independent; a shared-cluster wake could bunch them (tail risk, not modeled).

### P2. CPU-side frame pacing under HWTD (overlaps Druid's frame-deadline clocking on the GPU side)

What: HWTD reads the display frame deadline (from the display path) and paces CPU threads to finish just before it. This is the CPU half of frame-deadline clocking. The GPU half is Druid's round-1 frame-deadline clocking item.

Worked example (*assumptions*): 120 Hz frame = 8.33 ms. A frame's CPU work is 3.0 ms at max clock. Pacing target = 7.5 ms (10% margin). Required clock = 3.0 / 7.5 = 0.40 of max.

Dynamic energy per frame: E ∝ C·V²·cycles, with V ∝ f^β. Paced/race dynamic energy ratio = 0.40^(2β).
- β = 0.5: 0.40 (60% less dynamic energy).
- β = 1.0: 0.16 (84% less).

Scope (coordinator ruling, relayed Dec 17): limited the way Druid's round-1 D3 is limited. It applies to UI, video and capped non-interactive content only. It never applies to input-driven frames or low-latency mode, because nothing here may add latency. Under those rules the pacing deadline is the content's own frame interval, and any frame that is input-driven runs at race-to-idle.

Trade-off (raise first): leakage. Race-to-idle runs 3.0 ms active and then 5.33 ms idle. Paced runs 7.5 ms active. Pacing wins only when the saved dynamic energy is larger than the extra leakage over the stretched window. Leakage for an active core is not in V2 docs (the node electrical sheets give per-island droop, not per-core leakage). Open: needs per-island active leakage from the 04A/06E electrical sheets.

Gain on named workloads: game frame loops and UI frame loops with a fixed deadline. Not for batch compile or render, which have no deadline. HWTD knows the difference from the frame classification channel V1 already has.

V1 change: none. V1 has frame-end detection for the GPU path and per-frame prediction, not CPU pacing to a deadline. This extends V1 prediction.

### P3. Tile power-cut break-even gate (policy over V1 tile power-cut)

What: HWTD cuts a tile's power only when the predicted idle time exceeds the tile's break-even time. Otherwise the tile is clock-gated.

Formula: t_be = E_cycle / P_saved, where E_cycle is the energy of one power-down and wake (rail recharge, cache refill, PLL relock), and P_saved is the leakage power the cut removes.

Example (*assumptions*): E_cycle = 50 µJ per compute-tile power cycle. P_saved = 20 mW per tile. t_be = 50 µJ / 20 mW = 2.5 ms.

Why it matters: at 1,000 wakes per second that is 50 mW of wake energy against 20 mW saved, a net loss of 30 mW. A tile that wakes on every frame and sleeps for 0.1 ms costs more than it saves. The gate prevents that. The LPNPU prediction supplies the idle-time estimate.

Gain: avoids a net loss in short-idle, bursty loads (typing, scrolling bursts), with no change to the power-cut latency of <1 µs V1 quotes.

Open: real E_cycle and P_saved per tile are not in the V2 node sheets. The example numbers are assumptions; section 3a replaces them with DERIVED figures (E_cycle 9.6–13.6 µJ, t_be about 1 ms).

V1 change: none. It is a policy on top of "Tile Sleep / Wake Orchestration".

### P4. Event-driven readout for the Island Sense Mesh (extends an approved item)

What: the Island Sense Mesh (kept for 04A and 06E, shared with HWTD telemetry) reports on threshold crossing, not on a fixed poll. HWTD polls only the fast droop and PLL channels.

Island count (sized now, from the V1 counts in the X9 SKU and tile data): CPU power-gate sensing islands = 32 UHP cores + 24 DP cores + 32 SPE clusters (8 per compute tile × 4) + 16 UHE cores + 4 LPE clusters = 108. This counts CPU islands only. GPU, memory and I/O islands are not yet counted and would add to this figure.

Worked numbers: 16-bit sample per island.
- Polled at 10 kHz: 108 × 10,000 × 16 bits = 17.3 Mb/s of telemetry traffic.
- Event-driven, with 1% of samples crossing a threshold: 0.17 Mb/s, a 100× reduction.
- Latency from threshold crossing to HWTD: ≤1 µs (*assumption*, one fabric hop plus decode). Refined in 3b: detect 10–50 ns plus a ≤10 ns hop.

Why: Francis asked for sensors all over the chip so HWTD has more information (Dec 16). Polling every island at full rate costs fabric bandwidth that the telemetry needs for other things. Threshold reporting keeps the information and drops the traffic.

Gain: more sensors at lower traffic, with no loss of droop or thermal reaction time. Trade-off: a threshold that is set too wide can miss a slow drift; slow drift (ageing) is covered by the approved ageing-monitor path, which is read on a slower schedule.

V1 change: none. It extends the approved sensing mesh.

## 3a. Derived inputs for P2 and P3 (follow-up, Dec 17)

Labelled DERIVED or COORDINATOR ESTIMATE. Nothing here is measured.

### P3: E_cycle and break-even

Coordinator estimate (relayed Dec 17, 21:03Z): rail charge C·V², with about 5 µF per core of deep-trench capacitance plus about 10 µF uncore per tile, at about 0.4 V, which gives about 4.8 µJ for a 4-core tile. Refill 1–5 µJ, so E_cycle 6–10 µJ.

Two corrections from checking v2-docs:
- The 5 µF per core is not in the repo. `nodes/04A/ELECTRICAL.md` (line 214) computes 2 µF per core, for a 10 A burst at 1 ns response. That is a burst-decoupling figure, not a whole-rail figure. This section uses 2 µF.
- A compute tile is not 4 cores. `tiles_x9.json` lists 8 UHP cores, 6 DP cores and 72 SPE cores (8 clusters of 9). The power-gate domains are 8 UHP + 6 DP + 8 SPE clusters = 22 per tile.

Corrected DERIVED figure: 22 domains × 2 µF = 44 µF, plus 10 µF uncore = 54 µF at 0.4 V. C·V² = 54 µF × 0.16 V² = 8.6 µJ. Refill 1–5 µJ. E_cycle = 9.6–13.6 µJ.

Break-even t_be = E_cycle / P_saved, with P_saved 10–15 mW (DERIVED earlier, loose):

| E_cycle (µJ) | t_be at 10 mW (ms) | t_be at 15 mW (ms) |
|---|---|---|
| 9.6 | 1.0 | 0.6 |
| 13.6 | 1.4 | 0.9 |

Coordinator's own figures (4-core tile, 5 µF per core) give 0.4–1.0 ms. Both sets fall under 1.5 ms. The gate's threshold is about 1 ms. Still open: the rail capacitance per domain from the node team, since the 2 µF is a burst figure.

### P2: per-frame energy

Coordinator estimate: a core at about 5 W for a 3 ms frame uses about 15 mJ of dynamic energy. Pacing saves 60–84% of that, which is 9–12.6 mJ. The 5 W figure is not in v2-docs.

Leakage cost of stretching: a 04A decode cluster leaks about 4 mW (Sunset Cove table). Over the extra 4.5 ms that is about 18 µJ per cluster. The saving is about 500× that. The conclusion holds for any core drawing more than about 10 mW of dynamic power, so it does not hinge on the 5 W figure. The limit in section 3 still applies: UI, video and capped non-interactive content only.

## 3b. X9 director cores and sensor-to-cut latency budget (round 3, Dec 17)

### Director cores on X9: 9, PROPOSED

Working assumption from round 3 (coordinator): **9 director cores** on X9, one per compute tile, one per E1080 and one root. This is PROPOSED. Francis still picks between 8 and 9.

Two ways to count the scheduling load. Both use 10,000 events/s per unit steady, 100,000 events/s per unit in a V8 burst (assumptions), and 100 ns per decision (V1 bound).

| Count basis | Units | Burst load | On 9 directors | On 8 directors |
|---|---|---|---|---|
| Per physical core (upper bound, rounds 1–2) | 376 | 3.76 cores | 42% | 47% |
| Per V1 scheduling unit (SPE cluster counts as one) | 120 | 1.20 cores | 13% | 15% |

The second row follows V1: Venusmont's cluster presents "as a single scheduling unit to the Hardware Thread Director". The units are 32 UHP + 24 DP + 32 SPE clusters + 16 UHE + 16 LPE = 120. The round-1 figure therefore overstated the load by about 3×, and 42% is the upper bound.

Area: the V2 floorplan gives 6.8 mm² for 8 director cores on 06E (`packaging/floorplan-x9.md`), so a ninth core adds about 0.85 mm² (DERIVED, linear).

### Sensor-to-power-cut latency budget (sourced detect step)

| Stage | Budget | Source |
|---|---|---|
| Detect: comparator plus latch on the island sensor | 10–50 ns | Coordinator figure. Precedent: on-die droop detectors respond within one or two clock cycles ([arXiv 2501.18843](https://arxiv.org/html/2501.18843v1)), and StrongARM latch comparators resolve in tens of picoseconds ([Razavi, IEEE SSCM](https://www.seas.ucla.edu/brweb/papers/Journals/BR_SSCM_4_2020.pdf)). 10–50 ns leaves room for filtering and synchronising. |
| Fabric hop to the director | ≤10 ns | Shipping co-packaged-optics precedent, "under 10 ns per hop" (`foveros-2/ARCHITECTURE.md`). The FOveros 2.0 target is sub-100 ps plus router time. |
| HWTD decision | <100 ns | V1 TD page |
| Full tile power-cut | <1 µs | V1 TD page latency table |
| **Total, sensor to power cut** | **about 1.12–1.16 µs, so about 1.2 µs** (superseded by P9: 0.31 µs, section 3d) | sum of the rows above |

Round 2's 2.1 µs is superseded. The power-cut itself is now about 86–89% of the budget. The per-island regulator (about 1 ns, `nodes/04A/ELECTRICAL.md`, open) handles anything faster.

Scope: this path is for electrical events (droop, overcurrent, fault). Thermal sensors are slower, but Tj moves on millisecond time constants, so thermal events do not need this path. V1's thermal foresight covers them.

### C1 update: HWTD node

The V2 floorplan already places the Thread Director on **06E**, under a Francis node card (`packaging/floorplan-x9.md`, "always-on / mid-load logic 06E (… Thread Director = 8 director cores 6.8 mm²…)"). V1 says 04A (TD page) and 14A-E (hub). C1 for Francis is therefore: confirm 06E, which differs from both V1 values.

## 3c. Round 3 proposals (PROPOSED, with figures)

None of P5–P8 changes a V1 spec. P8 is a Francis call under his reliability rule.

### P5. Two-level director hierarchy: tile leaves plus a root

What: each director owns its tile's units and decides alone. The root owns the LP Island and every decision that spans tiles: tile power-cuts, cross-tile migrations, AFFINITY changes and the package power budget.

Load per director, V8 burst (unit basis above, assumptions as in 3b):
- Compute-tile leaf: 8 UHP + 6 DP + 8 SPE clusters = 22 units × 100,000/s × 100 ns = **22%**.
- E1080 leaf: GPU dispatch only. Its load is not sized in this thread; it is the Elementalist thread's to size.
- Root: LP Island 32 units → 32%, plus cross-tile decisions at 5% of all 12 M events/s (assumption) → 6%. Total **about 38%**.

Every director stays under the 50% target. Without the hierarchy, the root would see all 12 M events/s and run at 120%.

Latency: a leaf decision stays at <100 ns. A cross-tile decision adds one fabric hop each way (≤10 ns each) plus a root decision: about 220 ns worst case. That is still under V1's 100–500 ns GPU path-swap row and far under the 1 µs tile cut.

### P6. Fixed-latency policy tables

What: each director decides by table lookup, not by running code, so every decision takes the same time. The LPNPU co-pilot learns and writes new entries in the background (on Core i500, which has no LPNPU, the GNA writes them; section 3i). This is how V1's "the prediction model updates from every observed run" lands in silicon without ever stalling a decision.

Table size (DERIVED): 6 dispatch classes (V1's 5 core classes plus MESH/BVH) × 6 AFFINITY profiles (V1: Supersaver, Casual, Balanced, Performance, Performance+, Unleashed) × 16 thermal bins × 16 load bins × 3 thread kinds (V1: latency-, throughput-, memory-bound) = 27,648 entries. At 8 bytes per entry that is about 221 KB per director, or about 2.0 MB across 9 directors. The tile catalog already budgets SRAM "state tables" for HWTD.

Latency: one SRAM read of about 1 ns (assumption, 06E SRAM) plus a few cycles of compare. Worst case equals typical, so V1's "<100 ns" holds at the far tail as well as on average.

Gain: no long-tail decisions. Learning never stalls a decision.

### P7. Per-thread energy metering

What: HWTD already knows which thread runs on which island, and the per-island regulators already report current. HWTD multiplies them and accumulates energy per hardware thread. The OS reads measured battery use per app, not an estimate.

Figures:
- Current resolution: 16-bit sense across the 60 A operating peak, about 0.92 mA per step (`nodes/06E/ELECTRICAL.md`). That is about 0.23 mW at 0.25 V. Gated and retention islands use a 1 µA step.
- Storage: 400 logical threads (X9) × 64-bit counters = 3.2 KB per package.
- Shared blocks (Xeon and Ultra: Kache Kore, fabric, ZAM, DDR6; other families per section 3i): energy split by access counts. That part is an estimate, not a measurement.
- Cost: one multiply-accumulate per decision on data HWTD already has. Negligible area and power, so it fits the zero-cost rule.

Product line: battery use per app is metered in silicon, down to fractions of a milliwatt.

V1 check: V1 telemetry covers "instruction profiling, branch accuracy, and bandwidth monitoring". It has no energy metering. This is new.

### P8. Lockstep root director (Francis call)

What: the root runs as a lockstep pair. Both copies make every decision and a comparator checks them. A mismatch holds the decision and retries it.

Why: the root is a control choke point. Francis's reliability rule allows twins only at choke points, and the coordinator notes HWTD may count as one (C6). The approved DICE latches at HWTD control protect state. Lockstep also catches logic upsets in the decision itself.

Figures: about 0.85 mm² on 06E for the second copy (DERIVED from 6.8 mm² / 8). The compare adds about one cycle to root decisions only, under 1 ns. Leaf directors stay single.

Trade-off: a tenth director core of area. If Francis rules no twin here, the DICE latches alone remain.

## 3d. Round 4 (Dec 17): decision quality, metering accuracy, faster cut, root idle power

Scripts: `sim/placement_oracle.py` and `sim/energy_metering.py` (this folder). Both are models on synthetic inputs. Every class parameter in them is an assumption and is listed at the top of each script.

### Burst load, both counts kept (clarifies 3b)

| Counting basis | Units on X9 | Burst load | On 9 directors |
|---|---|---|---|
| Per physical core | 376 | 3.76 cores | 42% |
| Per V1 scheduling unit (an SPE cluster is one unit, per V1 Venusmont) | 120 | 1.20 cores | 13% |

These are the same load counted two ways, not a 3× gain. The per-core figure is the upper bound. The per-unit figure is what HWTD sees if, as V1 says, a cluster presents as one unit.

E1080 leaf load (closes the open item, from the Elementalist thread, PR 527 `clocks.md`): about 1.5 decisions/µs at burst, which is about **15%** of a leaf. The root gets about 0.4 decisions/µs from the GPUs (4%). With P5's 38%, the root is at about **42%** in a burst, still under the 50% target.

### Decision quality against an offline oracle

Method:
- Oracle: an offline ILP over the whole trace (scipy `milp` with HiGHS), minimising the sum of per-epoch EDP plus migration cost, under per-class capacity on X9.
- Where capacity is slack, the ILP separates per thread. A Viterbi DP solves it exactly in that case. The script checks ILP = DP on a slice: relative difference 1.7e-16.
- Where capacity binds (game + stream + compile, where LPE demand peaks at 20 against 16 cores), the joint ILP runs in 100-epoch windows.
- Epoch = 100 µs. Latency-kind work must finish within half an epoch, and a miss costs 10× EDP (assumption).
- HWTD: predicts the next epoch's thread kind at 90% accuracy (assumption; Padmanabha et al. report 70% at a 300-instruction grain, so a 100 µs grain is easier). It migrates only when the predicted gain beats the migration cost, and it respects capacity.
- OS-tick baseline: the same rule, but it sees the thread kind only once per 1 ms tick.
- Misplacement: a decision that costs more than 1% above the oracle's choice for that epoch.

Results (synthetic traces, model):

| Workload | Threads | Decisions | EDP gap, HWTD | EDP gap, OS tick | Misplacements per 1,000, HWTD | Misplacements per 1,000, OS tick |
|---|---|---|---|---|---|---|
| Game + stream + compile | 42 | 39,092 | **2.0%** | 53.3% | **15** | 236 |
| Video call + office | 6 | 3,037 | **6.3%** | 65.8% | 281 | 355 |
| Battery idle + notifications | 4 | 195 | **2.7%** | 2.7% | 103 | 103 |

Reading the results:
- Under heavy mixed load, HWTD lands within about 2% of the oracle's EDP. A 1 ms reaction time costs about 53%.
- Video call + office has the highest HWTD gap, 6.3%. Its threads change kind often, and a 10% kind misprediction plus migration hysteresis costs more there. Better LPNPU prediction is the lever.
- Battery idle shows no difference between HWTD and the OS tick, because the threads barely change kind. Its gap is the oracle's foreknowledge of when to move during sleep.
- These are synthetic traces. Captured traces (gem5, or a hardware capture of the three workloads) are the next step. The script takes any trace in the same form.

### P7: energy metering accuracy

Model (`sim/energy_metering.py`):
- The rail current is the ground truth. Gain error is ±3%, fixed per part; the precedent is a smart power stage stating "±3% accuracy current monitor" ([Renesas ISL99227](https://www.renesas.com/en/products/isl99227)). Voltage setpoint error is ±0.4–0.8% (1–2 mV at 0.25 V). Quantization is 0.92 mA per step.
- On a shared core, each thread's share is the rail energy times its event-weighted share. The weights are re-fitted every 1 ms by non-negative least squares against the rail.
- Hidden effects the model must absorb: per-event energy drifts ±15% with phase, and each thread differs by a hidden ±20% factor per 50 ms phase. Static leakage is split by time share.

Per-thread energy error over 1 s, against the true energy, 60 trials each:

| Core type | Mean error | 95th percentile | Max |
|---|---|---|---|
| Single-thread core (UHP, SPE, UHE, LPE) | ±1.6% | ±3.3% | ±3.5% |
| SMT-shared core (DP Sunset Cove, P-SMT) | ±2.0% | ±4.6% | ±6.8% |

The single-thread figure is set almost entirely by the sensor gain error. Trimming gain at test to ±0.5% would bring it near ±1% (estimate, not run). For context, RAPL against measured DRAM power matched within 5–20% in Weaver et al. ([MEMSYS 2016](https://web.eece.maine.edu/~vweaver/projects/rapl/2016_memsys_rapl.pdf)).

Product line: per-app battery use metered within about ±3% on single-thread cores and ±5% on shared cores (95th percentile).

### P9. Staged gate fingers: a 200 ns tile cut

What: the tile's power switch is split into 8 fingers that open in turn, 25 ns apart, so the cut takes about 200 ns instead of V1's "<1 µs". It is an improvement inside V1's figure, not a change to it.

Neighbour disturbance: cutting a load makes the shared upstream rail overshoot by about L·di/dt. Worst case is a fault cut of a full 30 A island step (`nodes/04A/ELECTRICAL.md`):

| Upstream loop inductance (assumption) | Overshoot, 200 ns staged | Overshoot, unstaged (about 1 ns) | Shortest cut for ≤5 mV |
|---|---|---|---|
| 10 pH | 1.5 mV | 300 mV | 60 ns |
| 20 pH | 3.0 mV | 600 mV | 120 ns |
| 50 pH | 7.5 mV | 1.5 V | 300 ns |
| **0.03–0.4 pH (04A domain loop, PR 586)** | **0.005–0.06 mV** | **0.9–12 mV** | **0.2–2.4 ns** |

A 200 ns cut stays under 5 mV on neighbouring domains if the loop inductance is 33 pH or less. The per-island regulators (about 1 ns response) and the 2 µF/core decap absorb what is left. An idle-tile cut (the normal case) interrupts only leakage, about 25–38 mA at 0.4 V, so it is far below this.

Wake is the other direction. Each domain charges 2 µF to 0.4 V, which is 0.8 µC. Over a 200 ns finger ramp that is about 4 A per domain. That fits the 04A rule that HWTD ramps wakes over 10 ns or more.

Note (round 6): the 04A sheet now gives the domain loop inductance as 0.03–0.4 pH (PR 586), two orders below the table's assumptions. Neighbour disturbance is no longer a constraint on the cut: a 200 ns staged cut moves a neighbour by at most 0.06 mV. The fingers stay as a wake-inrush and switch-stress measure only. At 0.4 pH even a 2.4 ns cut stays within 5 mV (30 A / 2.4 ns × 0.4 pH = 5 mV, coordinator-checked), which gives the stretch figure below.

**Sensor-to-cut budget with P9:**

| Stage | Budget |
|---|---|
| Detect (comparator plus latch) | 10–50 ns |
| Fabric hop | ≤10 ns |
| HWTD decision | <100 ns |
| Staged tile cut (P9) | about 200 ns |
| **Total** | **0.31 µs** (up to 0.36 µs with the slowest detector) |

Sensor-to-cut: **0.31 µs** (grounded). Stretch: **about 0.12–0.16 µs** (detect 10–50 ns + hop ≤10 ns + decision <100 ns + cut ramp about 2.4 ns). What has to come true: the rail current ramps down over about 2.4 ns instead of 200 ns. The 04A thread estimates the switch itself opens in about 0.1–0.3 ns (staged fingers with local drivers, about 6–10 nF total gate load, about 3 nJ per cut; estimate, not on the 04A sheet), so the switch is not the limit; the 2.4 ns is a deliberate ramp set by L·I/5 mV at 0.4 pH (0.18 ns at 0.03 pH). V1's "<1 µs" cut stays the V1 figure; both sit inside it. P9 is PROPOSED.

### Root director idle power (for the hub's family idle ledger)

Case: display at 0 Hz and only the root director awake on 06E. Every figure is DERIVED from the assumptions stated.

| Term | 40 °C | 85 °C | Basis |
|---|---|---|---|
| Leakage, logic and 221 KB tables | about 0.001 mW | about 0.03 mW | About 30 M transistors, about 0.1 µm width each, half off (assumption). 06E Ioff is 0.88 pA/µm at 0.25 V and 25 °C, about 2.6 pA/µm at 40 °C, and about 66 pA/µm at 85 °C (from the 06E sheet's 75 pA/µm at 0.30 V, scaled to 0.25 V). |
| Event decisions | about 0.002 mW | about 0.002 mW | 1,000 events/s × about 2 nJ per decision (20 mW active for 100 ns, assumption) |
| Fast-wake clock source | 0.05–0.2 mW | 0.05–0.2 mW | Low-power oscillator kept running so the root wakes in nanoseconds; PLL off (assumption) |
| Sensor comparators it watches | about 0.03 mW | about 0.03 mW | 32 comparators × about 1 µW (assumption) |
| **Total** | **about 0.08–0.23 mW** | **about 0.11–0.26 mW** | |

The root idles at about 0.1–0.3 mW, well under the hub's current 1–10 mW estimate. The clock source dominates. Leakage only matters at 85 °C, and even there it is about a tenth of the total.

Ways to beat it: run the root from the 32 kHz always-on clock between events and accept a microsecond wake, which brings it to about 0.04 mW.

## 3e. Round 5 (Dec 17): LPNPU phase forecasting for the video-call case

Script: `sim/forecast_sweep.py`. It is a model on synthetic traces, run on a fresh draw of the video call + office scenario, with the same statistics as round 4.

Targets set by the coordinator: under 50 misplacements per 1,000 decisions, and under 3% EDP gap.

### P10. Forecast-horizon placement (receding horizon)

What: the LPNPU forecasts each thread's kind for the next h epochs. Each epoch, HWTD runs a Viterbi over that forecast window from the thread's current class and takes only the first step. With a perfect forecast over the whole trace, this equals the oracle.

Sweep results: EDP gap and misplacements per 1,000, by forecast accuracy (rows) and horizon h in 100 µs epochs (columns).

| Accuracy | h = 1 | h = 4 | h = 10 (1 ms) | h = 20 | h = 40 |
|---|---|---|---|---|---|
| 88% | 8.2% / 409 | 2.3% / 77 | **2.1% / 25** | 0.9% / 17 | 2.7% / 13 |
| 90% | 8.2% / 409 | 2.3% / 76 | **2.0% / 23** | 0.8% / 15 | 2.6% / 11 |
| 95% | 6.7% / 409 | 0.8% / 74 | 0.4% / 17 | 0.7% / 10 | 0.2% / 5 |
| 99% | 6.7% / 409 | 0.6% / 71 | 0.1% / 8 | 0.1% / 3 | 0.1% / 2 |
| 100% | 6.7% / 409 | 0.6% / 71 | 0.1% / 8 | 0.1% / 3 | 0.1% / 2 |

What the sweep shows:
- **The horizon matters more than the accuracy.** A one-epoch forecast cannot get under 400 misplacements per 1,000, even when it is perfect, because it cannot see that a move will pay back later.
- **Answer to the coordinator's question:** 88% accuracy with a 1 ms (10-epoch) horizon meets both targets, at 25 per 1,000 and a 2.1% gap. 88% is what a plain online Markov predictor already reaches on this trace (88.4%, measured in the script).
- Pushing accuracy to 95% with a 1 ms horizon gives 17 per 1,000 and a 0.4% gap.
- Very long horizons at low accuracy pay for compounding forecast errors (2.7% at h = 40, 88%).

Caveat: the model uses the same accuracy at every depth. A real predictor loses accuracy further ahead, so the 1 ms point is the safe one to quote.

### Predictor choice

Real video calls have a rhythm, such as 10 ms audio packets and 33 ms video frames. On a synthetic trace with a 10 ms rhythm (3% jitter), a period detector reaches **95.6%** and a first-order Markov predictor only 45.9% (script, `periodic_trace`). The LPNPU should run both and use whichever is scoring better per thread. Both are tiny: 16 counters per thread for Markov, and one period register plus a short history for the period detector.

### Cost

- Plan compute: 400 threads × 10 epochs × 25 operations per 100 µs is about 0.01 TOPS. That is about 0.01% of the LPNPU's 88 TOPS (V1).
- Where it runs: the LPNPU computes each thread's 1 ms plan in the background and writes it into the P6 policy tables. The director follows the plan in its usual <100 ns. A sensor event (P4) overrides the plan at once.
- V1 change: none. It is how V1's "Prediction, Not Reaction" and the LPNPU co-pilot are carried out in silicon.

## 3f. Round 6 (Dec 17): real predictors on gaming, compile and video traces

Script: `sim/predictor_depth.py`. A model on synthetic traces, not a measurement. 2,000 epochs of 100 µs (200 ms) per trace. Oracle: exact per-thread DP from `placement_oracle.py`.

Traces:
- **Gaming** (60 fps with Druid): a CPU render thread with a 16.7 ms frame (167 epochs): game logic (latency), draw submission (throughput), memory-bound culling, then waiting on Druid. Plus a 10 ms audio thread and 4 job-system workers locked to the frame with 10% per-epoch noise. Frames wobble by ±2 epochs.
- **Compile / build**: 24 compiler processes with long throughput and memory-bound phases and no rhythm, plus a link-like latency thread and a build driver.
- **Video call**: 30 fps video (333 epochs), 10 ms audio, a frame-locked UI thread and 3 office threads.

### Predictor (runs per thread, history only)

- Markov: 16 transition counters; a d-step forecast follows the likeliest chain.
- Period: a 5-epoch majority filter removes one-epoch flips. Every lag from 10 to 250 epochs is scored on active epochs only, with ±2 epochs of tolerance for frame wobble; the shortest lag within 0.03 of the best wins, so 2P never beats P. Forecasts re-anchor the phase every epoch (the shift in −3…+3 that best fits the last 40 epochs).
- Arbitration: the period forecast is used only while its own tracked hit rate over the 1 ms horizon beats Markov's. Without this, short false periods on the compile trace cut its depth-1 accuracy from 98% to 90%.
- Detected periods on gaming: 163–168 epochs on the frame-locked threads (true 167) and 98 on audio (true 100).

### Accuracy versus forecast depth (active epochs)

Depth d is how many 100 µs epochs ahead the forecast lands. "Persistence" repeats the last kind and is the reference.

| Trace | Predictor | d = 1 | d = 2 | d = 5 | d = 10 (1 ms) | d = 20 (2 ms) |
|---|---|---|---|---|---|---|
| Gaming | Hybrid | 81.9% | 79.8% | 76.0% | **70.0%** | **59.5%** |
| Gaming | Persistence | 78.9% | 76.1% | 68.0% | 54.2% | 30.8% |
| Compile | Hybrid | 98.0% | 96.4% | 92.0% | **85.9%** | 75.9% |
| Compile | Persistence | 98.4% | 96.8% | 92.5% | 86.2% | 76.2% |
| Video call | Hybrid | 85.2% | 76.9% | 57.9% | **39.6%** | 27.0% |
| Video call | Persistence | 85.3% | 77.0% | 56.6% | 35.6% | 21.8% |

This replaces round 5's "same accuracy at every depth" assumption. Accuracy decays with depth on every trace. The frame rhythm is where the predictor earns its keep: on gaming at 2 ms it is right twice as often as persistence (59.5% against 30.8%). On compile there is no rhythm, the hybrid falls back to Markov and matches persistence. On the video trace, the office threads are random at 1 ms and dominate the active epochs, so depth-10 accuracy stays near 40% whatever the predictor.

Per thread on gaming at d = 10: render thread 82%, audio 51%, workers 67–70% (their 10% noise is not predictable by anything).

### P10 placement with these forecasts (h = 10, 1 ms)

Two cases. **Classified on the fly**: HWTD knows this epoch's kind (V1 classifies in <100 ns of a 100 µs epoch) and the forecast plans the next 9 epochs. This is the normal case and matches round 5's set-up. **Forecast only**: classification arrives a whole epoch late, as a stress case.

| Trace | Hybrid, on the fly | Persistence, on the fly | Perfect forecast | Hybrid, forecast only | Persistence, forecast only |
|---|---|---|---|---|---|
| Gaming | **0.4%, 16/1,000** | 0.5%, 22/1,000 | 0.1%, 2/1,000 | 53.7%, 103/1,000 | 61.7%, 130/1,000 |
| Compile | **0.2%, 4/1,000** | 0.2%, 4/1,000 | 0.1%, 1/1,000 | 4.3%, 18/1,000 | 3.7%, 15/1,000 |
| Video call | **2.6%, 35/1,000** | 2.5%, 32/1,000 | 0.6%, 23/1,000 | 33.5%, 48/1,000 | 35.4%, 46/1,000 |

(EDP gap above the oracle, misplacements per 1,000 decisions.)

What this says:
- **With on-the-fly classification, placement is within 0.2–2.6% of the oracle on all three traces.** Most of the gain over round 4's OS tick (53–66%) comes from deciding every 100 µs with a 1 ms plan, not from deep forecast accuracy. The hybrid's edge over plain persistence is small for placement: gaming 16 against 22 misplacements per 1,000.
- **Placement is not where forecast depth matters most.** Where it matters is in preparing ahead: V1's "frequency scaling, voltage adjustment, and cache pre-warming before threads become runnable". Those steps need to know 1–2 ms ahead, and that is where the hybrid is 1.3–1.9× more often right than persistence on gaming.
- **Classification must never fall a full epoch behind.** Forecast-only placement costs 34–54% on the rhythmic traces. This backs V1's <100 ns decision as a hard requirement, and P4's event-driven sensors.
- Round 5's grounded line (88% at 1 ms: 2.1%, 25/1,000) stays a fair middle figure. Gaming reaches 0.4% at a measured 70% because the current epoch is always known.

Product line, gaming at 60 fps: **HWTD places threads within 0.4% of a perfect-foresight scheduler, and calls the render thread's next frame 2 ms ahead twice as often as a reactive scheduler.**

### When the LPNPU is power-cut: the fallback predictor

V1 already answers who predicts. The TD page says the GNA "handles continuous, microwatt-class signal classification … so prediction never sleeps even when the LPNPU does." So the V1 fallback is the **GNA**, not the director cores, and this thread does not propose a new home for it.

**Conflict C8 (for Francis's list):** 87 SKU pages say the LPNPU "never powers down". The TD page says it can sleep ("even when the LPNPU does"). These agree only if "never powers down" means it keeps its state while sleeping. HWTD gates everything in V2, so the TD page's wording fits better. Needs a ruling. No change proposed here.

What the fallback must run is the round-6 hybrid predictor above, and it is small enough for the GNA or the root director. Cost, in hardware form (2-bit kinds packed into 64-bit words; the period scan kept as running per-lag counters instead of the script's batch rescan):

| Part | Work per active thread per epoch | State per thread |
|---|---|---|
| Markov update and 10-step chain | about 40 ops | 16 counters, 16 B |
| Period scan (240 lags, ±2 tolerance) | about 150 ops: one packed compare of the new kind against the last 252, shift-OR for tolerance, bit-sliced counter add | 252-epoch history 63 B + 240 counters 240 B |
| Phase re-anchor (7 shifts × 40 epochs) | about 30 ops | — |
| Arbitration scoring | about 20 ops | 2 registers |
| **Total** | **about 250 ops** | **about 0.35 KB** |

| Case | Active threads | Compute | Power at 1–3 pJ/op (assumption, 06E logic at 0.25–0.30 V) | State |
|---|---|---|---|---|
| Idle with the LPNPU cut (browsing, video, meeting on battery) | 20 | 50 MOPS | **0.05–0.15 mW** | 7 KB |
| Busy (LPNPU is awake in practice) | 400 | 1 GOPS | 1–3 mW | 140 KB |

At 20 threads, this is microwatt-to-tenth-of-a-milliwatt class, so it fits the GNA's V1 "microwatt-class" role and needs no director core. The 400-thread row is the bound if it ever had to run with the LPNPU off under full load; it is still under 0.3% of a 1.4 W LPNPU budget. Round 5's 0.01 TOPS estimate (plan compute on the LPNPU) is unchanged; this adds the per-thread period scan it left out.

What is lost with the LPNPU off: only the learned model's long-range patterns (app launches, user habits). The frame and packet rhythms that drive placement are caught by this predictor alone, at the accuracies in the table above.

V1 change: none (GNA fallback is V1). New: the C8 wording conflict, and the predictor's size.

## 3g. Round 9 (Dec 17): P11 Island Reflex, a hardwired freeze-then-confirm path

Script: `sim/reflex_trip.py`. It is arithmetic on stated inputs, not a simulation or a measurement.

### What already exists (not re-proposed)

- **Droop:** droop detectors with adaptive clock stretch act within 1–2 cycles (Solar P1; 04A and 06E ELECTRICAL).
- **Overvoltage:** each per-island regulator has an output clamp and disconnect at the fused maximum: 1.0 V on 04A, about 0.9 V on 06E (voltage ladder, Francis card).
- **Hard short:** the fault survival rating is 220 A per core rail, with the short clamped and the island disconnected (current ladder, Francis card). Both node sheets leave the disconnect's response time open.

Nothing covers the band between the 60 A operating peak and the 220 A fault: a core drawing far more than any workload should, but not yet a short. Today that case goes through the director path, at 0.31 µs grounded or 0.12–0.16 µs stretch. Most of that time is detection plus decision.

### P11. Island Reflex (PROPOSED)

What: each core island gets a local trip path that acts without the director, then hands the decision to it.

1. **Sense.** A comparator reads the voltage drop across the island's own power-switch header, which acts as a free current shunt. The 04A thread estimates the header at 0.12 mΩ. At the trip threshold, 1.5× the operating peak (90 A), the drop is 10.8 mV, against 7.2 mV at peak. A trimmed comparator offset of about 0.5 mV keeps the two apart.
2. **Freeze, state kept.** After two consecutive samples above the threshold, the island's root clock gate stops the clock. The registers keep their state, and switching current stops within a cycle.
3. **Cut only if the current does not fall.** If the current is still above the threshold 2 ns after the freeze, it is not workload current, because the clock is stopped. The island's power switch then opens, ramping slowly enough to keep neighbours within 20 mV. That 20 mV sits inside the 15–20 mV unplanned-droop budget that the neighbours' own clock stretch already absorbs.
4. **Director confirms.** The trip latch reaches the director over one fabric hop (≤10 ns), and the director decides in under 100 ns.
   - After a freeze, it either resumes the island (a false trip loses no state) or holds it and migrates the work.
   - After a cut, it logs a fault, re-dispatches the work and reports to the ageing and security paths.
   - It can also re-arm the trip or retune each island's threshold.

Budget:

| Stage | Time |
|---|---|
| Comparator on header drop | 0.3–1.0 ns |
| Persistence filter (2 samples at 1 GHz) | 1.0–2.0 ns |
| Local wire to clock gate and switch drivers | 0.05–0.1 ns |
| Island clock gate (1 cycle at 5 to 1 GHz) | 0.2–1.0 ns |
| **Freeze, state kept** | **1.6–4.1 ns** |
| Then for a cut: 2 ns check that current fell, switch opens in 0.1–0.3 ns (04A thread estimate), ramp keeps neighbours ≤20 mV | |
| **Hard cut at 90 A** | **3.8–8.2 ns** (ramp 0.14–1.8 ns at 0.03–0.4 pH) |
| **Hard cut at 220 A** | **4.0–10.8 ns** (ramp 0.33–4.4 ns) |
| Director confirms | about 110 ns after the latch |

The coordinator asked whether the reflex can reach 20–50 ns. It reaches **about 2–4 ns to freeze and 4–11 ns to cut**, about 5× under that target and 30–80× faster than the director path (0.12–0.31 µs).

Why it matters, in figures:
- Take a 30 A excess above what the regulator holds (90 A against 60 A), drawn from the 2 µF of burst decap per core (04A sheet).
- With the reflex, the island droops about **61 mV** by the time it freezes.
- Through the director path, the same excess drawn from decap alone would collapse the rail first: the linear arithmetic gives 1.8 V of droop at 0.12 µs and 4.7 V at 0.31 µs. In practice the regulator current limit and the clamps catch it, but only after the island has browned out.
- So the reflex stops a runaway core before its own rail sags, and it gives the open "island disconnects" item on both node sheets a response time: **4–11 ns**.

False trips:
- The threshold sits 50% above the operating peak, and HWTD never schedules a step that large: every 30 A wake is planned and ramped.
- A false freeze costs about 0.11 µs of stall and loses no state. At one false trip per second, that is 0.11 ppm of throughput.
- A hard cut needs current that stays high with the clock stopped, and workload current cannot do that.

Cost (assumptions):
- **Area:** a comparator, a 2-flop filter, a latch and a few gates per island, about 100 µm² each, or about 0.01 mm² across 108 CPU islands.
- **Power:** 10–50 µW per active island for a comparator clocked at 1 GHz; a cut island's comparator is off with it. Under 0.1 mW at idle with a few islands awake, and about 1–5 mW with all 108 active.
- **Rule fit:** P11 fits the zero-cost rule only if this counts as negligible. Francis decides.

Thermal is not on this path. Tj moves on millisecond time constants, so the 0.31 µs director path is already about 3,000× faster than needed. A local over-temperature comparator could share the trip latch as a backstop in case the director is unresponsive. That is optional and not sized here.

06E uses the same structure with its own header resistance and threshold. Not sized here; it needs the 06E header figure.

Trade-off for Francis: in its first few nanoseconds the reflex acts without HWTD, and Francis's rule is that HWTD gates everything. The reflex never chooses a placement, clock or power state: it only freezes, and HWTD then decides everything, including whether to resume. In this it is like the decided clamps and the clock stretch, which already act below HWTD. Whether a freeze reflex fits the rule is Francis's call.

V1 change: none. V1's tile power-cut <1 µs and decision <100 ns both stand. P11 extends the decided clamp and disconnect ladder.

## 3h. Round 10 (Dec 18): review answers, real-code traces, defaults taken

### "Ideal", defined

Every gap in these notes is measured against the same **ideal**: the offline oracle. It knows every thread's future kind and work for the whole trace. With that knowledge it picks the class path that minimises total EDP plus migration cost, under the same class and migration costs the policies use (`placement_oracle.py`). Where capacity is slack it is solved exactly per thread with a Viterbi DP; where capacity binds, it is solved as a windowed ILP. The ILP and DP agree to 1.7e-16.

No online scheduler can beat it, so a gap of 0% means "as good as perfect foresight". Gap = (policy − ideal) / ideal, summed over the whole trace. The 0.2–6% figures of rounds 4–6 are this gap.

### Real-code traces (replacing synthetic traces as the headline)

Script `sim/real_traces.py`, data `sim/traces/callgrind_windows.csv` (14,172 windows).

The programs are real, unmodified binaries:
- GCC 13 `cc1` compiling three Lua 5.4.6 source files (lvm.c, lparser.c, lcode.c);
- SQLite 3.45.1 running a 60,000-row query mix;
- FFmpeg with libx264 encoding 30 frames;
- the Lua 5.4.6 interpreter running a script.

Each ran under Valgrind callgrind with cache and branch simulation, dumping counters every 100,000 basic blocks (about 0.5–1.6 M instructions per window). Each window is then labelled with one of V1's three kinds:
- **memory-bound**: at least 20 L1D misses or 1 LL miss per 1,000 instructions;
- **latency-bound**: otherwise, at least 12 branch mispredicts per 1,000 instructions;
- **throughput-bound**: everything else.

Limits:
- The cache and branch behaviour comes from callgrind's simulator, not a hardware PMU (this container exposes none).
- Callgrind runs one thread at a time, so thread timing is not captured. The threads are combined into workloads, and the encoder is paced at 30 fps by spreading its windows over 30 frames.
- A real-time capture of a game, with per-thread hardware counters, is the remaining step. It needs a machine with PMU access, such as Francis's PC.
- No published per-thread kind trace at 100 µs grain was found to use instead.

| Workload (real code) | Kinds (lat / thr / mem / sleep) | Forecast accuracy (d = 1 / 10 / 20) | HWTD gap to ideal | HWTD misplaced per 1,000 | OS 1 ms tick gap | OS misplaced per 1,000 |
|---|---|---|---|---|---|---|
| Compile: 3 × gcc cc1 | 62 / 31 / 7 / 0% | 87.9 / 76.8 / 75.1% | **0.01%** | **<0.5** | 87.7% | 187 |
| Video encode 30 fps + SQLite | 13 / 43 / 2 / 42% | 98.1 / 92.9 / 89.2% | **0.01%** | **<0.5** | 11.1% | 30 |
| Lua script + SQLite | 9 / 87 / 4 / 0% | 97.2 / 92.1 / 89.9% | **0.02%** | **<0.5** | 8.1% | 57 |

What the real code shows:
- Real program phases are longer and steadier than the synthetic traces. HWTD, which classifies on the fly and plans 1 ms ahead, lands within **0.01–0.02% of ideal** with essentially no misplacements.
- The 1 ms OS tick is 8–88% off ideal. The compiler is worst, because real compilers switch between branchy latency-bound code and throughput code faster than a 1 ms tick can see.
- The synthetic traces (rounds 4–6: 0.2–6%) are now the stress case. They have 10% per-epoch noise, which real code does not show.

### What a misprediction costs

There are two kinds of error, and they cost very different amounts:
- **Forecast miss** (the 1 ms plan guessed the wrong kind). The on-the-fly classification corrects the placement within the same epoch. What is lost is a wasted pre-warm (a cache pre-load or DVFS pre-scale), bounded by the 1–5 µJ cache refill of section 3a. Forecast misses run 2–12% at d = 1 on the real traces.
- **Misplacement** (the thread runs an epoch on a worse class than ideal). Measured on the real traces, a misplaced epoch costs:

| | Extra EDP for that epoch | Extra energy | Rate on real code |
|---|---|---|---|
| HWTD | +35–56% | +30–34 µJ | <0.5 per 1,000 |
| OS 1 ms tick | +99–458% (deadline misses on latency phases) | +1.8–3.7 µJ | 30–187 per 1,000 |

HWTD's rare misplacements are migrations that did not pay back, which is why they are energy-heavy. The tick's misplacements are latency phases stuck on slow cores, so they are deadline-heavy.

### Source for <100 ns classification

- V1's figure is a decision in <100 ns (TD page). In V2, a decision is one SRAM table read of about 1 ns plus a few compare cycles (P6). Classification reads counters that update every cycle, so the decision has 100× headroom.
- Shipping precedent: Intel's first-generation Thread Director "can also detect the instruction mix (scalar/vector) used in any given thread at a nanosecond granularity" ([Tom's Hardware, Architecture Day 2021](https://www.tomshardware.com/features/intel-architecture-day-2021-intel-unveils-alder-lake-golden-cove-and-gracemont-cores/2)). The same article says its per-core power microcontroller "collects similar data on the order of microseconds instead of milliseconds".
- The V1 HWTD takes the next step: it acts on that classification itself instead of passing it to the OS.

### Metering: ±1% per rail, µW resolution

Run `TRIMMED=1 python3 sim/energy_metering.py`. Same model as round 4, with the sensor gain trimmed at test to ±0.5% and the rail voltage measured to ±0.2% instead of taken from the setpoint.

| Case | 95th percentile error | Max | Basis |
|---|---|---|---|
| Per rail / single-thread core, round 4 | ±3.3% | ±3.5% | ±3% IMON, untrimmed |
| **Per rail / single-thread core, trimmed** | **±0.58%** | **±0.64%** | ±0.5% gain, ±0.2% V |
| SMT core, per thread, trimmed | ±3.9% | ±5.5% | limited by splitting energy between two threads, not by the sensor |

- Precedent for a ±0.5% gain: TI's INA228 power monitor ships with "±0.05% (maximum)" gain error and "0.5% full scale" power accuracy ([TI INA228](https://www.ti.com/product/ina228)). The ±0.5% used here is 10× looser than that part.
- Resolution: the current ladder's minimum step is 1 µA (04A and 06E, Francis card), which is **0.25 µW at 0.25 V**. Per-rail metering reaches **±1% with µW resolution**. The per-thread split on SMT cores stays at about ±4% (95th percentile).

### Root director in microwatts

Round 4 put the root at 0.08–0.26 mW, with the always-running fast-wake oscillator as the largest term. The µW version, PROPOSED:
- No clock runs between events. A sensor event starts a local ring oscillator, which runs for one decision and then stops (assumption: start-up of a few ns, which fits inside V1's <100 ns decision).
- The sensor comparators the root watches are nW-class event comparators. Precedent: wake-up circuits at 5.8 nW (wake-up timer) and 22.3 nW (wake-up receiver, JSSC 2020); 100 nW per comparator here is conservative.

| Term | 40 °C | 85 °C |
|---|---|---|
| Leakage, logic and 221 KB tables (06E, round 4) | about 1 µW | about 30 µW |
| Decisions, 1,000 events/s × 2 nJ | about 2 µW | about 2 µW |
| 32 event comparators × 0.1 µW | about 3 µW | about 3 µW |
| Clock between events | 0 | 0 |
| **Root idle total** | **about 6 µW** | **about 35 µW** |

That is 15–40× below round 4, with no loss of wake speed.

### Island Reflex: freeze or real rail cut?

Both, in sequence, and they are different actions:
- **Freeze, 1.6–4.1 ns.** The island's clock stops and its state is kept. Rail power stays on. This is the default reflex for any trip.
- **Real rail cut, 3.8–8.2 ns at 90 A and 4.0–10.8 ns at 220 A.** The island's power-switch header opens and the rail-side current falls to zero. This happens only if the current stays above the trip 2 ns after the freeze, which means it is not workload current. State is lost, as it is with any rail cut.
- The 4–11 ns figure is the **real rail cut**.

Sources for the header ramp:
- **Switch open, 0.1–0.3 ns.** Estimate from the 04A thread: staged fingers with local drivers and about 6–10 nF of total gate load. Not yet on the 04A sheet; the coordinator approved adding it as Proposed.
- **Ramp, 0.14–4.4 ns.** Set by L·ΔI / ΔV with the 04A domain loop of 0.03–0.4 pH (PR 586) and a 20 mV neighbour limit. This is arithmetic, not a measurement.
- **Precedent for nanosecond core power-gate transitions.** Jeong, Kahng et al. ("MAPG: Memory Access Power Gating", DATE 2012) give staged power-gate wake-up latencies of 5.0–14.2 ns for a 32 nm high-performance core, with a two-stage minimum of 2 × 5.08 ns ([paper](https://vlsicad.ucsd.edu/Publications/Conferences/280/c280.pdf)). Switch-off is faster than wake because no rail has to be recharged; the paper sequences the clock off first, then the switches. P11 follows the same order: freeze, then cut.

### HWTD subsystem power, against V1's "~2-3W Typical"

V1's data sheet gives HWTD "Power draw ~2-3W Typical". V2's bottom-up figure for the director logic is far lower:

| Term | Steady interactive | V8 burst |
|---|---|---|
| Decisions: 1.2 M (unit basis) to 3.8 M (core basis) events/s × 2 nJ | 2–8 mW | 24–75 mW |
| Director clocks and pipelines, 9 × about 5 mW (assumption) | 45 mW | 45 mW |
| Island Reflex comparators, 108 islands | 1–5 mW | 1–5 mW |
| **Director subsystem** | **about 0.05 W** | **about 0.07–0.13 W** |
| LPNPU co-pilot (V1, <1.4 W) when awake | up to 1.4 W | up to 1.4 W |

**C9 (new, for the list):** V1's "~2-3W Typical" reads as the whole scheduling function including the LPNPU. V2's director logic is about 0.05–0.13 W, and LPNPU plus directors stays under 1.6 W. **Default taken (PROPOSED):** keep V1's figure on pages as the ceiling of the scheduling function, and give the V2 breakdown in the notes.

### Defaults taken on open questions (PROPOSED; all stay on Francis's list)

These are not node decisions, so the work does not wait on them. Each default is marked PROPOSED and can be reversed with one word.

| # | Question | Default taken | Why |
|---|---|---|---|
| C1 | HWTD node | **06E** | The V2 floorplan (Francis node card) already places it there; it fits always-on, mid-load logic. |
| C2 | 372 or 376 cores | **376** | The class counts and the X9 SKU agree; 372 is a stale sum. |
| C3 | OS baseline for "× faster" | **"<100 ns vs a ~10–50 µs OS context switch (500×)"**; the 1 ms tick only in the latency ladder | V1's stat strip already uses 500×; one baseline per claim. |
| C4 | PPW average +48% vs bars +51.5% | **Keep +48% as V1's mix-weighted average**; add a note that the four bars are per-workload peaks | Does not change V1's number. |
| C5 | LPE class number | **Class 4: Always-On / LP Island dispatch** | The next free number; Darkmont is the always-on cluster. |
| C6 | Spares vs the "no spare cores" rule | **No idle spare director.** The lockstep root (P8) counts as the choke-point twin. Leaf directors cover a failed neighbour through the 50% headroom target. | Fits both the HWTD decision and the reliability rule. |
| C7 | 10 GHz | **"10 GHz effective (V8 HyperBOOST)"**; Solar's core clock stays 6.0 GHz | V1's own wording. |
| C8 | LPNPU "never powers down" vs "even when the LPNPU does" | **The LPNPU can sleep under HWTD; the GNA keeps prediction running.** "Never powers down" reads as "its model state is never lost". | HWTD gates everything (Francis rule). |
| C9 | HWTD "~2-3W Typical" | V1 figure kept as the ceiling; V2 breakdown in the notes | See above. |
| — | X9 director count | **9** (one per compute tile, one per E1080, one root) | Matches the decision wording "4 + 4 + 1". |
| — | P11 vs "HWTD gates everything" | **Keep P11 as a freeze-only reflex; HWTD makes every decision after it** | It acts below HWTD the way the decided clamps and clock stretch do. |

## 3i. Round 11 (Dec 18): family audit against the V1 SKU pages (family facts superseded by 3k where the family pages differ)

Why: Francis rejected the round-10 pitch set (Dec 18) because pitches across V2 assumed Atom uses ZAM. V1 says it does not. This round checks every family assumption in this thread's notes and scripts against the V1 SKU pages (`Intel/Eventide/SKU/*/index.html` and `skus.json`, 107 SKUs).

Result: no HWTD figure depended on ZAM. Three places did assume that every family has the Xeon/Ultra feature set: the LPNPU as table writer and planner (P6, P10), Kache Kore and ZAM in the metering split (P7), and the LPNPU in the subsystem power table. All three are fixed below, and the real-code placement model now runs per family.

### V1 family facts (verbatim where quoted)

| Family | Largest SKU | Core classes (skus.json) | Max threads | Memory | Kache Kore | LPNPU | HNPU | GNA |
|---|---|---|---|---|---|---|---|---|
| Atom 500 | A7-573U | UHE 2 + LPE 6 | 8 | "on-package LPDDR6X (no ZAM, no DDR6)", 8–48 GB across the line | "no Kache Kore on this line" | 88 TOPS | none | GNA 5.0 |
| Atom Ultra 500 | P7-574DX | UHE 2 + LPE 8 | 10 | on-package LPDDR6X (no ZAM, no DDR6), 12–56 GB | none | 88 TOPS | none | GNA 5.0 |
| Core 500 | C9-594H | UHE 4 + LPE 5 (no compute tile) | 9 | on-package ZAM (no DDR6), 32–72 GB | 0.5–3 GB | 88 TOPS | yes | GNA 5.0 |
| Core i500 | I9-596F | UHP 8 + DP 8 | 24 | "Up to 256 GB DDR6 (conventional — no ZAM)" | 1–4 GB | **none** | **none** (NPU TOPS = the GNA's 4–5) | GNA 5.0 |
| Core Ultra 500 | U9-594H | all five classes, 56 cores | 60 | 64–512 GB ZAM + up to 1 TB DDR6 | 2–4 GB | 32–88 TOPS | yes | GNA 5.0 |
| Xeon 500 | X9-598HK | all five classes, 376 cores | 400 | 1–2 TB ZAM + up to 1 TB DDR6 | 3–4 GB | 88 TOPS | yes | GNA 5.0 |

V1 wording checked: Atom pages say "Atom is the LPDDR6X-primary tier — with no Kache Kore bLLC to mask ZAM's higher raw latency, on-package Z-Angle Memory loses its usual advantage at phone scale, so this line runs conventional LPDDR6X directly instead." and "phone-scale package has no room for the bLLC interposer". Core i500 pages say "Core i500 is the conventional-memory tier — it forgoes Eventide's on-package Z-Angle Memory in favour of standard socketed/soldered DDR6", show "5 NPU AI TOPS" (I9) from "GNA 5.0 … Peak Throughput 5 TOPS", and have no LPNPU row. The "Thread Director predictive co-pilot" line appears on the LPNPU families' pages only, so V1 never promised the LPNPU co-pilot on i500.

### Fix 1: who predicts and writes the tables, per family (P6, P10)

| Family | Predictor and P6/P10 table writer | Load | Power |
|---|---|---|---|
| Atom, Atom Ultra, Core 500, Ultra, Xeon | LPNPU (V1 co-pilot); GNA keeps prediction running when the LPNPU sleeps (V1, section 3f) | unchanged | unchanged |
| **Core i500** | **GNA only**, always. It runs the round-6 hybrid predictor and writes the P10 plans into the P6 tables | 24 threads × 10 epochs × 25 ops per 100 µs = **60 MOPS, about 0.001% of the GNA's 5 TOPS** | **about 0.07–0.2 mW** (scaled from the 20-thread 0.05–0.15 mW row in 3f) |

What i500 gives up: the learned long-range model (app launches, user habits). The frame and packet rhythms that drive placement are caught by the hybrid predictor, and the real-code results below already use only that predictor, so they hold for i500 as stated. V1 change: none (V1 i500 has no LPNPU and makes no co-pilot claim). The C8 default (the LPNPU can sleep, the GNA keeps predicting) applies only to the LPNPU families.

### Fix 2: P7 metering, shared blocks per family

The per-island part of P7 is unchanged. The shared-block split (energy divided by access counts, an estimate) now names the right blocks:

| Family | Shared blocks split by access counts | Counter storage |
|---|---|---|
| Atom, Atom Ultra | fabric, LPDDR6X controller and PHY | 8–10 threads × 8 B = 64–80 B |
| Core 500 | fabric, Kache Kore, ZAM | 72 B |
| Core i500 | fabric, Kache Kore, DDR6 controller and PHY | 192 B |
| Core Ultra 500 | fabric, Kache Kore, ZAM, DDR6 | 480 B |
| Xeon 500 | fabric, Kache Kore, ZAM, DDR6 | 3.2 KB |

### Fix 3: P1 director count and subsystem power, per family

P1 formula (peak decisions × 100 ns, 50% target), with the burst at 100,000 events per core per second:

| Family | Cores | Burst load | Directors (PROPOSED) | Director subsystem, active | Idle (root in its µW state, 3h) | LPNPU |
|---|---|---|---|---|---|---|
| Atom 500 | 8 | 0.08 core | 1 (8%) | about 5–6 mW | about 6–35 µW | up to 1.4 W when awake |
| Atom Ultra 500 | 10 | 0.10 core | 1 (10%) | about 5–6 mW | about 6–35 µW | up to 1.4 W when awake |
| Core 500 | 9 | 0.09 core | 1 (9%) | about 5–6 mW | about 6–35 µW | up to 1.4 W when awake |
| Core i500 | 16 | 0.16 core | 1 (16%) | about 5–6 mW, plus GNA predictor 0.07–0.2 mW | about 6–35 µW | none |
| Core Ultra 500 | 56 | 0.56 core | 2 (28%) | about 11–13 mW | about 6–35 µW | up to 1.4 W when awake |
| Xeon 500 (X9) | 376 | 3.76 cores | 9 (section 3b) | about 0.05–0.13 W | about 6–35 µW | up to 1.4 W when awake |

Atom check against its floor: V1 Atom "Minimum Assured Power (Supersaver) 0.05W". At that floor the directors sit in the root's µW state, so the scheduler is **under 0.1% of the 50 mW floor** (35 µW worst case at 85 °C). C9 per family: on i500 the whole scheduling function is about 6 mW, far under V1's "~2-3W Typical", because i500 has no LPNPU. The default stays: V1's figure is the ceiling on pages, the breakdown lives in these notes.

### Placement on real code, per family

`sim/placement_oracle.py` now takes `FAMILY=` (x9, ultra, i500, core500, atom, atom_ultra) with each family's largest-SKU class counts; absent classes are unavailable. Same real traces and same "ideal" as 3h.

| Family (classes) | Compile: HWTD / OS tick gap | Video + SQLite | Lua + SQLite | HWTD misplaced epoch costs |
|---|---|---|---|---|
| Xeon 500 (all five) | 0.01% / 87.7% | 0.01% / 11.1% | 0.02% / 8.1% | +35–56% EDP, +30–34 µJ |
| Core Ultra 500 (all five) | 0.01% / 87.7% | 0.01% / 11.1% | 0.02% / 8.1% | same as X9 |
| Core i500 (UHP + DP) | 0.02% / 99.4% | 0.01% / 10.7% | 0.04% / 6.4% | +68–85% EDP, +109–120 µJ |
| Core 500 (UHE + LPE) | 0.00% / 0.1% | 0.00% / 0.0% | 0.00% / 0.3% | +78% EDP, +37.5 µJ |
| Atom, Atom Ultra (UHE + LPE) | 0.00% / 0.1% | 0.00% / 0.0% | 0.00% / 0.3% | +78% EDP, +37.5 µJ |

What this says:
- On the families with big and efficient classes together (Xeon, Ultra, i500), class placement is where HWTD wins: an OS tick is 6–99% worse than ideal and HWTD is within 0.04%.
- On i500 a wrong pick costs more (UHP at about 6 W against DP), so sub-microsecond classification matters most there.
- On the two-class LP families (Atom, Atom Ultra, Core 500) there is little to choose between UHE and LPE at 100 µs, so even a 1 ms tick is within 0.3%. **On these families HWTD's value is the gating and wake path, not class placement**: P2 frame pacing, P3 break-even gate, P9 staged cut and P11 Island Reflex. This is how the Atom pitch should be told.
- Not modelled: Atom has no Kache, so last-level misses go straight to LPDDR6X and memory-bound phases stall longer. That widens LPE's advantage on memory phases; it does not change the ranking above.

### What changed in earlier sections

- P1: add Atom Ultra (1 director, 10%), Core 500 (1, 9%), i500 (1, 16%), Ultra (2, 28%).
- P6 and P10: "written by the LPNPU" now reads "written by the LPNPU, or by the GNA on Core i500".
- P7: the shared-block list is per family (table above).
- Subsystem power and C9: per-family table above; i500 has no LPNPU term.
- C8: applies to LPNPU families only.
- The P4 island count (108) and P5 hierarchy are X9 figures; smaller families have fewer islands and a single director with no leaf/root split.


## 3j. Round 12 (Dec 18): worst case, gating and wake per family, heavy load in user terms, the i500 predictor

### "Within 0.04% of ideal": what it means, and the worst case

- **Ideal** is an offline oracle. For each thread it knows every future kind and work amount and picks the class path with the least total EDP plus migration cost over the whole trace (exact Viterbi; equal to the capacity-constrained ILP when capacity is slack). No real scheduler can reach it; it is the bound.
- **HWTD** is the round-6 hybrid predictor with the P10 1 ms plan, the current epoch classified on the fly.
- **Traces**: the three real-code mixes (callgrind: 3 × gcc cc1; x264 + SQLite; Lua + SQLite), plus the two synthetic round-6 stress traces (gaming 60 fps, video call). Script: `sim/worst_case.py`.

| Trace | Worst thread, whole trace (X9 / i500 / Atom) | Worst 1 ms window (X9) | Worst 10 ms window (X9) |
|---|---|---|---|
| Compile (real) | 0.01 / 0.02 / 0.01% | 7.4% | 0.4% |
| Video encode + SQLite (real) | 0.04 / 0.05 / 0.03% | 9.3% | 8.8% |
| Lua + SQLite (real) | 0.02 / 0.04 / 0.00% | 3.9% | 0.4% |
| Gaming 60 fps (synthetic) | 0.91 / 1.00 / 0.79% | 70% | 16% |
| **Video call (synthetic): the worst trace** | **6.3** / 0.9 / 4.4% | 980% | 168% |

Reading it:
- **On real code, the worst whole-trace thread is 0.05%** (i500, video encode). The worst trace overall is the synthetic video call at 6.3% on X9, where threads change kind every few epochs.
- Short windows look far worse because the ideal pre-positions with full hindsight. The 980% window was checked: 1 ms in which the thread sleeps 8 of 10 epochs, the ideal costs about 0.16 of one average active epoch, and HWTD pays one UHE→LPE move. A large percentage of almost nothing, but it is the real worst case, so it is shown.

### Gating and wake per family, against an OS-only baseline

Model: `sim/gating_wake.py`, 20 s per workload.
- **Workloads**:
  - Typing: keystroke intervals lognormal, mean 238.7 ms and SD 111.6 ms, from Dhakal et al., CHI 2018, 136 M keystrokes; plus the 530 ms caret timer.
  - Video playback: 30 fps plus 10 ms audio packets.
  - Scroll: 120 Hz flings with 2–8 s reading pauses.
  - Idle: a 1 Hz timer plus Poisson network wakes at 2/s.
- **OS baseline**: the OS idle governor picks a C-state from min(next timer, median of the last 8 idles). Exit latency and residency come from Linux `intel_idle`'s Alder Lake-L table: C6 170/500 µs, C8 200/600 µs, C10 230/700 µs.
- **HWTD**:
  - Cuts the domain when predicted idle exceeds break-even (P3).
  - Timers and device rhythms are predicted exactly.
  - Random events fall back to the same median the OS uses.
  - Wake takes 2 µs for an island and 5 µs for the package (assumptions).
- **Pre-wake** (the lever): for an expected event, the domain starts waking early, so the event sees 0 µs. Expected events are timers, vsync, audio DMA and detected rhythms.

**Core islands (one light-work island per family):** power is at parity.
- A modern governor already cuts most idle leakage: LPE 0.024–0.19 mW for the OS and 0.027–0.18 mW for HWTD; the i500 DP island 0.2–0.5 mW for both.
- HWTD is 12 µW worse on random network wakes.
- **The win is latency.** Every event pays the 230 µs C10 exit on the OS path. HWTD's mean is 1.9–2 µs, and with pre-wake it is **0 µs for video, audio, scroll frames and timers**. Keystrokes and network packets still see 2 µs because they cannot be predicted.

**Package domain (fabric + memory to self-refresh + LP island):** the lever that makes it big.

The OS can cut the package only when its 230 µs exit fits every device's latency tolerance. During playback and scrolling, display and audio deadlines often hold it shallow. HWTD with pre-wake cuts the package between frames anyway, because the wake is hidden.

Package assumptions: awake floor = V1 Supersaver (Atom 0.05 W; Core 500, Ultra and Xeon 0.5 W; i500 has no figure, 0.5 W taken), cut residual 10%, E_cycle 20 µJ for Atom and 100 µJ for the others.

| Family | Workload | OS, deep allowed | OS, held shallow | HWTD + pre-wake | Event wake, OS → HWTD |
|---|---|---|---|---|---|
| Atom / Atom Ultra | Video playback | 7.5 mW | 39.2 mW | **7.4 mW** | 230 µs → **0 µs** |
| Atom / Atom Ultra | Scroll / browse | 5.4 mW | 39.5 mW | **5.4 mW** | 230 µs → **0 µs** |
| Atom / Atom Ultra | Typing, idle | 5.0 mW | 5.0 mW | 5.0 mW | 230 µs → 3.5 µs |
| Core 500, i500, Ultra, Xeon | Video playback | 62 mW | 392 mW | **62 mW** | 230 µs → **0 µs** |
| Core 500, i500, Ultra, Xeon | Scroll / browse | 52 mW | 395 mW | **52 mW** | 230 µs → **0 µs** |

What this says, plainly:
- **Against an OS that is allowed deep package states, the mW are the same.** HWTD's gain there is wake latency: 230 µs down to 0 µs on every predictable event.
- **Against an OS held shallow by device deadlines, HWTD with pre-wake uses 5.3–7.6× less package power** during playback and scrolling (Atom 39 → 5.4–7.4 mW; larger parts 392–395 → 52–62 mW). Pre-wake removes the reason to stay shallow.
- Not modelled: the real share of time a given OS spends held shallow during media. The 5.3–7.6× is the bound when it is held throughout.

### Heavy mixed load on X9, in user terms

Model: `sim/heavy_mix.py`.
- **Load**: 314 threads on X9's 400 slots for 370 ms. A 60 fps game (render, audio, 4 workers), 8 x264 encode threads (real kinds) and 300 gcc cc1 threads (real kinds).
- **Scheduling**: capacity is shared, latency threads pick first (V1). HWTD sees the current kind 99% right; the OS acts on its last 1 ms tick.

| Measure | HWTD | OS 1 ms tick | HWTD advantage |
|---|---|---|---|
| Game latency phases, p99 time | **50 µs** | 122 µs | **2.4× faster** |
| Game latency phases over budget | **0.4%** | 36.3% | **90× fewer** |
| Game render CPU per frame, p99 | **4.81 ms** | 5.35 ms | 10% shorter |
| Encode throughput | 182 fps per thread | 182 fps per thread | none |
| Compile job | 588 mJ, 778 ms CPU | 592 mJ, 782 ms CPU | about 1% |

Light real-code mixes in the same terms: compile shows latency-phase p99 **45 vs 180 µs (4×)**, 0.1% vs 13.5% over budget, and 8% less CPU time; video and Lua show 45 vs 129 µs. Energy is equal within 1% on all of them.

Where HWTD beats the OS by the most: **responsiveness of latency-sensitive phases under load** (2.4–4× at p99, up to 90× fewer over-budget phases). It does not win on batch throughput or joules once every core is busy; the model has no class choice left to make there. The 87.7% EDP gap quoted earlier comes almost entirely from those late latency phases, which the EDP metric penalises.

### Core i500: the GNA predictor (withdrawn in 3k: the family page shows no GNA)

- **Work**: 24 threads × 250 ops per 100 µs epoch = 6,000 ops per epoch, 60 MOPS.
- **Plan latency**: at 1–5% small-kernel efficiency of the GNA's 5 TOPS, compute takes about 24–120 ns. Writing 24 plan entries over the fabric (≤10 ns a hop, pipelined) adds about 0.1–0.3 µs. **Plan refresh is about 0.2–0.5 µs per 100 µs epoch.** The LPNPU path on the other families is the same order, because both are bound by kernel launch and fabric writes, not TOPS.
- **Decision latency is unchanged at <100 ns on every family**: the director decides from the P6 tables, and the predictor only refreshes plans in the background. A late plan means a one-epoch-old plan, never a slower decision.
- **Gating**: the compute part runs 0.2–0.5% of each epoch, so it is power-gated between runs.
  - Its own break-even is about 32 µs (a 10 nF rail at 0.4 V = 1.6 nJ over about 0.05 mW of leakage, assumptions), shorter than the 100 µs gap.
  - The epoch timer pre-wakes it, so gating adds no latency.
  - Predictor state (0.35 KB × 24 threads = 8.4 KB) stays in retention SRAM.
  - With every thread asleep, the GNA predictor is fully gated and wakes on the first event. The director runs on the last plans meanwhile.
- **Power**: about **0.05–0.15 mW** gated, against 0.07–0.2 mW ungated (round 11).


## 3k. Round 13 (Dec 18): family pages over SKU pages; the i500 predictor moves to the director core

Rule (Francis, Dec 18): the SKU pages were generated and are partly wrong. Where they conflict, the V1 family page (`Intel/Eventide/Family/<Family>/index.html`) wins. Every family fact in 3i and 3j was re-checked against the family pages.

### Family facts, family pages first

| Family | Family page says (verbatim where quoted) | Change from 3i |
|---|---|---|
| Atom 500 | "0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)"; "A3 is LPE-only"; "LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU"; "No HNPU"; "LPDDR6X primary memory — no ZAM, no DDR6"; "no Kache Kore"; "0.05W Idle floor" | Agrees. Core range widened to 6–10 (A3 has no UHE). |
| Atom Ultra 500 | "2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)"; "LPNPU AI, 88 TOPS always-on"; "No HNPU on this line"; "LPDDR6X primary memory"; "no Kache Kore" | Agrees. |
| Core 500 | "No Compute Tile — LP Island only"; UHE + LPE; "LPNPU AI, 88 TOPS always-on"; "HNPU present in a low-power configuration"; "Z-Angle Memory (ZAM), on-package" | Kache Kore is not stated (3i took 0.5–3 GB from SKU pages). |
| Core i500 | "Compute Tile only, no LP Island, no NPU, no ZAM"; "Solar Eclipse (UHP) + Sunset Cove (DP) only"; "No NPU — HNPU and LPNPU both disabled"; "Conventional DDR6" | **No GNA listed.** The 3i/3j GNA predictor is withdrawn. Kache Kore is not stated. |
| Core Ultra 500 | "Single Compute Tile with limited SPE cores"; "Full Low Power Island — UHE + LPE"; "HNPU up to 256 TOPS + LPNPU always-on"; "Z-Angle Memory + optional DDR6 expansion" | LPNPU is 88 TOPS (the SKU pages' 32 TOPS is dropped). Kache Kore is not stated. |
| Xeon 500 | "HNPU 256 TOPS + LPNPU 88 TOPS"; "Kache Kore" in "Built From" | Agrees. |

No family page lists a GNA. The V1 TD page still names the GNA as the predictor that keeps running "even when the LPNPU does" sleep. Where a family does not carry it, the director-core predictor below takes that role.

Core counts per SKU still come from the SKU core rows, because the family pages give ranges only. The P1 director counts and the per-family placement runs (3i) are unchanged: every family stays within one director's 50% target except Ultra (2) and Xeon (9).

### Core i500: the predictor runs on the director core

- **Load**: 24 threads × 250 ops per 100 µs epoch = 60 MOPS. On a director core at about 1 GOPS (a scalar core with the 2-bit packed kinds and running per-lag counters of 3f; assumption), that is **6% of the core**. Adding the V8-burst decision load (16%, P1) gives **22%, under the 50% target**, so i500 keeps one director.
- **Decision latency**: unchanged at **<100 ns**. Table lookups (P6) take priority over the predictor, which runs in the gaps.
- **Plan refresh**: about **6 µs per 100 µs epoch**, against 0.2–0.5 µs on the LPNPU path. Plans still refresh every epoch, so the P10 plan is never more than one epoch old, the same as on the LPNPU families.
- **Power**: 5–20 pJ per op on a 06E scalar core (assumption) gives **0.3–1.2 mW at 24 busy threads** and about **0.05–0.2 mW at 4 active threads**. Between runs the core clock-gates (6% duty). When every thread sleeps, the predictor stops, its state (0.35 KB per thread, 8.4 KB) stays in retention, and the root drops to its µW state (3h).
- **Option, not default**: a fixed-function predictor block in the director (Markov counters plus period counters as hard logic) would cut this to about 1–3 pJ per op (0.06–0.2 mW busy), at a small area cost not yet sized.
- **What i500 gives up**: only the learned long-range model, which V1 never promised on a part with no NPU.

### Other corrections

- **C8 default flipped**: the family pages say the LPNPU is "always-on" on every family that has it. Default now (PROPOSED): the LPNPU stays on under HWTD, in its lowest state when idle. The director-core predictor covers any moment it is unavailable, which is the case the TD page assigns to the GNA.
- **P7 shared blocks**: Core 500 is fabric + ZAM, and i500 is fabric + DDR6, each plus Kache Kore if a part fits it. No metering figure depends on Kache.
- **Package floor (3j)**: Atom's 0.05 W is on its family page. The 0.5 W used for Core 500, i500, Ultra and Xeon came from SKU pages and is now an assumption. The 3j conclusions are ratios and stand.
- **Subsystem power (3i)**: on i500 the scheduler is about 5–6 mW active plus the predictor's 0.3–1.2 mW busy. There is no GNA or LPNPU term.

## 4. Overlaps and what this thread does not re-propose

- Memory-bound stall counter: proposed in `cpu/architecture/lunar-eclipse/v2-notes.md` (memory-bound detector, V2 addition to HWTD telemetry). This thread consumes it. Not re-proposed.
- Ageing monitors to HWTD: kept (Lunar P13, Solar I6, Sunset R3, Venusmont P9). Not re-proposed.
- Staggered cluster wake (di/dt cap): kept, Solar P2, Sunset F3, Venusmont P8. Not re-proposed.
- Per-cluster interrupt and wake coalescing: Darkmont X3. Not re-proposed.
- HWTD warm-up of L0, bank sleep, domain tags, self-test, dual-path fetch: kept or decided in `caches/l0/`. Not re-proposed.
- Druid frame-deadline clocking (round 1): GPU side. P2 is the CPU side. The two should share one rule. Coordinator to decide the owner.
- Vmin ladder and per-island back-gate steering by HWTD: in the 04A and 06E electrical sheets. Not re-proposed.

## 5. Next round

- Round 6 open: C8 (LPNPU "never powers down" vs "even when the LPNPU does") is on Francis's list. Stretch sensor-to-cut 0.12–0.16 µs: the 04A thread estimates a 0.1–0.3 ns switch, so a 2.4 ns ramp is the plan (estimate, not yet on the 04A sheet).

- Wait for rulings on C1–C8 and Q1–Q4 (all on Francis's list), and on whether P11 fits "HWTD gates everything".
- P11 on 06E needs the 06E header resistance.
- Atom is sized (section 3, P1). X9 director count: working on 9 (PROPOSED, section 3b); Francis picks. Per-unit load is 13% (V1 scheduling units), 42% upper bound.
- P2 and P3 now use DERIVED and coordinator-estimate inputs (section 3a). The per-domain rail capacitance still needs the node team. The 5 W per core for P2 is unsourced.
- P4's island count is now sized at 108 CPU islands. Add GPU, memory and I/O islands once their gating granularity is fixed.
