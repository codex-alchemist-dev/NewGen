# Hardware Thread Director (HWTD): V2 notes, round 1

Status: round 1 for the coordinator. Nothing here is decided. Every item is PROPOSED unless it says "kept" or "approved" and cites the decision.
Scope: the in-fabric scheduler tile V1 calls "Thread Director" (TD), including AFFINITY enforcement and the MESH/BVH dispatch class.
Physics and figures: the coordinator checks them. Figures marked *assumption* are inputs I chose, not sourced values.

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
- Stat strip: "<100ns Decision Overhead, 500× faster than OS scheduler context switches"
- Comparison table: HW Thread Director "<100ns", OS Scheduler "~10-50μs"

Five core classes (TD page and hub):
- UHP "Flagship P-cores on Intel 04A… 32 cores (4×8-core tiles) · 10 GHz HyperBOOST"
- DP "Balanced P-cores with SMT… 24 cores · 5.2 GHz max turbo"
- SPE "Ultra-dense E-cores… 288+ cores · Intel 04A · 9-core clusters"
- UHE "Efficiency-first cores on Intel 06E… 16 cores"
- LPE "Always-on LP Island cores… 16 cores · Intel 06E · Always-on"

Dispatch classes (CPU pages):
- Solar Eclipse: "Class 1 — Frequency-Bound Dispatch. Only frequency-bound threads routed to UHP. Thread Director classifies by instruction profile, not manual hints."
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

SKU pages (checked X9-599HKX and U3-537V): X9 "Total Physical Cores 376", "Total Logical Threads 400", UHP 32, DP 24, SPE 288, UHE 16, LPE 16. U3-537V: UHP 2, SPE 9, UHE 4, LPE 4. SKU text: "Thread Director Scheduling Classes: A dedicated in-fabric scheduling tile making hardware-native, sub-100ns core/GPU/NPU placement decisions."

GPU pages: Druid "Adaptive clock stepping… 32-step adaptive ladder", per-shader power gating. Elementalist: MESH/BVH fallback "(DP under Performance/Unleashed, UHE under Balanced/Efficiency)… an extension of Thread Director's profile-aware dispatch". 2D Kanvas: "The Eventide driver stack implements hardware-level API routing that separates 2D and 3D rendering at the command level."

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
- Result: 8 director cores hold the X9 burst at 47% of capacity. Fewer than 8 fails the 50% target during V8 windows.

Atom (sized, from the Atom SKU pages: A3 6 cores, A5 7, A7 and A9 8 physical cores): at 8 cores the steady load is 8 × 10,000 = 80,000 events/s × 100 ns = 0.008 director-core seconds per second; the burst is 0.08 cores. One director core runs the Atom at about 8% of its time in a burst, which matches Francis's decision of "Atom = 1".

Counting conflict (for Francis): the decision wording "X9 = 8 (one per compute tile, one per E1080, one root)" sums to 4 + 4 + 1 = 9. The tile catalog (tiles_x9.json) says 8 director cores. The sizing above uses 8. The reading to confirm is whether the root is one of the eight or a ninth.

Gain: the scheduler stops being a fixed box; a new core type or a bigger package just adds director cores by the formula. Consistent with the principle "scalability through cores". No change to V1 latency.

Cost and risk: the tile catalog sizes the director block at 24 mm² on N3B (8 cores, 4× the assumed V1-era tile, which is itself assumed). That area figure is a floorplan assumption, not a measurement. The formula assumes events are independent; a shared-cluster wake could bunch them (tail risk, not modeled).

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

Open: real E_cycle and P_saved per tile are not in the V2 node sheets. The example numbers are assumptions until the coordinator supplies them.

V1 change: none. It is a policy on top of "Tile Sleep / Wake Orchestration".

### P4. Event-driven readout for the Island Sense Mesh (extends an approved item)

What: the Island Sense Mesh (kept for 04A and 06E, shared with HWTD telemetry) reports on threshold crossing, not on a fixed poll. HWTD polls only the fast droop and PLL channels.

Island count (sized now, from the V1 counts in the X9 SKU and tile data): CPU power-gate sensing islands = 32 UHP cores + 24 DP cores + 32 SPE clusters (8 per compute tile × 4) + 16 UHE cores + 4 LPE clusters = 108. This counts CPU islands only. GPU, memory and I/O islands are not yet counted and would add to this figure.

Worked numbers: 16-bit sample per island.
- Polled at 10 kHz: 108 × 10,000 × 16 bits = 17.3 Mb/s of telemetry traffic.
- Event-driven, with 1% of samples crossing a threshold: 0.17 Mb/s, a 100× reduction.
- Latency from threshold crossing to HWTD: ≤1 µs (*assumption*, one fabric hop plus decode).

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

## 3b. X9 director-core count and sensor-to-cut latency budget (follow-up, Dec 17)

### Director cores on X9: 8 or 9

Same model as P1: 376 physical cores, 10,000 events/s per core steady, 100,000 events/s per core in a V8 burst (assumptions), 100 ns per decision (V1 bound).

| Director cores | Steady load | Burst load | Burst utilization |
|---|---|---|---|
| 8 (tile catalog) | 0.38 core | 3.76 cores | 47% |
| 9 (decision wording: 4 compute + 4 E1080 + root) | 0.38 core | 3.76 cores | 42% |

Both counts hold the burst under the 50% target. The count does not change the sizing; it only changes headroom. Francis decides which is meant. If the root is a ninth core, the tile catalog (24 mm² for 8 cores) needs updating to match.

### Sensor-to-power-cut latency budget

Each stage below is a V1 figure, a P4 figure, or a node-sheet figure, as marked.

| Stage | Budget | Source |
|---|---|---|
| Threshold detect plus report to HWTD | ≤1 µs | P4 (assumption: one fabric hop plus decode) |
| HWTD decision | <100 ns | V1 TD page ("<100 nanoseconds") |
| Full tile power-cut | <1 µs | V1 TD page latency table |
| **Total, sensor to power cut** | **≤2.1 µs** | sum of the rows above |

Per-island regulator response is about 1 ns (`nodes/04A/ELECTRICAL.md`, marked open, not measured). It sits below the cut and does not add to the total.

Notes:
- The total assumes one decision per event. A burst of events queues behind the 8 or 9 director cores; at 47% load a queued decision adds one decision time (100 ns), not a whole queue.
- Power-cut is the slowest stage. Any event that needs a faster response than 2.1 µs must be handled by the regulator, not by HWTD.
- Wake is not in this budget. V1 gives wake at 1–10 ns for cores and microseconds for tiles.

## 4. Overlaps and what this thread does not re-propose

- Memory-bound stall counter: proposed in `cpu/architecture/lunar-eclipse/v2-notes.md` (memory-bound detector, V2 addition to HWTD telemetry). This thread consumes it. Not re-proposed.
- Ageing monitors to HWTD: kept (Lunar P13, Solar I6, Sunset R3, Venusmont P9). Not re-proposed.
- Staggered cluster wake (di/dt cap): kept, Solar P2, Sunset F3, Venusmont P8. Not re-proposed.
- Per-cluster interrupt and wake coalescing: Darkmont X3. Not re-proposed.
- HWTD warm-up of L0, bank sleep, domain tags, self-test, dual-path fetch: kept or decided in `caches/l0/`. Not re-proposed.
- Druid frame-deadline clocking (round 1): GPU side. P2 is the CPU side. The two should share one rule. Coordinator to decide the owner.
- Vmin ladder and per-island back-gate steering by HWTD: in the 04A and 06E electrical sheets. Not re-proposed.

## 5. Next round

- Wait for rulings on C1–C4 and Q1–Q4.
- Atom is sized (section 3, P1). X9 director count: 8 and 9 both hold the burst under 50% (section 3b). Francis picks which.
- P2 and P3 now use DERIVED and coordinator-estimate inputs (section 3a). The per-domain rail capacitance still needs the node team. The 5 W per core for P2 is unsourced.
- P4's island count is now sized at 108 CPU islands. Add GPU, memory and I/O islands once their gating granularity is fixed.
