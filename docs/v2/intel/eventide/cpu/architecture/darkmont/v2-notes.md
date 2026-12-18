# Arctic Wolf V2 notes (LPE core; formerly the "Darkmont" thread)

> **Rename note (Francis, Dec 16 2026).** The Eventide LPE core is now **Arctic Wolf**, rebuilt on Intel 06E. It replaces the name "Darkmont" in V2 work. This file kept its folder name (`darkmont/`) for now, so links do not break. Quotes from the V1 page keep the V1 name "Darkmont", because that is what the V1 page says. Other V2 docs that name the core have been updated in prose. Their V1 quotes and repo paths stay as they are.

Status (Dec 18 2026, Francis, relayed by coordinator): **all V2 proposals are rejected for now.** Francis's own decisions stand. This core was reopened for a verbatim V1 audit: see [V1-AUDIT.md](V1-AUDIT.md) and "V1 technologies written in" below. Items he approved on the Dec 17 "approve all" card (P1–P4, P7, P8, B1, B2, X1–X7) count as his picks and stay Kept, pending his confirmation (coordinator, Dec 18).

Earlier status: working notes. Nothing about this core is locked. Dec 17: Francis said he has already approved the proposed items on this core, so they are now KEPT, with his message cited in each section header. Items marked KEPT or DECIDED are current decisions, open to change until Francis says otherwise. Kept items are decided. Proposed items await the coordinator and Francis. Product voice; no page plans.

## Kept (Francis, Dec 16)

- **The Eventide LPE core is Arctic Wolf, rebuilt on Intel 06E.** It replaces Darkmont. The identity carries over from V1 (see below).
- **Caution, as Francis asked.** Arctic Wolf is rebuilt on 06E, like 14A-E is a rebuild, so Intel's own figures for its core do not transfer. Keep the rebin identity. Add only things that do not redesign it. Anything that changes the pipeline, widths or cache sizes goes to Francis, not a thread proposal.

## Identity carried over from V1 Darkmont (verbatim, Intel/Eventide/CPU/Darkmont/index.html)

- Hero: "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps."
- Badges: "INTEL 06E LP ISLAND", "PTL E-CORE REBIN", "−80mV UNDERVOLT BIN", "SUB-µW IDLE / CLUSTER", "LOWEST POWER x86 CORE IN PRODUCTION".
- Stats: "0.18W Min Power / Core, Lowest in lineup"; "1–5W System Active Draw, LPE island only"; "3.0 GHz Max Turbo, on Intel 06E node".
- "Darkmont is not a performance core that happens to be efficient — it is an efficiency core purpose-built for always-on operation."
- "rebinned onto Intel 06E with a certified −80mV undervolt bin."
- "The −80mV undervolt certification is not a user-applied overclock — it is a factory-validated bin."
- "Darkmont handles everything it can before any other core wakes up."
- "The pipeline explicitly omits AVX-512, AMX, and P-SMT — these are deliberate exclusions, not limitations."
- Cache: "Four LPE cores share a 128 KB L1 cluster cache and a 1 MB L2 cluster cache"; "8 MB LP Island shared L3"; "4 GB Kache Kore™ bLLC via FOveros 2.0 photonic fabric".
- Specs: SMT none; V8 HyperBOOST not supported; power-gate latency <1 ns; sub-µW idle per cluster.

### V1 facts that need a check before any V2 text uses them

1. **Decode width.** V1 gives none ("PTL E-core width" only). "9-wide" is a Skymont figure, not sourced for Arctic Wolf or Darkmont.
2. **Process.** V1 says "PTL 14A" for the comparison. Real-world Panther Lake and Clearwater Forest ship Darkmont on Intel 18A (TechInsights, Oct 2025). Kept as a V1 framing point; not overruled here.
3. **"Lowest power x86 core in production"** is a V1 superlative with no source. V2 copy should not repeat it without one.
4. **+22% IPC and −72% min power** are V1 claims at the 06E-vs-14A basis. They carry into V2 only as V1 values, unless re-derived.

## V1 technologies written in (Dec 18 audit; verbatim sources in V1-AUDIT.md)

Every V1 technology and fact for this core, with its V2 status. "Carried" means V2 keeps it as V1 states it. Where V2 replaces it, the replacement is named. Page key: core = `CPU/Darkmont`, hub = `Eventide/index.html`, TD = `Technology/ThreadDirector`, SKU = `SKU/*`.

| V1 technology or fact (page) | V2 status |
|---|---|
| Name "Darkmont", class "LPE", "Low Power Efficiency" (core, hub) | Name superseded by **Arctic Wolf** (Francis, Dec 16). LPE class carried. V1 also says "Low Power Execution" (TD, LPNPU): conflict for Francis. |
| Low Power Island tile, Intel 06E ("Intel 06E (Low Power)") (core, hub, SKU) | Carried. |
| "PTL E-Core (Darkmont) rebin" architecture base (core, hub) | Superseded by **Arctic Wolf rebuilt on 06E** (Francis, Dec 16). Rebin identity kept. |
| "certified −80mV undervolt bin", factory-validated, every core (core) | Carried. Hub says "slight undervolting": conflict noted. |
| 0.18W min power per core (core, hub) | Carried as the V1 record. V2 estimate ~0.15 W shown beside it (lowest-wattage decision). |
| 1–5W system active draw, LPE island only (core, hub) | Carried. |
| Base 0.8 GHz, max turbo 3.0 GHz (core, hub) | Carried. SKUs span 2.3–3.1 GHz turbo: conflict noted. |
| −72% min power, −60% system idle, +22% IPC (same Vf), +48% node efficiency, sub-µW gate-off leakage, vs PTL E-core (core) | Carried as V1 values. +48% conflicts with +54% (Lunar page, hub). |
| Thermal silence: no fan, passive cooling as the default, "indistinguishable from being powered off" (core) | Carried. |
| HWTD routes background tasks, system telemetry, notification polling, audio playback and ambient sensor processing to the LPE; escalation LPE → UHE → Compute Tile (core) | Carried. Conflicts with "UHE … Class 0 — First Assignment" (Lunar) and "UHE primary; LPE overflow" (hub BALANCED): for Francis. |
| HWTD consolidates work onto the fewest clusters; most clusters power-gated (core) | Carried. |
| 4-core clusters; per-cluster DVFS; independent clock-gate and power-gate per cluster (core) | Carried. |
| Power states: active 0.18W, clock-gate <0.01W, power-gate sub-µW; ">90% of time in gate-off states"; <1ns transitions; "zero software-visible penalty" (core) | Carried. |
| Sub-µW idle per cluster; "Entire LPE island idles below measurable thresholds" (core) | Carried. |
| Always-on workload map: sync ~0.3W, email ~0.2W, music ~0.4W, clock/timers ~0.18W, wake-on-voice ~0.5W, notifications ~0.2W, thermal management ~0.18W, system telemetry ~0.25W (core) | Carried as V1 values. V2 scaled estimates exist for four of them (ledger below); the other four have none. |
| Light-use envelope: "Video playback, Zoom calls, web browsing, and background tasks" (hub) | Carried. Not on the core page: conflict noted. |
| Pipeline: inst fetch; "area-optimized TAGE"; decode "PTL E-core width"; "uOP CACHE / LOOP STREAM DETECTOR"; rename/alloc "efficiency-sized"; ROB "compact OOO window"; scheduler "minimal dispatch width"; INT "ALU · AGU · branch"; FP/vector "AVX2 · VNNI · SSE4.2"; load/store "L2 1MB → bLLC 4GB"; retire (core) | Carried. Same width and backend as the V1 base; Arctic Wolf widths are unsourced. |
| Silicon saved spent on "deeper power gating logic and finer-grained clock distribution" (core) | Carried. |
| ISA available: SSE4.2, AVX2, VNNI, CET (core) | Carried. **Added** APX and AVX10.2 (Francis "Both" card, Dec 16). |
| ISA absent: AVX-512 (core) | Superseded by **AVX10.2 at 512-bit, double-pumped on a 256-bit datapath, power-gated** (Francis "Both" card, Dec 16). |
| ISA absent: AMX, P-SMT, TBM 5.0 (core) | Carried as absent. TBM 5.0 was missing from these notes until this audit. X8 (SMT) declined by Francis. |
| SMT none; V8 HyperBOOST not supported (core, hub) | Carried. |
| CET shadow stack, "Hardware ROP/JOP mitigation even on the lowest-power core" (core) | Carried. |
| L1 128 KB per 4-core cluster, "Cluster-shared instruction + data" (core, SKU) | Carried (Francis, Dec 16). |
| L2 1 MB per 4-core cluster (core, hub, SKU) | Carried (Francis, Dec 16). |
| L3 8 MB LP Island, shared with UHE (core, Lunar, SKU) | Carried. |
| L4 Kache Kore bLLC "4 GB · APU-shared" via FOveros 2.0, "no bandwidth penalty" (core) | Carried where the family has Kache. SKUs: 0.5–4 GB, and none on Atom and Atom Ultra (LPDDR6X). The 4 GB figure is family-dependent: conflict noted. |
| FOveros 2.0 photonic access, "same memory hierarchy as Compute Tile cores" (core) | Carried. |
| LPNPU co-pilot: dedicated low-latency link to the 88 TOPS LPNPU; wake-on-voice; predictive app dispatch; AI-assisted power-state management; "ambient intelligence layer" (core, LPNPU) | Carried. |
| Wake flow: "LPNPU triggers LP E-core cluster; system responsive before user finishes speaking" (LPNPU) | Carried. |
| Presence detection "keeps screen state intelligent without polling" (core) | Carried. |
| Background apps: cloud sync, file indexing, update checks, antivirus scans (core) | Carried. |
| Audio playback "~0.4W total CPU draw" (core) | Carried. |
| Connected standby, "full network connectivity at sub-2W system draw", instant wake (core) | Carried. |
| AFFINITY: Supersaver "LPE cores only" 0.5–5W; Efficiency "UHE + LPE Primary"; Balanced "UHE primary; LPE overflow"; Unleashed "LP Island Active (assist)" (hub) | Carried. |
| TD: 5-class arbitration (UHP/DP/SPE/UHE/LPE); "BACKGROUND → LPE Darkmont (06E)"; keeps LPE alive through standby (hub, TD, SKU) | Carried. |
| MESH/BVH stage 2 falls back to idle LPE on tiers without SPE, "never SPE-exclusive" (TD, Elementalist) | Carried. Was missing from these notes until this audit. |
| Supersaver day-in-the-life: "LPE cores only. Screen at 0Hz between page turns" (TD) | Carried. |
| Family carriage: Atom (A3 LPE-only), Atom Ultra, Core 500, Core Ultra, Xeon carry the LPE; Core i500 has no LP Island (families, SKU) | Carried. LPE counts per line are in V1-AUDIT.md section 5; hub and family counts conflict with SKUs. |
| Shared 06E metallization pitch with 04A (Druid) | Carried (node fact). |
| "LOWEST POWER x86 CORE IN PRODUCTION" (core) | Carried as V1 framing; unsourced (flag below). |

### Gaps this audit found in these notes

1. Not written in before: TBM 5.0 (absent), SSE4.2/AVX2/VNNI as an explicit list, CET shadow stack as a feature, thermal silence, cluster consolidation, ">90% gate-off", connected standby, presence detection, background-app list, four of the eight workload-map tiles, −60% idle and +48% node figures, AFFINITY profile roles, MESH/BVH LPE fallback, family LPE counts, the full pipeline block list. All now in the table above.
2. Internal inconsistency, fixed: the "Considered and not proposed" line no longer lists AVX-512 as excluded; it names P6 as the replacement.
3. The Kache line assumed 4 GB on every part. Atom and Atom Ultra LPE cores have no L4.
4. Thirteen V1-against-V1 conflicts are listed in V1-AUDIT.md section 6. None is resolved here.

### For Francis: V1 conflicts to rule on (coordinator, Dec 18)

None of these is resolved in the docs. Quotes and pages are in V1-AUDIT.md section 6.

1. Class name: "Low Power Efficiency" (core, hub) vs "Low Power Execution" (Thread Director, LPNPU).
2. Max turbo: 3.0 GHz (core) vs 2.3–3.1 GHz (SKUs).
3. Atom 500 counts: "0-2× UHE + 6-8× LPE" (hub, family) vs SKUs (A9 3 UHE + 5 LPE; no Atom 500 SKU above 6 LPE).
4. Atom Ultra P7: "2 UHE + 5 LPE" (hub, family) vs P7 SKUs 2 + 8; "2× UHE" vs P9 4 UHE (P9-599HF 3).
5. Kache size: "4 GB" (core) vs 0.5–4 GB by SKU, none on Atom and Atom Ultra.
6. Node gain 06E vs 14A: +48% (core) vs +54% (Lunar, hub).
7. Who goes first: "Darkmont handles everything it can before any other core wakes up" (core) vs "UHE … Class 0 — First Assignment" (Lunar) and "UHE primary; LPE overflow" (hub BALANCED).
8. Workload scope: video, Zoom, browsing in the LPE envelope (hub) vs background-only workload map (core).
9. LPE power ceiling: 1–5W island (core), "LPE Max (5W)" (Thread Director) vs "LPE Cores ~8W" (LPNPU page).
10. Undervolt: "certified −80mV undervolt bin" (core) vs "slight undervolting" (hub).
11. Thread Director "16 cores" for LPE vs 2–8 on every non-Xeon SKU.
12. Predecessor node "PTL 14A" (core) vs real Panther Lake on Intel 18A (TechInsights, Oct 2025).
13. Comparison table: PTL 14A column L1 "None"; the 128 KB L1 is called the "first private tier" but is cluster-shared.
14. Power floor (flagged by the hub thread): the V2 estimate is ~0.15 W per core, while V1 Darkmont's floor is 0.18 W. V1 stays the record until Francis rules.

## Arctic Wolf: what is sourced (Dec 16)

- **Name and role.** Arctic Wolf is Intel's E-core for Nova Lake (Core Ultra 400), next to Coyote Cove P-cores. Sources: [Wccftech](https://wccftech.com/intel-nova-lake-coyote-cove-p-core-arctic-wolf-e-core-diamond-rapids-panther-cove/), [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intels-next-gen-nova-lake-and-diamond-rapids-microarchitectures-get-official-confirmation-latest-isa-reference-doc-details-the-p-cores-and-e-cores-upcoming-cpus-will-use).
- **Intel ISA Extensions Programming Reference (rev 063).** [PDF](https://cdrdv2-public.intel.com/932753/319433-063-architecture-instruction-set-extensions-programming-reference.pdf). I read the visible text:
  - Table 1-2 lists **APX** and **AVX10 version 2** for "Diamond Rapids, Nova Lake", and **AVX10.1** for "Granite Rapids, Nova Lake".
  - Nova Lake appears in the desktop and mobile "hybrid architecture" processor rows (Table 1-1).
  - Section 9.1.2 "Arctic Wolf Microarchitecture Off-Module Response" and 9.2.2 "Arctic Wolf Microarchitecture Memory Auxiliary Field Layout" exist. Their body text was truncated in my read, so I did not take figures from them.
- **Not found in any source I could read:** which Nova Lake core (P or E) carries AVX10, APX or AVX-512; cache sizes; decode, rename or ROB widths; cluster size; SMT; power or IPC claims. Articles that repeat a "big changes" line are the authors' expectations, not Intel's.
- **Release timing.** Nova Lake is placed in Intel's 2026 roadmap. Reports say the flagship may follow later, so no launch date is recorded here.

### Open items that gate any Arctic Wolf proposal

- Does the Arctic Wolf LPE tier carry AVX10 or APX at all? Intel's document lists them for Nova Lake without naming the core. **Rule (coordinator, Dec 16):** any vector or extended-register unit must be power-gated, so it never raises the always-on floor (0.18 W per core, sub-µW idle per cluster). V1's "AVX-512, AMX, P-SMT absent" stays the default until Francis says otherwise.
- Cluster size, decode and ROB width for Arctic Wolf: unsourced. The 4-core cluster in V1 is the working assumption.

## Re-check of earlier proposals against Arctic Wolf

- **P1. Cluster as the scalable unit.** Still applies if the 4-core cluster identity carries over. Unverified for Arctic Wolf.
- **P2. Per-cluster activity and thermal counters into HWTD telemetry.** Unchanged. Coordinator ruling: counters are negligible next to a cluster, so treat as fine.
- **P3. Cluster power-gate ageing counters.** Unchanged. Applies to the 06E island either way.
- **P4. Always-on integrity check on one cluster.** Unchanged. Its cost depends on the cluster's active time, which is still to be measured.
- **B1. Shadow-branch recovery (Skia-style).** Needs an Arctic Wolf front-end size before any scaling. The Skia figures (~5.7% in the authors' simulation, 12.25 KB buffer) are for a Golden Cove-like core, not for this core. Coordinator: B1 is a good fit, to be sized.
- **B2. Compile-job prefetch hint.** Unchanged. The hint comes from the HWTD compile job, so it needs no ISA change on Arctic Wolf either.

## Kept

- **Shader-compile job class on Arctic Wolf.** HW Thread Director steers shader-compile work to the LPE cores so compiles never preempt game threads. Present on every SKU, including Atom. Source: Elementalist V2 decisions (shader-compile.md).
- **No L0.** Per the Elementalist V2 decisions, the L0 instruction-side buffer applies to UHP (96 KB) and DP (128 KB) only. Arctic Wolf keeps the V1 Darkmont hierarchy.
- **Cache hierarchy at V1 sizes.** L1 128 KB per 4-core cluster, L2 1 MB per cluster, unchanged (Francis, Dec 16).
- **Fully dynamic power and clocks.** AFFINITY and HWTD adapt to the environment; every chip idles below 1 W (Francis, Dec 16).
- **Node-level items from 06E.** Per-island regulators, Vmin ladder, back-bias re-tune, ECC and scrub on memories, −55 to 125 °C external range with Tj ≤ 105 °C self-heating cap. The core sits on the 06E low-voltage island, so these apply.

## V1 Thread Director: checked, complementary (Dec 16)

- V1 already has predictive wake-ahead: the LPNPU forecasts runqueue state and pre-stages cores ("Predictive Core Preparation"), and "proactive wake from LPNPU predictions". So a compile-burst wake-ahead is V1 behaviour and not proposed.
- V1 Thread Director routes software builds (compiler plus linker): "DP and SPE fan out across the compile; UHP takes the linker's critical path". The kept Elementalist item is a separate HWTD job class for GPU shader compiles, steered to the LPE core. Both stand (coordinator ruling).

## DECIDED: ISA for Arctic Wolf (Francis chose "Both" on a card, Dec 16 20:53 UTC; relayed by coordinator)

- **P5. APX (Intel Advanced Performance Extensions). DECIDED.** Intel's ISA reference lists APX for Nova Lake. Rationale: 32 general-purpose registers can cut spills in compiler code, which is the always-on compile job's workload. Cost: power is expected to be near zero. Not measured. Gain on spills: a coordinator estimate, not sourced. Precedent: Intel APX specification.
- **P6. AVX10.2 ISA at 512-bit width, executed on a 256-bit datapath (double-pumped), power-gated when idle. DECIDED.** Updated from the Dec 16 20:53 UTC decision.
  - **Scope.** Francis's message (20:53 UTC): "all the cores should probably have APX, and the latest Nova lake". The coordinator reads that as every Eventide core getting the Nova Lake ISA baseline: APX plus AVX10.2 with 512-bit vectors. The coordinator has applied this baseline across the Eventide cores; Intel's Nov 2025 APX and AVX10.2 confirmation is the precedent.
  - **Sourced.** Intel's ISA reference lists APX and AVX10.2 for Nova Lake (TechPowerUp, Nov 13 2025, "Intel officially confirms AVX10.2 and APX support in Nova Lake"). 512-bit execution on both P-cores and E-cores is a Linux kernel patch report (TechPowerUp, July 7 2026; Tom's Hardware). Intel has not officially announced 512-bit on E-cores.
  - **Coordinator ruling.** Arctic Wolf executes AVX10.2/512 on a 256-bit datapath, double-pumped (the Zen 4 AVX-512 approach). Area and leakage stay near the 256-bit cost, so the ~0.15 W estimate holds. Area and power are estimates, not measured.
## Kept: Both-Edge Clocking on the LPE core (Francis, Dec 16 20:04 UTC; name TBD)

- **Decision.** Flip-flops latch on both clock edges, so the clock grid runs at half frequency for the same work. Francis kept it for the LPE core; the product name is still to be chosen.
- **V1 stays the record.** V1 says 0.18 W per core. Show the V2 figure next to it, labelled as an estimate.
- **V2 estimate (coordinator, not measured).** About 10–15% of core dynamic power saved, taking the LPE from about 0.18 W to about 0.155–0.165 W per core at the same performance. Flip-flop area +10–20%, about 1–3% of the core.
- **Checks before any figure is quoted:** (1) the clock-tree power saving at half frequency, sized against the flip-flop count; (2) that logic paths still meet timing at the same performance; (3) the area figure, which is the largest unknown.
- **Resonant clock mesh check (Dec 16 20:05 UTC).** The V1 LPE page has no resonant clock mesh: it has no "resonant" or "mesh" text. The resonant mesh is on the V1 Lunar Eclipse page (LC oscillator, "−30% clock power vs conventional" on 06E). The Eventide overview has a chip-level row "Clock network: Multi-Vt adaptive body biasing; resonant clock mesh", which does not say whether the LPE core is covered. Result: the saving stays at the coordinator's 10–15% figure for the LPE core as V1 describes it. If the overview row covers the LPE core, the two savings would multiply and the figure drops to about 8–12%. That reading is to be settled by Francis.
- **Interaction with the other LPE proposals.** P7 (clock stretch) acts on the clock grid, so it must be re-checked against a half-frequency grid. P7 is noted for re-check. P2 and P3 counters are unaffected. P8 (idle scrub) is unaffected.

## DECIDED: lowest LPE wattage (Francis, Dec 16 20:27 UTC, relayed by coordinator)

- **Francis: "Whatever's the lowest possible wattage."** The Arctic Wolf LPE core gets two clock items, stacked:
  1. **Resonant clock mesh**, V1 Lunar Eclipse technology, extended to the LPE core. The V1 LPE page did not have it; this is a new extension, not a V1 spec. V1 Lunar figure: about −30% clock-network power on 06E versus a conventional mesh.
  2. **Both-Edge Clocking** (KEPT above).
- **Coordinator estimate, not measured: about 0.15 W per core, down from V1's 0.18 W.** V1 stays the record; the V2 figure is shown next to it as an estimate.
- **Costs.** The mesh adds on-die inductor area. On a core this small, that area is significant, and it is unsized. Both-Edge adds flip-flop area of +10–20% (estimate).
- **Checks before any figure is quoted:**
  1. The clock-network share of LPE core dynamic power is not sourced. The 0.15 W figure depends on it. Both savings act on the same clock power, so they overlap and do not simply add.
  2. Mesh inductor area on the LPE core, in mm².
  3. P7 (clock stretch) is re-checked against the mesh and the half-frequency grid.

## Light-use ledger at 0.15 W per LPE core (coordinator request, Dec 16 20:38 UTC)

Francis's goal: the LPE, at about 0.15 W, handles light browsing (scrolling), video watching and Zoom or Meet snappily. The coordinator does the physics. These are sourced figures and gaps, not a physics check.

**V1 already claims the goal.** The V1 Eventide overview says the LPE is "all within the LPE's sustained operational envelope": "Video playback, Zoom calls, web browsing, and background tasks". So the target is V1 content stated as an envelope, not a new block. The gap is the number.

**Offload (V1), so the CPU does less:**
- Scrolling and window composition run on the 2DKR compositor, the "2D Kanvas" path: "keeps scrolling silky while GPUs sleep" (V1 GPU/2DKanvas page).
- Video decode for streaming and calls: MFX QuickSync Low-Power on 14A-E ("handles all routine decode (streaming, video calls, background capture review)"). BionzXR is for encode and AI upscaling.
- Camera and call video: IPU 8.2 ISP pipeline (encode on H.265/VP9 or lossless).
- Audio: Klangkerne tile. Wake and scene AI: LPNPU, 88 TOPS under 1.5 W.
- So the LPE's job in a call or a video is UI, JS and call control, not codec work.

**Power ledger (per core, W):**
| Item | Value | Source | Status |
|---|---|---|---|
| V1 min operating power per core | 0.18 | V1 LPE page | record |
| Both-Edge Clocking, dynamic power | −10 to −15% | coordinator estimate | kept, est. |
| Resonant clock mesh, clock network | −30% on the mesh, stacked ~55–62% clock network | V1 Lunar figure; coordinator combined | decided, est. |
| Combined | ~0.15 | coordinator estimate | estimate only |
| Vdd point | not stated for LPE | V1 gives only the −80 mV bin; 06E Vmin ladder 0.20/0.25/0.30 V is for SRAM and islands | gap |
| Achievable frequency at 0.15 W | not stated | V1 gives base 0.8 GHz, turbo 3.0 GHz, no curve | gap |

### Coordinator rulings on the ledger (estimates, Dec 16 20:39 UTC)

- **(a) Light-use tasks, scaled to V2.** V1's workload map was built on V1 06E (+54% vs 14A). The decided V2 06E is 2.96× vs 14A, so V2 adds about 1.92×. With mesh and Both-Edge (about 0.83× power), V1's per-task figures scale by about 0.43: email about 0.09 W, notifications about 0.09 W, background sync about 0.13 W, music about 0.17 W (mostly Klangkerne). Result: light-use tasks fit at or under 0.15 W per active core. Estimate only.
- **(b) Frequency at 0.15 W.** About 1.5–2 GHz, between V1 base (0.8 GHz) and turbo (3.0 GHz), lifted by the node. Estimate only. Snappiness comes from HWTD bursting the LPE to turbo for millisecond-scale UI events, with Lunar wake as the fallback.
- **(c)** Real-world anchor dropped (see gap 3).
- **(e), (f)** Out of LPE scope: tab and memory capacity is a cache question; the 5 W office target is for Lunar Eclipse.

**Gaps, for the coordinator:**
1. **V1's own workload map is above 0.15 W.** The V1 LPE page lists email about 0.2 W, music about 0.4 W, background sync about 0.3 W, notifications about 0.2 W. A 0.15 W per-core figure is below V1's own email number. So the 0.15 W has to be per core with the work spread over clusters, or the workload numbers need restating. This is a V1-consistency point to settle, not a V2 proposal.
2. **Frequency-power curve.** No V1 curve, no V2 curve. Without it the "snappy" claim cannot be checked. A 0.15 W core may only reach the base clock, not 3.0 GHz.
3. **Real-world anchor: dropped** (coordinator ruling, Dec 16). No absolute watt figure for a comparable core was found in readable sources.
4. **Browsing is JS-heavy.** V1 gives no width or IPC for the LPE core, so page-JavaScript throughput cannot be estimated. Scroll is handled by the 2DKR path, but page JavaScript is not.
5. **Tabs and memory.** "Hundreds of tabs" in the Lunar goal is a memory and cache question, not an LPE one. Not in this ledger.
6. **Scope.** Francis's second target (Lunar Eclipse at 5 W running office work at last-gen P-core speed) is a separate Lunar V2 question and is not in this ledger.

**What helps (kept or proposed, cited above):** Both-Edge Clocking (kept); resonant mesh (decided); P7 clock stretch (KEPT, area still to size); P2/P3 counters (negligible area); P8 idle scrub (no performance cost); the power-gated clusters (V1). **Proposed APX** would cut spills in JS-adjacent compiler code, minor for browsing.

## KEPT: round 2, P7 and P8 (coordinator, Dec 16 19:50 UTC; Francis, Dec 17 18:53 UTC: "I already approved everything there.")

**V1 check first.** The V1 Darkmont page has no critical-path monitor, clock stretch or adaptive timing. Its only clocking terms are "clock-gate", "power-gate" and "finer-grained clock distribution". The V1 Solar Eclipse page mentions critical-path length only, not monitors. So P7 is new for the LPE core.

- **P7. Per-cluster critical-path monitors with adaptive clock stretch (Solar P1, applied to the LPE core). KEPT.** Replica critical paths in each cluster report timing slack; the clock stretches for a few cycles on a detected droop, instead of holding a static guardband. Feeds HWTD, sharing the sensing cost already in P2. Precedent: adaptive clock stretching in server CPUs (IBM POWER line).
  - **Gain.** Less static guardband on the 06E low-voltage island, which the Vmin ladder already works against. The LPE core's 3.0 GHz turbo gives a 333 ps cycle, so the clock-stretch benefit is smaller here than on Solar Eclipse's 10 GHz path. Gain is a margin reduction, not a clock-speed gain.
  - **Cost, against the 0.18 W per core budget.** Replica paths and sampling logic draw dynamic power and add area. Area is unsized. Power is unsized. Rule: the monitors must be power-gated with their cluster, so they draw nothing while the cluster sleeps (sub-µW idle). Under that rule, the cost only appears while the cluster is active.
  - **Verdict for now:** proposed, but the 0.18 W floor is not affected if the monitors are power-gated with the cluster. The area check is the gate.
- **P8. Idle-cluster ECC scrub. KEPT.** The inherited 06E ECC and scrub (node item) can run during a cluster's clock-gated idle state, which draws under 0.01 W in V1, rather than as a separate wake. Power-gated clusters lose their SRAM contents, so the scrub runs only in clock-gated time. Cost: scrub energy, small and unsized. Gain: memory errors are caught between bursts, with no performance cost. Precedent: DRAM patrol scrubbing.

## KEPT: extremes for the LPE niche, X1–X7 (coordinator request Dec 17; Francis, Dec 17 18:53 UTC: "I already approved everything there." X8 stays DECLINED.)

Re-read: V1 LPE page covers 06E node, −80 mV bin, sub-µW cluster idle, <1 ns power gating, per-cluster DVFS, LPNPU wake and prediction, CET, FOveros photonic Kache access, 128 KB L1 and 1 MB L2 per cluster, 8 MB L3, "area-optimized TAGE", and the uOP cache / loop stream detector (pipeline diagram). "SMT None" is a spec line; only AVX-512, AMX and P-SMT are called deliberate exclusions. Nothing below repeats those. Precedents are from the literature and were not re-fetched in this session; sources to be checked before any page text.

- **X1. Drowsy L2 ways.** Idle L2 ways drop to a retention voltage that keeps data and wakes in a few cycles. Gain: lower L2 leakage on the sub-µW idle path. Cost: a few cycles on a drowsy hit; retention-supply area, small. Precedent: drowsy caches (Flautner et al., ISCA 2002).
- **X2. Pipeline gating.** Fetch is throttled while the branch predictor is low-confidence, so wrong-path work is not spent at all. Gain: energy per instruction on the efficiency path. Cost: a small throughput loss on hard-to-predict code, plus confidence-estimator area. Precedent: pipeline gating (Manne, Klauser, Grunwald, ISCA 1998).
- **X3. Interrupt and wakeup coalescing in hardware.** Notification, timer and sensor events are batched into one wake, with a per-event latency budget set by HWTD. Gain: fewer cluster wakes, so more time in sub-µW. Cost: bounded latency, which HWTD sets per event class; near-zero area. Precedent: NAPI interrupt coalescing in Linux networking.
- **X4. Cache-line compression in L2.** Base-delta-immediate compression, so the cluster's 1 MB L2 holds more of a browsing working set at the same SRAM area. Gain: effective capacity, fewer L3 trips. Cost: decompression latency on hits and a compressor, unsized. Precedent: BDI (Pekhimenko et al., PACT 2012).
- **X5. JavaScript number-conversion instruction.** A single instruction for the JS double-to-int32 conversion, the hot step in page scripts. Gain: fewer instructions on JS-heavy browsing. Cost: one small functional unit. Precedent: Arm FJCVTZS, added in ARMv8.3-A for JavaScript. Needs an ISA decision on Intel's side.
- **X6. Adaptive body bias on the LPE core.** Per-cluster body bias, as V1 Lunar's "multi-Vt ABB" does on the UHE cores; the LPE core currently inherits 06E node items only. Gain: lower leakage at the sub-µW idle point and tighter Vmin. Cost: bias-well area and bias-generator power, unsized. Extends V1 Lunar, not a new block.
- **X7. Retention flops in the always-on cluster state.** Cluster state is kept on power-gating, so the cluster wakes without a cache refill. Gain: faster wake on the interrupt path. Cost: retention leakage; this trades against the sub-µW idle target, so it needs a number. Precedent: retention flops in mobile CPUs.
- **X8. Two-thread fine-grained interleave without SMT resources. DECLINED (Francis picked "Neither" on the card "Give Arctic Wolf or Lunar Eclipse a 2-thread SMT mode?", Dec 17, relayed by coordinator).** No SMT on Arctic Wolf. V1 "SMT None" stands.

Not proposed (nothing here must exceed the 0.15 W budget): a larger ROB or wider decode (V1 pipeline choice; would move the core), and any extra always-on unit beyond the cluster's existing LPNPU link.

## REJECTED for now, signature: Hush Loop (was PROPOSED, favoured by Francis Dec 17 20:00 UTC; Francis rejected all proposals for now, Dec 18)

- **What.** Hot loops replay from a loop buffer while fetch, decode, branch prediction and the L1 instruction cache are fully power-gated. The front end is off for the whole loop body.
- **Working spec (coordinator, Dec 17).** A 128–256 µop buffer, sized for video, Meet and JavaScript loops. The only cost is one mispredict at loop exit.
- **V1 check.** The V1 LPE page already has a "uOP CACHE / LOOP STREAM DETECTOR" block in its pipeline diagram. Hush Loop extends that existing detector; it is not a new block. The new part is full front-end shutdown during replay, which V1 does not describe.
- **Precedent.** Intel Loop Stream Detector, extended to full front-end shutdown.
- **Status.** Proposed, not Kept or locked. Francis favours it as the core's signature invention (Dec 17 20:00 UTC: "Hush Loops is novel. good idea."). Per his standing rule (relayed Dec 18 04:06 PH), nothing decided without him is Kept or locked. Its polish is still in progress with the coordinator, so figures for buffer size, exit cost and power saving are working numbers, not measured.
- **Open.** Buffer area on a 0.15 W core, unsized. Exit-mispredict cost per loop, unsized.

### Hush Loop polish (Dec 17 2026, PROPOSED, working numbers)

Status: docs only, PROPOSED. Nothing here is measured on Arctic Wolf.

**1. Loop sizes (not measured here).** The requested profile (DynamoRIO, Intel SDE or gem5 on a browser JIT, a WebRTC or video-call path, and a video player) was not run in this session. What was checked: Intel SDE's download host answers, but the URL tried returned a non-binary page, so no SDE binary was obtained. DynamoRIO's GitHub releases return 403 from this container. gem5 sources are reachable, but building gem5 and capturing real browser traces is beyond this pass. A search for published loop-size distributions for JS and video workloads found no source with loop-size coverage numbers. The one JS paper checked (Musleh and Pai, 2015) reports no loop sizes. So the 128-, 256- and 512-µop coverage figures are open, and they remain the first measurement to run.

**2. Bigger than single loops (proposal, sized estimates).** Options to hold whole loop nests and hot traces in the same buffer:
- A: 256 µop buffer for single innermost loops (current spec). About 2.5 KB of µop storage at ~10 B per µop. Working figure only.
- B: 512 µop buffer holding one loop nest of up to two levels. About 5 KB of µop storage. Costs more area and leakage, which must be checked against the 0.15 W budget.
- C: 256 µop buffer plus a 4-entry trace tag table for hot straight-line traces that span a taken branch. About 2.5 KB plus about 64 B of tags. Replays a trace at the taken-branch boundary; a mispredict at a trace exit is the only cost.
Option A keeps the buffer on the V1 detector's scale. B and C are not proposed as additions; they are alternatives for Francis to weigh. Sizes assume ~10 bytes per µop and are not taken from a design.

**3. Front-end power share (published figure found, with a caveat).** Bose et al. (the LPX prototype), as quoted in Albonesi et al. (ISCA 2003, [isca03_1.pdf](https://www.csl.cornell.edu/~albonesi/research/papers/isca03_1.pdf)), state that the front end consumes "about 20% of the net chip system power and about 35% of each processor core." This is for a high-performance out-of-order core, not a 0.15 W efficiency core, so it is an upper bound for the front end's share on Arctic Wolf, not a substitute for a measured figure. No published front-end share for a low-power core was found. The 0.11–0.12 W figure is a coordinator estimate, not a measurement: 0.15 W LPE with the front end gated during loops, saving about 20–25% of core power. It sits inside the 20–35% range above, which is the upper-bound source.

## Considered and not proposed

- Ahead branch prediction (+4.4% IPC at ~1.5× energy per prediction, ISCA 2025). Energy cost. Kept only for Lunar Eclipse and above.
- Memory renaming and load address/value prediction. Area and energy cost.
- Wide bitset units for compile liveness and interference. Area cost; Francis's separate idea, routed through the coordinator.
- AMX and P-SMT. Excluded by V1 on purpose, and still excluded. V1's AVX-512 exclusion is superseded by P6 (AVX10.2 at 512-bit, double-pumped on a 256-bit datapath, power-gated; Francis "Both" card, Dec 16), and APX is added by P5.
- Second taken branch per cycle. Predictor cost; no precedent in these sources.

## Sourced context for the front end (Skymont, not Arctic Wolf)

These figures are for Skymont, the Lunar Lake and Arrow Lake E-core. Source: Chips and Cheese, "Skymont: Intel's E-cores reach for the sky". They are context only, not Arctic Wolf figures.

- Decode: three clusters of 3-wide decoders, 9 per cycle. Rename limits sustained throughput to 8 per cycle.
- ROB 416 (Crestmont 256). Last-level BTB 8K targets. First-level BTB 1K, zero-bubble taken branches.
- No micro-op cache and no loop buffer. L2 4 MB per cluster.

## KEPT: P1–P4, B1, B2 (Francis, Dec 17 18:53 UTC: "I already approved everything there." Relayed by coordinator, Dec 17.)

- **P1. Cluster as the scalable unit.** See the re-check above.
- **P2. Per-cluster activity and thermal counters into HWTD telemetry.** Negligible area (coordinator ruling).
- **P3. Cluster power-gate ageing counters.** Feeds the inherited 06E reliability items. Fencing only on real failure.
- **P4. Always-on integrity check on one cluster.** Reads HWTD sensor logs and security alarms while the big cores sleep.
- **B1. Shadow-branch recovery in the decode path (Skia-style).** Gain: ~5.7% geomean in the authors' simulation on front-end-bound apps. Cost: a 12.25 KB side buffer in their configuration, to be scaled; extra decode energy. Precedent: Skia, arXiv 2408.12592.
- **B2. Compile-job prefetch hint (AsmDB-style).** Gain: AsmDB reports a 90% cut in I-cache misses on warehouse-scale workloads, not compilers, so compile-path gain is unknown. Cost: one hint encoding plus a small queue. Option (coordinator): the hint is set by the HWTD or driver compile job, so no new ISA encoding is needed. Precedent: AsmDB.
