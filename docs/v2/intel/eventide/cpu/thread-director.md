# Thread Director V2: V1 framing, claims ledger, surpass list, open questions

Status: DRAFT for coordinator review. Internal doc. G/S/TRL labels live here only.
Kept by coordinator (do not re-ask): Thread Director moved to 06E. HW Thread Director governs per-tile and per-Xe5-slice clocks and the thermal budget ("we have HWTD for a reason"), and shader compiles are a HWTD job class on Darkmont. Tile sleep and wake is a V1 Thread Director feature, so do not re-propose it.

## 1. V1 framing (quoted verbatim)

Source: `Intel/Eventide/Technology/ThreadDirector/index.html` and the hub (`Intel/Eventide/index.html`).

Hero: "Intelligence That Never Waits." Lead: "The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency."

Hero badges: "Dedicated Tile", "Sub-100ns Decision Latency", "5-Class Scheduling", "LPNPU + GNA Co-Pilots", "AFFINITY™ 0.5W → 2,000W".

Stats: "<100ns Decision Latency", "4,000× AFFINITY Power Envelope", "5 Core Classes Managed", "372 CPU Cores Orchestrated".

Section "A Scheduler Tick Is An Eternity.": "An OS scheduler wakes up roughly every millisecond." and "The Thread Director intercepts at the cache and dispatch level, where decisions land 1,000–10,000× faster than any scheduler tick — and where an entire GPU tile can be power-gated the instant work shifts away from it."

Hub tile card: "Dedicated silicon scheduler tile. Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency."

Section "Unified Intelligence.": "The Hardware Thread Director is not firmware. It is dedicated silicon — a purpose-built scheduling tile that operates independently of all CPU cores..." and "The Thread Director tile ... reassigns threads in hardware without OS intervention."

Section "Five Core Classes. One Unified Intelligence.": "Eventide is the most segmented x86 design in history", "dispatches to whichever core physics favors right now."

Sixth class: "A Sixth Class. MESH/BVH." — "a dispatch class, not a sixth core".

Section "Hardware vs. Software Scheduling" table: "Decision Latency: HW Thread Director <100ns vs OS Scheduler ~10-50μs".

Section "Measured Impact": PPW uplift vs OS scheduler: "Gaming +42%", "Compilation +44%", "Rendering +56%", "ML Inference +64%". Sustained: "97% RETENTION (HW Thread Director)" vs "34% LOSS (OS Scheduler)" at 120 s.

Section "Not A Throttle. A Philosophy." lives under AFFINITY (shared with the AFFINITY doc).

Closing: "The OS is a partner, never a bottleneck."

### V1 decision-type latency table (verbatim, Technology/ThreadDirector)

| Decision Type | Latency | Mechanism |
|---|---|---|
| Packet steering (Killer S1 fabric) | <1 ns | Real-time demux inside the controller fabric |
| Core wake / sleep | 1–10 ns | Direct cache-coherency signal — no OS in the loop |
| Frequency & voltage scale | 10–100 ns | PMIC pre-programmed from predicted load |
| GPU path swap (Druid ↔ 2D Kanvas) | 100–500 ns | Frame-end detection, display tile redirect |
| Full tile power-gate (FOveros 2.0) | <1 µs | Hardware rail cut; dark photonic links leak nothing |
| OS scheduler tick (reference) | ~1,000,000 ns | Software timer interrupt, fairness pass, migration |

Also verbatim, the comparison table row: "Decision Latency | HW Thread Director <100ns | OS Scheduler ~10-50μs". Two OS numbers are kept: the ~1 ms tick and the ~10–50 µs per-decision cost.

## 2. V1 claims ledger

| # | Claim (V1 words) | Mechanism given | Precedent | Gap / status |
|---|---|---|---|---|
| T1 | "dedicated silicon ... not firmware" | Separate scheduling tile in the fabric | Intel Alder Lake Thread Director (2021): in-core hardware telemetry (HFI) that feeds the OS scheduler | **Overclaim.** Real precedent is telemetry that the OS acts on. V1 says the tile decides, "without OS intervention". Keep as V2 target and label S. |
| T2 | "sub-100ns decision latency" | In-fabric arbitration | Clock switching in ns; PMIC/FIVR voltage slew in µs | **Physics check.** The 10–100 ns row covers "frequency & voltage scale". Clock switching can be ns. Voltage slew cannot (µs-class). Split the claim by action. |
| T3 | OS scheduler "~1,000,000 ns" (tick) vs "~10-50μs" (per-decision cost) | — | Linux CFS ticks are ms-class | **Not a conflict (audit).** Tick interval and per-decision cost are different measures. Both stay. |
| T4 | "1,000–10,000× faster than any scheduler tick" | 100 ns vs 1 ms | arithmetic holds for 100 ns vs 1 ms | OK arithmetically. Depends on T2. |
| T5 | "entire GPU tile can be power-gated ... <1 µs" | Rail cut | Meteor Lake tile-level power gating (GPU tile, SoC tile) | Grounded in precedent. The "<1 µs" figure needs a rail-wake number, since wake is slower than sleep. |
| T6 | "372 CPU Cores Orchestrated" | — | — | **V1 arithmetic error.** Hub and cards give UHP 32 + DP 24 + SPE 288+ + UHE 16 + LPE 16 = 376 at the 288 SPE figure. Compute tiles: 4 × (8 UHP + 6 DP + 72 SPE) = 344; plus 32 LP cores = 376. Use 376 and check the SPE count. |
| T7 | "5 Core Classes Managed" with a "sixth class" | MESH/BVH is a dispatch class | — | Naming. Keep "five core classes" on the page; put MESH/BVH as a dispatch class only. |
| T8 | "Measured Impact" PPW +42% / +44% / +56% / +64% | none | none | **Unsourced.** The page says "Measured" with no rig, workload list, or baseline. The coordinator's rule is "Targeted", not "Measured", for specs. Relabel as targets or cut. |
| T9 | "97% RETENTION vs 34% LOSS" at 120 s | sustained load | thermal throttling is real | Needs the rig. Same as T8. |
| T10 | "LPNPU ... classifying upcoming instruction patterns and feeding pre-routing signals" | ML prediction | Learned DVFS and prediction exists in research and some shipping parts | Grounded idea. The "before threads become runnable" claim needs a lead-time figure. |
| T11 | "Under an efficiency AFFINITY, wake requests for big cores are simply denied" | Hardware veto | Hardware power-budget enforcement (RAPL-style limits) is real | Grounded. |
| T12 | "Darkmont ... Thread Director keeps LPE alive ... without ever waking a compute tile" | Always-on LP island | Always-on low-power islands (Apple E-core cluster, Intel LP E-cores) | Grounded in idea. |
| T13 | "GPU Extension of Intel APO ... XeAPO ... Kachelraster bin size, VRS 3.0 aggressiveness" | Per-title tuning | Intel APO / Dynamic Tuning is real for CPUs | Extension to GPU is a new claim. Mark S. |

## 3. Surpass list

**S1. Thread Director on 06E with per-slice clocks.** (Kept.)
- Mechanism: HWTD governs per-tile and per-Xe5-slice clocks and the thermal budget, so an idle GPU slice drops clock while another keeps its speed.
- Grounding: G for tile-level power gating (Meteor Lake) and per-core clocking. S for per-Xe5-slice clocks across 4 tiles.
- Number it buys: clock-domain count goes from per-tile to per-slice (16 XVEs per Xe5 core, per the Elementalist notes; the cores-per-tile count is still to be confirmed). Needs a power model before a number goes on the page.

**S2. Shader compile as an HWTD job class on Darkmont.** (Kept.)
- Mechanism: compile jobs go to always-on LPE cores, not to the GPU or the big cores.
- Grounding: G for background compile on E-cores. S for HWTD routing compile work by class.
- Number it buys: keeps UHP/DP free for game threads; the compile share needs a measured figure.

**S3. Predictive dispatch with a measured lead time.**
- Mechanism: LPNPU and GNA predict class ahead of runnable time. Target: a stated lead time (e.g., 1–5 ms for frame-level prediction, which matches a 60 Hz frame).
- Grounding: G for predictive DVFS research; S for the in-silicon co-pilot at this scale.
- What must be true: the predictor's hit rate. Needs a benchmark, not a claim.

**S4. Tile power-cut with a stated wake cost.**
- Mechanism: a rail cut (T5) plus a wake time, so the page can say "off, and wake in X µs".
- Grounding: G for tile power gating. The wake figure is S until measured.

**S5. Split the latency claim by action** (replaces T2).
- Clock switch: ns-class (S).
- Voltage step: µs-class (G physics, from VR slew).
- Tile wake: µs-class (S).
- Dispatch decision: ns-class in-fabric (S).

**S6. Photonic dark link.** V1 says "a dark link leaks nothing" (Thread Director and AFFINITY pages).
- Physics: a silicon-photonic ring needs thermal tuning, which costs power while it is held on. A "dark" (unpowered) link can drop to the tuning floor only if the rings are parked. So "leaks nothing" holds for the optical path only if the rings and their heaters are also off. This is a coordinator physics call. Proposed page wording: "the link draws no power when its tile is off." Label S.

## 4. Open questions for the coordinator

1. **Latency split (T2, S5).** Replace "sub-100ns decision latency" on the page with the split above? My pick: yes, and say "decision in under 100 ns" only for the dispatch step.
2. **"Measured Impact" (T8, T9).** Options: (a) relabel as "Targeted" and keep the numbers, with a footnote on the test; (b) cut the section; (c) run a rig and keep "Measured". My pick: (a) now, (c) later.
3. **OS scheduler number (T3).** Options: (a) 1 ms tick (matches the hero copy); (b) 10–50 µs as the per-decision OS cost (V1 table). My pick: keep both, as V1 has them.
4. **372 vs 376 core count (T6).** Confirm the SPE count (288 or 284) before the page goes out. My pick: 376 at 288 SPE, which matches the floorplan tiles file.
5. **Dark-link wording (S6).** Approve "the link draws no power when its tile is off" in place of "leaks nothing"?
6. **Thread Director on 06E.** The V1 hub puts the TD tile in the 04A/06E mix without a node. Confirm the page says 06E and that the 04A scheduling behaviour is handled by the same tile.

## 5. Back-up

Branch `claude/project-thread-7ij8m4`, PR into `v2-docs` (draft). No merge until the coordinator approves.

## 6. Coordinator rulings (Dec 15) — these supersede the sections above

1. Record: HWTD decision latency is <100 ns (V1). The 10–50 µs HWTD figure is withdrawn entirely: it was V1's OS-scheduler figure, carried over by mistake. V1's decision-type table (section 1) is the reference.
2. Core count is 376 (32 UHP + 24 DP + 288 SPE + 32 LP).
3. Process nodes: "four process nodes" (04A, 06E, 14A-E, FOveros 2.0). Fix "three in-house" wherever it appears.
4. "Measured Impact" becomes a figure set without the word "Measured" on the page. The docs must carry the rig or method note: the page's PPW and retention figures have no rig on file, so each needs a stated workload, baseline and test length before it can stay. Until then they are labelled as targets in the docs only.
5. The "a dark link leaks nothing" wording is accepted in its replacement form: "the link draws no power when its tile is off".
