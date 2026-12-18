# Venusmont 4 (SPE) V2 notes

Status: first batch and the node-area redo done (Dec 16 2026). Coordinator approved P1–P4 and the merge after the redo. Nothing here is a page plan.
V1 source: `Intel/Eventide/CPU/Venusmont/index.html` (main). Overview card: `Intel/Eventide/index.html` (Venusmont card).

## V1 framing (verbatim)

- Headline: "VENUS / MONT"
- Subhead: "Nine cores fit where one used to stand."
- Section label: "Design Philosophy · Density as a Superpower"; heading: "The Server Farm in Your Chassis"
- Section label: "Die Area Comparison · 9× Density Visualized"; heading: "Same Area. 9× Cores."
- Section label: "Pipeline Architecture · 4-Wide, Area-Optimized"; heading: "Narrow. Dense. Massively Parallel."
- Badges: "Intel 04A · 0.4nm-class GAA", "9× Core Density per UHP Area", "288+ Cores in X500 SKU", "AVX-512 + VNNI2 Full Width", "4-Wide Decode · Area-Optimized", "No P-SMT · No V8 HyperBOOST"
- Stat cells: "9×" Cores Per UHP Area; "288+" Max Cores in X500; "+320%" Core Density vs PTL E-Core; "+280%" MT Throughput vs PTL.
- Gen-on-gen block (vs Panther Lake E-Core): Core density +320%; MT throughput +280%; Perf/W (parallel) +38%; Max thread count +900%+.
- Feature titles: "Fine Power Gating", "Full-Width AVX-512", "9-SPE Cluster L2", "TD Class 3 Dispatch", "Scientific Simulation", "3D Rendering", "AI Data Preprocessing", "Parallel Compilation".
- Closing line of the design section: "Venusmont is deeply aware of its domain."
- Disclaimer in the page: "Illustrative scaling curves — not claimed benchmark results".

Name conflict (V1 uses three forms): subhead "Spammable Performance E-Core"; spec "SPE — Spammable E-Core"; overview card "SPammable E-Core". Open for the coordinator.

## V1 facts (for reference)

- Clocks: base 1.8 GHz, max turbo 3.6 GHz. SMT none. Decode 4-wide. Thread Director class 3 ("Parallel Density").
- Caches: L0 24 KB per core; 9-SPE cluster L1 128 KB; cluster L2 2 MB; compute-tile L3 12 MB (48 MB across 4 tiles, superseded, see below); Kache Kore 4 GB bLLC.
- 288+ cores in X500 = 4 compute tiles. Derived: 72 cores per tile = 8 nine-core clusters per tile (V1 never states this).
- Power: per-core gate, under 1 ns transition, sub-µW idle (V1).
- Area basis: 9 SPE in the area of one UHP core (about 0.84 mm² per the overnight research, `docs/v2/...` Solar Eclipse basis).

## V1 baseline carried into V2 (verbatim audit, Dec 18; full quotes in V1-AUDIT.md)

Every V1 technology below stays in V2 unless a line names its replacement.

- **Node:** Intel 04A ("0.4nm-class GAA"). Five-class lineup: UHP, DP, SPE on 04A; UHE, LPE on 06E. V1 body text says "GaNSi gate material" (flagged; Francis's call).
- **Density:** nine SPE in the area of one UHP Solar Eclipse core on the same 04A node; "4-wide decode vs 8-wide, no deep OOO engine, cluster-shared L2 instead of per-core large private L2". A 4-wide decoder is "approximately half the silicon area of an 8-wide decoder".
- **Core:** 4-wide decode; "streamlined OOO" (rename/ROB), no OOO depth near the DP's 720-entry ROB; branch prediction in fetch; no SMT, no Hyper-Threading.
- **Clocks:** base 1.8 GHz, max turbo 3.6 GHz. SKU bins: 3.2 GHz (U, V), 3.4 GHz (H), 3.5 GHz (HX), 3.6 GHz (HK, HKX).
- **ISA (V1):** AVX-512, VNNI2, AVX-VNNI, CET present. AMX, P-SMT, TBM 5.0 absent. V8 HyperBOOST not supported. V2 adds APX and AVX10.2 (Francis). AMX stays out (Francis card).
- **Vector units:** full-width AVX-512 and VNNI2, V1 "sized identically to those in the DP core". V2: full width kept (Francis); shared one unit per 3 cores (T2; status to check).
- **Caches (V1):** L0 24 KB per core (V2: removed, Francis); cluster L1 128 KB shared I+D (V2: about 192 KB without L0, estimate); cluster L2 2 MB per 9-SPE cluster; L3 12 MB per tile, 48 MB total (V2: 24 MB per tile, 96 MB on X9); L3 → FOveros 2.0 photonic fabric → Kache Kore 4 GB bLLC, APU-shared, "−70% latency vs DRAM"; bLLC miss → ZAM / DDR6.
- **Power:** per-core fine gate, under 1 ns transition, sub-µW idle; "288-core population remains viable at mobile TDP through selective activation".
- **Thread Director:** Class 3 — Parallel Density. The 9-SPE cluster presents as a single scheduling unit. HWTD does "cluster-level scheduling · per-core fine power gate management · tile sleep/wake arbitration". Threads start on UHE (Class 0) and move to the SPE cluster only when throughput-bound. Compile: "DP and SPE fan out across the compile; UHP takes the linker's critical path." Low-power affinity: "UHP/SPE cores idle or low power".
- **GPU coupling:** MESH/BVH (SBP) Stage 2, leaf-level bbox refit, runs on SPE; falls back to idle LPE (Darkmont) where SPE is absent; "never SPE-exclusive". Results stream to Kache Kore over FOveros 2.0.
- **Workloads:** scientific simulation, 3D rendering (Blender, V-Ray, Arnold), AI data preprocessing (with VNNI2), parallel compilation ("make -j288"), encoding and "server-class fan-out" (TD page). Scaling chart 8T/32T/64T/128T/288T, labelled illustrative.
- **Gen-on-gen vs Panther Lake E-core:** core density +320%, MT throughput +280% ("same thermal envelope"), perf/W (parallel) +38%, max thread count +900%+.
- **Lineup:** Core Xeon 500 288+ (X9 288, X7 144); Core Ultra 500 "limited SPE" (U3 9, U5 18, U7 27, U9 36); Core i500, Core 500, A and P series: none. SPE overclocking ("per-tile granular multiplier unlock") on HK/HKX SKUs.
- **V1 conflicts to resolve (Francis):** SKU ISA row says "AVX-512 (UHP/DP only)"; Core i500 HK SKUs list SPE overclocking with no SPE; four name forms incl. "Spatial Processing Engine" (TD page). See V1-AUDIT.md §8.

## Kept (decided items that apply to Venusmont 4)

- 04A current pick (Dec 16), open to change. Francis has not locked it; many rounds of back and forth remain. Node heroes approved (04A: "The world's first process node below half a nanometre.").
- Kache: SRAM hot tier on 04A, IGZO capacity on 06E; Kache stays central. Venusmont's L4 path touches the 04A hot tier.
- L3 24 MB per compute tile (X9 = 96 MB). V1's 12 MB per tile is superseded. Per-core L3 share rises from about 167 KB to about 333 KB at 288 cores.
- HWTD = scalable director cores. Cluster scheduling stays with HWTD.
- Power fully dynamic; every chip idles below 1 W. Per-core fine gating (V1) stays.
- Reliability rule: nothing that costs performance, efficiency or meaningful area.
- Sensors everywhere, with the sensing cost shared as HWTD telemetry (Francis, Dec 16).
- Per-island regulators and thick backside rails on 04A (Dec 16 card). The Vmin Ladder on 04A is 0.25/0.30/0.35 V (Dec 16 change, open to change).
- Operating range: external −55 to 125 °C, self-heating Tj ≤ 105 °C enforced by HWTD.

## Proposed (awaiting coordinator checks)

P1. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Cluster as power island.** Each 9-SPE cluster is one island for the 04A per-island regulators and Vmin Ladder. Estimated about 32 islands per X9 (derived). Area: regulator per island is decided under 04A; the coordinator still needs its area figure for the 9-core island.

P2. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Telemetry per cluster.** One HWTD counter block per 9-core cluster (IPC, stall class, L2 miss, gate state) instead of per core. Meets the sensors-everywhere approval at lower sensor area than per-core counters. Area: negligible per the coordinator (counter block per cluster).

P3. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Idle-core self-test.** Gated SPE cores run BIST and ageing checks during idle windows. V1 says most of a 200+ core population is idle at any time, so the test runs with no performance cost. Results feed HWTD (reliability rule). Area: negligible per the coordinator (BIST wrapper).

P4. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Hot-spot spreading.** Above a temperature threshold only, HWTD spreads Class-3 work across clusters to avoid one hot cluster. Below the threshold behaviour is unchanged. Trade-off: cluster L2 locality falls while spreading is active.

### Bold throughput-per-area proposals (coordinator request)

B1. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Cluster L2 on the 06E base die.** The 2 MB cluster L2 sits on the 06E SRAM base under the 04A logic die (cross-node Foveros base). Gain: about 0.23 mm² of 04A area per cluster freed, about 0.025 mm² per core, which the logic budget can use. Cost: L2 hits cross the vertical link, so L2 latency rises by the link hop. Latency number not sourced yet. Precedent: AMD 3D V-Cache (SRAM die bonded under logic); Intel Foveros base-die concept in the node docs.

B2. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). AVX-512 upper-lane power gating in SPE cores.** The wide units gate when a core runs no vector code and wake on the first vector op. Gain: AVX-512 leakage leaves idle and scalar-heavy cores, which fits the sub-µW idle goal. Cost: a warm-up delay on the first vector op after a gated period. Precedent: Skylake-SP AVX-512 power gating with a warm-up period of roughly 10 µs (Intel public documentation, to verify). The V1 claim of full-width AVX-512 per core stays.

B3. **REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Cluster sleep with L2 kept on its own rail.** Whole 9-SPE clusters gate while their L2 stays on the 06E dynamic rail (about 0.45 V). Gain: a woken cluster does not refill L2 from Kache, which avoids the warm-up cost. Cost: L2 keeps leaking on its rail while the cluster sleeps. Precedent: 06E dynamic rail already decided for large arrays; per-island gating is decided on 04A.

## Physics check (redo, Dec 16 2026, on the current node picks)

Basis (coordinator ruling): compute tiles are on 04A, not a Node-2 proxy. Cluster L2 can sit on the 06E SRAM base die under the stack. Figures are from `docs/v2/intel/nodes` on v2-docs.
- 06E signature cell (large arrays, 0.45 V rail): 0.010 µm²/bit (planning 0.0102–0.0105). Used: 0.0105.
- 06E assist cell (small hot arrays, 0.2 V per-island target): 0.013–0.014 µm²/bit. Used: 0.0135.
- Periphery and array overhead: **1.3× (my estimate, not sourced)**. Every SRAM figure below carries it.
- Budget: 0.84 mm² per UHP core on 04A (overnight research basis). Nine SPE cores get the same area.

| Block (one 9-SPE cluster) | Bits | Cell | Raw mm² | With overhead | Where |
|---|---|---|---|---|---|
| L2 2 MiB | 16.78 Mbit | 0.0105 | 0.176 | 0.23 | 06E base die (under stack) |
| L1 128 KiB | 1.05 Mbit | 0.0135 | 0.014 | 0.018 | 04A |
| L0 9 × 24 KiB | 1.77 Mbit | 0.0135 | 0.024 | 0.031 | 04A (may be flop-based, larger) |

- SRAM left on the 04A logic die per cluster: about **0.05 mm²**.
- **Logic budget per SPE core on 04A: (0.84 − 0.05) / 9 ≈ 0.088 mm²**, covering the 4-wide front end, the OOO engine, and the full-width AVX-512 and VNNI2 units.
- If L2 were on 04A at the same cell, the logic budget would drop by about 0.23 mm² to about 0.06 mm² per core. That case needs the 04A SRAM bitcell, which the node docs do not give.
- **Open, not sourced here:** AVX-512 datapath area per core. The 0.088 mm² figure is only as good as that number. The coordinator's check should use it.

## V1 conflicts for Francis (carried by the coordinator)

1. **Name: REOPENED (Dec 18; the Dec 16 ruling was the coordinator's, not Francis's).** V1 has four forms: "Spammable Performance E-Core" (core hero), "SPE — Spammable E-Core" (spec), "SPammable E-Core" (hub), "Spatial Processing Engine" (Thread Director page). Francis's call. V1 spec table "SPE — Spammable E-Core" and overview card "SPammable E-Core" need the same wording fix on their pages.
2. **04A badge:** this page says "Intel 04A · 0.4nm-class GAA". The approved 04A hero is "The world's first process node below half a nanometre." The page wording may need an update.
3. **GaNSi gate material:** V1 body text ("GaNSi gate material") and the overview 04A card. The 04A README says no GaN or GaN-Si gate stack is in production and marks the claim "Remove". Francis's call.
4. **Voltage floor:** the overview 04A card says "0.35V min operating". Decided floor is 0.25 V with the Vmin Ladder. Not on this page, but this page's cluster islands depend on it.
5. **AVX-512 on SPE (V1 vs V1):** all 107 SKU pages say "AVX-512 (UHP/DP only)"; the core page says "AVX-512 + VNNI2 Full Width". V2 keeps full width (Francis). Francis's call on the SKU row.
6. **SPE overclocking on Core i500:** I3/I5/I7/I9-HK list "Yes — UHP, DP, SPE" but the same pages say "Not present · Core i500 Compute Tile is UHP + DP only".
7. **L0 wording:** "24 KB / core shared", "Per-Core L0", "24 KB / CORE (SHARED IN CLUSTER)". V2 removes L0 (Francis), so this matters only for V1 text.
8. **Cluster L1 128 KB** is missing from the spec table and hub card; it appears only in the pipeline text, diagram and ladder.
9. **Core count:** "288+" and "hundreds" vs exactly 288 (X9) and 144 (X7) on SKU pages.

## Open questions (coordinator answers, Dec 16)

1. SPE cache sizes: answered. Keep V1 sizes.
2. Canon SPE expansion: resolved (see V1 conflicts 1).
3. Cluster SRAM fit: redone on the current node picks above. About 0.05 mm² on 04A per cluster; logic budget about 0.088 mm² per core.
4. Area for P2 and P3 is negligible per the coordinator. P1 regulator area is still open.

## AVX-512 check (coordinator arithmetic, reviewed Dec 16)

Coordinator's arithmetic, all estimates:
- Skymont-class core about 1.7 mm² on N3 (figure not yet sourced).
- 04A logic density "about 40× N3" (coordinator). Used to scale to about 0.04 mm² per 4-wide core.
- Full-width AVX-512 adds 30–50% (Zen 4 and Sapphire Rapids precedent, not sourced here). Gives about 0.06 mm² per core, inside the 0.088 mm² logic budget.

Review against the current node docs:
- The docs do not contain a 40× ratio between 04A and N3. They give 04A logic at 85× vs Intel 22 nm (04A README), and N3B logic at 13× vs 22 nm (14A-E README). That makes 04A about 6.5× N3B.
- On that ratio a 1.7 mm² N3 core scales to about 0.26 mm², about three times the 0.088 mm² budget. AVX-512 at +30–50% makes that worse.
- So the 9× does **not** close on the current figures as written. It closes only if 04A logic density is about 40× N3. The current node docs do not support that.
- Open: a sourced Skymont core area (and whether it includes its L2), and the source for the 40× ratio. Both go to the coordinator.

Status of the 9× claim: **not confirmed** on the current node-doc ratio. Carried to the coordinator with this arithmetic.

## Closing 9× (coordinator request, Dec 16): routes and throughput cost

Ratio inputs (estimates, not all sourced):
- Lion Cove to Skymont area. Coordinator: about 4.5 vs 1.7 mm², 2.6×. Reader estimate (Tom's Hardware comment, Lunar Lake die annotation): Skymont about 33% of Lion Cove excluding L2, and four Skymont cores with their L2 are "just a little larger than a single Lion Cove core", which implies up to about 4×. Range used here: **2.6× to 4×**.
- Required SPE size as a fraction of a Skymont-class core: k/9 where k is the Lion:Skymont ratio. **0.29 at 2.6×, 0.44 at 4×.** That is 3.5× or 2.25× smaller.

Route estimates, as fractions of a 1.7 mm² Skymont-class core (all estimates, none sourced per route):

| Route | Area change (est.) | Throughput cost |
|---|---|---|
| R1 Narrow core: 4-wide decode, smaller ROB, fewer ports (V1 spec) | −0.50 mm² | Single-thread IPC down, est. 20–30%. Matches V1's own trade-off. |
| R4 L2 on 06E base die (B1) | −0.35 mm² | L2 hits pay the vertical-link hop. Latency not sourced. |
| R2 AVX-512 double-pumped on 256-bit (Zen 4 precedent) | +0.10 mm² | 512-bit ops take 2× the cycles. 256-bit and below unchanged. |
| R3 One AVX-512 unit per 3 cores, HWTD steered (Bulldozer shared-FPU precedent) | −0.13 mm² per core | Vector contention when 2+ of the 3 are busy. HWTD placement reduces it. |
| R5 L1 on base die (option, not yet costed) | −0.10 mm² (guess) | L1 hit latency. |

Stack R1 + R4 + R2 + R3 = about 0.82 mm², or **0.48 of Skymont**. Adding R5 gives about 0.72 mm², or **0.42 of Skymont**.

Result:
- At 4× (needs 0.44): **closes** with R1 + R4 + R2 + R3 + R5 (0.42).
- At 2.6× (needs 0.29): **does not close**. Best reach with this stack is about 0.42 of Skymont, giving about **6.3 SPE per UHP area** (2.6 / 0.42). At 4× the same stack gives about 9.5.
- Caveat: the 9× is a V1 headline. Closing it depends on the Lion:Skymont ratio, which we don't have a sourced figure for. The coordinator should decide on the ratio before choosing a route.

Recommendation for the coordinator: get a sourced Lion Cove and Skymont area (with and without L2) before this goes to Francis. If the ratio is 2.6×, the honest headline is about 6×, not 9×, unless R1 goes further (a Crestmont-class core, area not sourced here).

## Sourced ratio and proposed trade-offs (follow-up, Dec 16)

- Source: Tom's Hardware, Lunar Lake die annotation, "four Skymont E-cores slightly bigger than one Lion Cove P-core" (https://www.tomshardware.com/pc-components/cpus/intel-lunar-lake-cpu-gets-die-annotation-four-skymont-e-cores-slightly-bigger-than-one-lion-cove-p-core). No absolute mm² in the article.
- Implied Lion:Skymont with L2 included: about **3.6–4×**. Excluding L2, a reader's estimate (not sourced) puts Skymont at about 33% of Lion Cove, about 3×.
- Required SPE size as a fraction of a Skymont-class core, k/9: **0.40–0.44 at 3.6–4×**. The earlier stack (about 0.42) closes at 4×, and is marginal at 3.6×. At 3× (excluding L2) it does not close (needs 0.33).
- So the 9× closes on the with-L2 basis. The basis must be stated on any page or footnote.

### Kept and dropped trade-offs (Francis, Dec 16, revised)

- **T1 DROPPED. Double-pumped AVX-512.** Francis: keep FULL-width AVX-512. Superseded by T2 at full width. Recorded as a change, not a rejection of the idea.
- **T2 REJECTED (Dec 18: Kept only by a thread/coordinator). V1 restored: each SPE core has its own full-width AVX-512 and VNNI2 units, "sized identically to those in the DP core".** Was: one full-width 512-bit AVX-512 unit shared per 3 cores, HWTD steered. Gain: about 0.13 mm² per core saved versus a private unit (est., 0.20 mm² per full unit). Cost: vector contention when two or more of the three are busy. Precedent: Bulldozer shared FPU.
- **T3: L2 on the 06E base die. Stands under Francis's own stack decision** ("You can stack whatever tf you want under it though. Shovel everything under", Dec 16 21:00 PH). Gain: about 0.35 mm² per core off the 04A logic die (est.). Cost: each L2 hit pays the vertical-link hop. Latency not sourced. Precedent: AMD 3D V-Cache (SRAM die under logic).
- The narrow 4-wide core is V1's own spec, so its IPC trade-off is not a new cost.

## Revised 9× closure (full-width AVX-512 shared per 3 cores)

Same basis as before: fractions of a 1.7 mm² Skymont-class core (estimates). Lion:Skymont with L2 is about 3.6–4× (sourced range), so SPE must be 0.40–0.44 of Skymont, about 0.68–0.75 mm² in these units.

| Step | Area (mm², est.) | Running total |
|---|---|---|
| Skymont-class baseline | | 1.70 |
| R1 narrow 4-wide core (V1 spec) | −0.50 | 1.20 |
| T3 L2 to 06E base die | −0.35 | 0.85 |
| Private full-width AVX-512 (baseline for the saving) | +0.20 | 1.05 |
| T2 shared per 3 cores (saves 2/3 of 0.20) | −0.13 | 0.92 |
| Sharing pass, kept items (below) | −0.003 | 0.92 |
| L1 on base die (option R5, not costed) | −0.10 | 0.82 |

- With R5: 0.82 / 1.7 = **0.48 of Skymont**. Target is 0.40–0.44.
- Without R5: 0.92 / 1.7 = **0.54 of Skymont**.
- **Result: 9× does NOT close with full-width AVX-512.** Gap to 0.44 is about 0.06 Skymont-units (about 0.10 mm²), or about 0.17 mm² at 0.40.
- Reach at 4×: 4 / 0.48 ≈ **8.3 SPE per UHP area**. At 3.6×: 3.6 / 0.48 ≈ **7.5**.
- Options left (none costed for performance yet): a smaller private branch predictor (IPC cost, not estimated), a shared wide unit per 4 cores (about 0.02 Skymont saved, contention higher), a smaller L1 (cache-size cut). The coordinator decides.

## Sharing pass, with performance impact (Francis rule: drop anything that seriously hurts performance, not just latency)

Impact estimates below are unsourced and are my estimates only.

| Item | Share scope | Area saved per core (est.) | Est. performance impact | Verdict |
|---|---|---|---|---|
| L0, 24 KB per core (V1) | Removed (see L0 decision) | 0.031 mm² per cluster, 0.0034 per core (SRAM basis, est.) | see L0 decision | **REMOVED, KEPT** (Francis: "idt SPEs even need it") |
| Branch predictor tables | Shared per cluster | 0.005–0.01 mm² | Accuracy loss from aliasing. Est. 1–3% IPC on mixed threads. Also a cross-thread side channel | **DROP** |
| Prefetchers | Shared per cluster | 0.001–0.002 mm² | Throttling cuts coverage. Est. 1–3% on streaming code | **DROP.** Keep private |
| L2 TLB and page walker | Per cluster | 0.002–0.004 mm² | Walks rare. Est. under 0.5% | **KEEP** |
| Microcode ROM | Per cluster | about 0.001 mm² | Est. under 0.1%, rare microcoded ops | **KEEP** |
| FP divider | Inside the shared AVX-512 unit | included in T2 | Divider contention among the three cores. Small, est. under 0.5% | **KEEP**, already in T2 |

Result: the sharing pass keeps about 0.003 mm² per core (negligible). It does not move the 9× result.

## Security note

Shared branch predictor state across threads is a cross-thread side channel. It is dropped on performance grounds here, but it should be recorded as a security reason too.

## L0 decision (Francis, Dec 16: "idt SPEs even need it")

- **KEPT: the SPE core has no L0.** Same as the LPE core (Arctic Wolf, V1 Darkmont). This changes V1: the V1 spec table and pipeline diagram list "L0 24 KB per core". Recorded here as a decided change for the coordinator to carry to Francis, with the V1 wording.
- **Area.** Removing the 24 KB per core L0 saves about 0.031 mm² per cluster (SRAM basis, 1.3× overhead, est.), or 0.0034 mm² per core.
- **Cluster L1i growth (to cover the loss, within the saving).** V1's cluster L1 is 128 KB, shared instruction and data. Growing it by 64 KB costs about 0.009 mm² per cluster (est.). That is less than the 0.031 mm² saved, so the 9× budget holds. Net saving about 0.022 mm² per cluster, or 0.0024 per core.
- **Performance, estimate only.** Instruction fetch now pays L1 hit latency on every fetch instead of the 1-cycle L0. Est. 1–3% on instruction-bound code. Not benchmarked. No loop or uop buffer is added here; that would be a new feature for Francis to decide.
- **9× result.** The net area change is about 0.002 Skymont-units. The closure result does not move: 0.48 of Skymont with R5, 0.54 without. 9× still does not close with full-width AVX-512 (see Revised 9× closure).

## Round 2 proposals (Francis approved on a card, Dec 16 19:29 PH; relayed by coordinator)

Status: **Proposed.** Coordinator to check before merge. Both are cheap in area, which protects the 9× density target.

### V1 check first (so nothing repeats V1)

- **Prefetch.** V1 has no prefetch content on any Eventide page. A grep of `Intel/Eventide` on main finds no mention of "prefetch". The stream and stride prefetcher is new, not a repeat.
- **DSA.** V1 lists the Data Streaming Accelerator only on the six X-series SKU pages: X7-577HX, X7-578HK, X7-579HKX, X9-597HX, X9-598HK, X9-599HKX. The description is "Hardware-accelerated data movement and transformation, offloading memcpy-class operations." The Core Xeon 500 family page does not list DSA. It lists 288+ SPE cores, vPro, Pluton and AFFINITY. No other family page lists DSA: Core Ultra 500, Core i500, Core 500 and Atom 500 do not. The Klangkerne tile page matched the search only inside base64 font data. It makes no DSA claim.
- So DSA is a Core Xeon 500 X-series feature in V1. The proposal below applies to those SKUs only.

### P5. Deeper stream and stride prefetch, per core

- Each SPE core gets a stream and stride prefetcher with a deeper look-ahead, so the core sees its next block coming.
- Scope: **per core, private.** Prefetchers are not shared (see Sharing pass).
- Gain: streaming work (file transfer, bulk parallel work) hits in L1 more often. Nothing in the proposal changes the per-core compute.
- Cost: prefetch traffic from many cores at once loads the cluster L2 and the Kache bandwidth. Mitigation: HWTD telemetry throttles prefetch depth per core when the shared path is busy.
- Area: small (per-core prefetch tables, est. 0.001–0.002 mm² per core, from the sharing estimate; not sourced).
- Precedent: stride and stream prefetchers are standard in shipping x86 cores (general practice; no specific citation in this pass).

### P6. HWTD routes bulk copies to the DSA copy engine

- On Core Xeon 500 X-series SKUs with DSA, HWTD spots bulk copy requests from SPE clusters (memcpy-class) and routes them to the DSA. The copy then runs off the cores.
- Gain: SPE cores keep running compute while the copy engine moves data. Suited to file transfer and parallel bulk work.
- Cost: DSA setup has a fixed overhead, so small copies stay on the cores. The DSA shares the memory path with the SPE clusters, so a large copy can compete with compute traffic. Mitigation: a size threshold, set by HWTD.
- **Fallback on SKUs without DSA** (every family except the X-series Core Xeon 500 SKUs, in V1): bulk copies stay on the SPE cores, as today. Nothing new is added there, so the fallback is no change, not a loss.
- **DECIDED (Francis, Dec 16 20:26 PH, card): DSA on all SKUs.** The DSA is now on every SKU, so P6 bulk-copy routing applies on every SKU. Earlier fallback (copies stay on the SPE cores) is kept only as the behaviour when DSA is idle or busy, not as a missing-engine case. V1 lists DSA on the X-series pages only; the all-SKU decision adds it to the other SKU pages, which need writing in the page pass.
- Area: routing logic in HWTD. Negligible (est.). DSA itself is already in V1 on the six X-series SKUs; this proposal adds no new engine.
- Precedent: Intel DSA is a shipping Xeon accelerator (general public product; not re-checked in this pass).

### Items judged not worth their area at 288 cores (Francis / coordinator, for the record)

- Value prediction, ahead branch prediction and memory renaming. Not proposed.

## V1 check: "4-wide" and "8-wide · 4MB L2" on the same page (Dec 16, flagged by the Sunset Cove thread)

Checked against the V1 page on main, not resolved here.
- The SPE is 4-wide everywhere on the page: the spec table ("4-wide (area-optimized)"), the design text, the pipeline section, and the pipeline diagram ("4-wide pipeline").
- "8-wide · 4MB L2 · no SMT" appears once, in the die-area comparison figure, as the label for the 1× UHP Solar Eclipse core. It describes the UHP, not the SPE.
- So for the SPE there is no conflict. The page does say "8-wide" twice in text, once for the UHP ("the 8 or 10 of the UHP or DP cores") and once in the decode comparison ("4-wide decode vs 8-wide").
- Note for the coordinator: the page's pipeline diagram also says "small L0 acceptable at 4-wide rate". That line is V1 wording, and it is the one place V1 discusses the L0 that Francis has now removed (see L0 decision).
- Decision: flagged for the coordinator. Not resolved in these notes.

## Round 3 proposals (coordinator request, Dec 16 19:50 PH)

Status: **Proposed.** Each checked against V1 first. Coordinator to check before merge.

### V1 check first

- **Shadow-branch recovery:** no V1 content on the Venusmont page. Nothing on any Eventide page covers shadow branches or mispredict repair. The only V1 "shadow" is CET Shadow Stack, which is a different feature.
- **Staggered wake:** V1 Venusmont has per-core gating only ("under 1 ns transition", sub-µW idle). It has no wake stagger. V1 Solar Eclipse has a stagger for V8 HyperBOOST windows (UHP cores). That is V1 content for the UHP, not the SPE, and is not repeated here.
- **Critical-path and ageing monitors:** no V1 content on Venusmont. Ageing monitors to HWTD are already decided for 06E (reliability). Critical-path monitors are a V2 proposal on Solar Eclipse (its P1). This round reuses both for the SPE cluster.

### Reuse sources (V2 proposals on other pages)

- **Arctic Wolf B1** (shadow-branch recovery, Skia-style). Source: Arctic Wolf V2 notes, `darkmont/v2-notes.md` B1. Not yet on v2-docs main. Authors' figure: about 5.7% geomean on front-end-bound apps, in a Golden Cove-like simulation, with a 12.25 KB side buffer. That figure is not for this core and must be re-sized.
- **Solar Eclipse P2** (staggered cluster wake). Source: `solar-eclipse/v2-notes.md` on v2-docs, P2. Cost there: a few cycles of ramp at burst start.
- **Solar Eclipse P1** (critical-path monitors with adaptive clock stretch). Source: same file, P1. Replica path area not sized.

### P7. REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Shadow-branch recovery in the SPE decode path (reuses Arctic Wolf B1)

- The SPE has no L0 (decided), so every fetch goes through the 4-wide decode path. Shadow-branch recovery targets front-end-bound code, which is where the SPE is most exposed after the L0 removal.
- Gain: the Skia authors report about 5.7% on front-end-bound apps, on a larger core. For the SPE this is an estimate and needs a simulation before any figure goes on a page.
- Area: a 12.25 KB side buffer, scaled to the SPE. At the SRAM basis used in the notes (0.0135 µm² per bit, 1.3× overhead) that is about 0.0018 mm² per core, about 2% of the 0.088 mm² logic budget. Estimate.
- Cost: extra decode energy. Estimate needed.

### P8. REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Staggered wake across each cluster (reuses Solar Eclipse P2)

- The nine cores of a cluster enable in stages at wake, and clusters enable in stages across the package, so 288 cores do not step their current at once.
- Gain: caps the package-wide current step. Protects the decap budget (the Solar Eclipse P2 numbers apply per cluster).
- Cost: a few tens of nanoseconds of ramp per wake, which is small against V1's sub-nanosecond gate transition. Burst start on a fully idle package waits for the last stage. Estimate.
- Area: none beyond the wake sequencer (HWTD).

### P9. REJECTED (Dec 18: Kept only by a thread or the coordinator, not by Francis; V1 restored). Critical-path and ageing monitors to HWTD (reuses Solar P1 and the 06E ageing rule)

- One replica critical path per 9-core cluster, plus one ageing monitor per cluster, both reporting to HWTD.
- Gain: the clock or voltage margin is set from measured slack, and aged clusters are seen early. Both are zero runtime performance cost, consistent with the reliability rule.
- Area: one replica path and one ageing monitor per cluster (32 clusters per X9 package, derived). Replica area not sized. Coordinator counts it as negligible, like the telemetry block.
- Cost: none to performance. Sensing cost is shared HWTD telemetry (Francis, Dec 16).

### Effect on the open density options

- **Smaller private branch predictor** (open option in the 9× table): P7 adds a side buffer to the decode path. It works against that option, since it adds about 0.002 mm² per core.
- **Shared wide unit per 4 cores** and **smaller L1** (other open options): not affected by P7–P9.
- **9× result:** the three additions together add about 0.002 mm² per core. That moves the gap at 4× by under 0.01 of a Skymont-class core. The result stays as in Revised 9× closure: not closed on full-width AVX-512.
- P8 and P9 do not change any area number in the 9× table beyond the negligible sensing terms.

## CORRECTION: the 9× closure table was mis-sized (Dec 16 21:00 PH)

The "Revised 9× closure" table and the "L2 on the 06E base die" saving were wrong. Two scales were mixed: the per-core Skymont-class frame (1.7 mm²) and the UHP frame (0.84 mm² per cluster). The SRAM numbers belong to the UHP frame.

- **L2 on the base die (T3).** The cluster L2 is 2 MB for 9 cores, about 0.22 MB per core. At 0.0105 µm² per bit with 1.3× overhead (06E signature cell), that is about **0.03 mm² per core**, not 0.35. The "−0.35 per core" figure in the table is wrong. It overstated the saving about tenfold.
- **L1 on the base die (R5).** The cluster L1 is 128 KB, growing to about 192 KB without the L0. That is about 0.003 mm² per core. The "−0.10 per core" guess was wrong by about 30×. Without R5 nothing else in the table changes.
- **Effect.** Re-running the Skymont-frame stack with the corrected T3 and no R5, the design sits at about **0.73 of a Skymont-class core**, not 0.48–0.54. The target is 0.40–0.44 (at 3.6–4×). Reach is about **5.5 SPE per UHP area at 4×, about 4.9 at 3.6×**, not 8.3 or 7.5.
- **What this means.** The 9× closure depends on the two unsourced big levers in the table: the narrow 4-wide core (−0.50) and the private AVX-512 unit (+0.20, shared to 0.07 per core). Neither is sourced for an SPE. **9× is not closed by the options listed so far.** The earlier "closes at 4×" statements came from the wrong L2 and L1 numbers and should be disregarded.

## Option sizing, corrected (Skymont-class frame, per SPE core)

| Option | Area saved per core (est.) | Performance cost (est.) | Verdict |
|---|---|---|---|
| **B. One 512-bit AVX unit per 4 cores** (instead of 3) | 0.017 mm² (0.20/3 − 0.20/4) | Per-cluster vector throughput falls 25% (3 units per 9 cores becomes 2.25). Serious for vector-saturated parallel work (V1: AI preprocessing, VNNI2). Also 9 cores do not divide into groups of 4 | **Reject as a lead.** It breaks the Francis rule for vector-heavy workloads |
| **A. Half-size private branch predictor** | about 0.003–0.005 | IPC down about 1–2% on branchy code (unsourced) | **Candidate.** Not serious, but needs a simulation |
| **C. Cluster L1 on 06E signature cells** (0.0105 µm²/bit, 0.45 V rail) instead of assist cells (0.0135) | about 0.001 | L1 access on a slower rail, latency unsourced | **Not worth it.** Area gain is tiny; latency risk |
| Shadow-branch recovery (P7, proposed) | −0.002 (cost) | front-end gain (Skia, est.) | Works against the density goal |
| APX register file (PR 407) | −0.002 (cost) | fewer spills (not sized) | Small cost |

So B, the coordinator's lead, costs the most performance and saves the least area. The least-costly area sources are A (small) and any change to the two big levers.

## Plan (for the coordinator, not decided)

1. Get sourced absolute areas for Lion Cove, Skymont and a 4-wide narrow core, with and without L2. The narrow core and the AVX unit size drive this result.
2. Size the SPE private AVX-512 unit from the Skymont and Zen 4 datapaths. The +0.20 is the largest unsourced number.
3. Decide with Francis between: (i) accept about 5–6 SPE per UHP area (the honest result on current numbers), (ii) find a larger area cut in the core itself (narrower front end, smaller ROB and ports), (iii) a 9× claim restated on a different basis. Option B is not a route to 9× without the vector throughput cost above.

## DECISION (Francis, card, Dec 16 20:54 PH): keep 288 SPE cores on X9; drop the 9× wording

- Keep 288 SPE cores on X9 (4 compute tiles). The 9× ratio is no longer the constraint.
- No per-core trims. Options A, B and C are cancelled.
- The density ratio in V2 becomes the achieved figure, and the 9× wording is dropped from every V2 page.
- APX on every core (see the APX section; PR 407).

### Extra area this decision implies (CORRECTED, see the CORRECTION section above)

- The coordinator's note used an SPE area growth of about 8% and a ratio of about 8.3×. **Both rest on the mis-sized table that this section corrects.** With the corrected numbers, the SPE core is about 0.73 of a Skymont-class core, against a 9× target of 0.44.
- Keeping 288 cores at that size means the SPE area grows by about **0.73 / 0.44 ≈ 1.66, roughly +66%**, not +8%. Ratio at 4×: about 5.5 SPE per UHP area, and about 4.9 at 3.6×.
- **Compute-tile area.** The X9 floorplan (04A README, section 5) gives a compute tile of 43 mm² per tile, four tiles. The SPE share of that 43 mm² is not sized in these notes. The 66% growth applies to the SPE share, so the compute-tile increase depends on how much of the 43 mm² is SPE. Needs the floorplan model (`fp.py`) to size it.
- The +8% in the coordinator's note should be re-checked against the corrected table before it goes to Francis.

## Sized levers from sourced anchors (coordinator request, Dec 16 21:00 PH). All ratios are estimates.

### Anchors (sourced, with their limits)
- **Skymont vs Lion Cove, excluding L2:** Skymont about 33.2% of Lion Cove. Reader estimate on Tom's Hardware (Lunar Lake die annotation thread). Not an official figure. Implies about 3.0× core-only.
- **Gracemont vs Golden Cove, excluding L2:** 1.59 mm² vs 5.37 mm², about 29.6%. Reader figures from the same thread. Implies about 3.4×. Gracemont decode width is not 4-wide in the way the coordinator described; verify before citing its decode width.
- **Skymont vs Lion Cove, including L2:** four Skymont cores with their L2 are "just a little larger than" one Lion Cove (Tom's Hardware die annotation). Implies about 3.6–4×.
- **Zen 4 and Zen 5 FPU or AVX-512 unit area:** no sourced unit-level area found in this pass (search returned no die-shot figure). The 512-bit unit size stays an assumption (about 0.2 mm² in Skymont-class units, earlier notes).

### Lever 1: narrow 4-wide core
- Assumed SPE core, excluding L2 and AVX-512, at 0.7–1.0× a Skymont-class core. Basis: narrower decode and smaller ROB and ports. Unsourced.

### Lever 2: private full-width AVX-512
- Assumed +12% to +25% on top of a Skymont-class core. Unsourced.

### Results (4× frame, including L2, i.e. Skymont-class core = 4.0 SPE per UHP)
- Core with lever 1 at 0.7×, lever 2 at +12%: 0.78 of Skymont-class → **5.1 SPE per UHP** (high end).
- Core at 1.0×, lever 2 at +25%: 1.25 → **3.2 SPE per UHP** (low end).
- **Range: about 3.2 to 5.1 SPE per UHP at 4×.** The earlier 5.5 figure sits inside this range.
- The smaller SPE L2 (0.22 MB/core against Skymont's 1 MB) is not counted. It would raise the range. Its size is not sourced.

### Area growth for 288 cores
- Growth versus a 9× design = 9 ÷ (SPE per UHP).
- At 5.1: **about +76%** SPE area.
- At 3.2: **about +180%**.
- At the coordinator's 8.3: +8%. That figure is not supported by any range above.

### Reading against 9×
- 9× needs an SPE about 1/9 of a Lion-class core, core-only. The smallest sourced Intel core here (Gracemont, about 0.30 of Golden Cove core-only) is about three times that. Unless lever 1 is far below 0.7×, 9× is not reachable with a 4-wide core that keeps full AVX-512.

### Still open
- Sourced absolute Lion, Golden Cove, Skymont and Gracemont areas (with and without L2) from an official or die-shot source.
- A sourced 512-bit unit area.
- Decode widths of Gracemont and Skymont, to check the "4-wide" comparison.

## Slot-level check: one 3×3 SPE cluster vs one UHP slot (Francis's reason for 9×: a clean one-big-core-equals-nine layout)

Basis (estimates, same SRAM basis as before: 06E signature cell 0.0105 µm²/bit, assist cell 0.0135, 1.3× overhead):
- UHP core, excluding L2: **0.84 mm²** (overnight research figure; not verified as excluding L2).
- UHP private L2, 4 MB: about **0.46 mm²** (4 MB × 0.115 mm² per MB).
- **UHP slot = 1.30 mm²** (core + private L2).
- Cluster shared L2, 2 MB: about **0.23 mm²**. Cluster L1 (192 KB) and L0-less front-end storage: about **0.03 mm²**.
- SPE core, excluding L2: 0.78× to 1.25× a Skymont-class core, which is about **0.22 to 0.35 mm²** (Skymont-class core ≈ 0.84 × 0.332 = 0.28 mm², the reader figure).
- **Cluster slot = 9 × (0.22 to 0.35) + 0.26 = 2.2 to 3.4 mm².**

Results:
- **Slot ratio:** one 9-core cluster is **1.7 to 2.6 UHP slots**. It does not fit one UHP slot.
- Equivalent: a UHP slot holds **3.4 to 5.3 SPE cores** at slot level. This matches the core-level range (3.2 to 5.1 at 4×).
- **Fit test:** a 9-core cluster fits one UHP slot (1.30 mm²) only if each SPE core, excluding L2, is **≤ 0.12 mm²**. That is about **0.42× a Skymont-class core**. The current lever estimates are 0.78× to 1.25×.

Summary for the card: a clean one-big-core-equals-nine layout needs an SPE core about 0.42× a Skymont-class core. Every estimate here is 0.78× or larger.

## Slot-level 9× (Francis prefers "9 small = 1 big"): cheapest trims sized

Target: cluster slot ≤ UHP slot (1.30 mm²). Cluster slot is currently 2.2 to 3.4 mm². Shortfall is 0.9 to 2.1 mm² per cluster.

Trims (per cluster, estimates):
- **B. One 512-bit AVX unit per 4 cores** (instead of 3). Saves about 0.15 mm² per cluster (0.75 units × 0.20 mm²). **Vector throughput per cluster falls 25%.** Serious for vector-heavy parallel work (V1: AI preprocessing, VNNI2). Breaks the performance rule.
- **C. Cluster L1 on 06E signature cells** (192 KB, 0.0135 → 0.0105 µm²/bit). Saves about 0.006 mm² per cluster. Negligible.
- **A. Half-size private predictor.** Saves about 0.003–0.005 mm² per core, about 0.03–0.05 mm² per cluster. IPC down about 1–2%.
- **Shared L2 and base-die placement:** already counted.
- **APX register file** (PR 407): adds about 0.002 mm² per core, about 0.02 mm² per cluster.

Best case, all trims applied: cluster slot about **2.0 to 3.2 mm²**, still 1.5–2.5× the UHP slot. **9× at slot level does not close with the cheapest trims.** The only close is a per-core SPE of about 0.12 mm² (about 0.42× Skymont-class), which none of the levers reach.

Options for the card (no performance numbers were sized beyond the above):
1. Keep 9 small = 1 big at slot level by making the cluster 1.5–2.5 UHP slots and calling it a 2-slot cluster (not clean).
2. Accept the 9× wording only at core level (dropped per the 288-core decision).
3. Shrink the SPE core far below Skymont-class (about 0.42×), which needs a new core design, not a trim.

## Node basis and stacked footprint (coordinator checks, Dec 16 21:00 PH)

### (1) Node basis: consistent, no mismatch
- V1 Venusmont page: "Process node Intel 04A". V1 Solar Eclipse (UHP): Intel 04A. Both cores are on 04A.
- The 0.84 mm² UHP figure and the SPE estimates are both **04A logic** basis.
- L2 placement is on the 06E base die in our design (T3). For the slot check, both UHP and SPE are shown with L2 under the stack, so the comparison is like-for-like.
- The 04A SRAM cell is not in the node docs, so no SRAM is sized on 04A. The SPE cluster is therefore not on 06E logic at all.

### (2) Stacked footprint: two 04A logic tiers
- Basis: the E1080 die (GX1) is two 04A logic tiers on a 06E base with a 512 MB L3 die (Elementalist die-plan, v2-docs). The E1080 stack is in V2 notes; V1 keeps the E1080 as a tile on 04A.
- Split: tier 1 holds the nine cores and their L1. Tier 2 holds the AVX-512 units and cluster logic. L2 sits on the 06E base under the stack.
- Footprint = half the logic per tier, plus 10% keep-out for hybrid-bond and vias (estimate).

### Results (footprint in UHP slots; UHP slot = 0.84 mm² of 04A logic, L2 under the stack)

| Layout | Cluster footprint | Slots |
|---|---|---|
| One 04A tier (cluster logic 2.0–3.2 mm²) | 2.0–3.2 mm² | **2.4–3.8** |
| Two 04A tiers (each 1.1–1.8 mm² with keep-out) | 1.1–1.8 mm² | **1.3–2.1** |

- **9 small = 1 big at footprint level needs an SPE core of about 0.17 mm²** (two tiers), or 0.12 mm² on one tier. That is about 0.6× and 0.42× a Skymont-class core.
- The current estimates (0.78× to 1.25×) still give 1.3 to 2.1 slots on two tiers.

### Costs not yet sized
- Two stacked logic tiers at this density: the 04A STACKING note makes inter-tier cooling a condition. Heat is the likely limit before area is.
- Hybrid-bond pitch and yield for 288 cores' worth of vias. Not sized.
- Clock and power delivery across tiers. Not sized.

### Summary for the card
- Two 04A tiers bring the cluster to 1.3–2.1 UHP slots, not 1.0. Footprint-level 9× needs an SPE core of about 0.6× Skymont-class (two tiers), with heat and bonding not yet sized.

## DECIDED: 3×3 grid in one UHP slot, 3-tier vertical split (Francis card, relayed by coordinator, Dec 16 21:00 PH)

Francis: "stack whatever is needed under each core ... All I care is that the cores show up as a 3×3 grid in renders." Recorded as DECIDED, with the 288-core count (Dec 16 20:54 PH card), full-width AVX-512 (per core, V1 restored after T2 was rejected on Dec 18), and the cooling condition below.

### Split (per SPE core, vertical), order updated Dec 16 21:14 PH
Order top to bottom, per the coordinator relay (Francis was told: "integer logic on top, AVX-512 below, caches in the base"):
- Top logic tier (04A, next to the lid and spreader): integer core and front end (always busy).
- Middle logic tier (04A): AVX-512 units + load/store (bursty, power-gated when idle).
- Bottom logic tier (04A): not named in the relay. Assumed to hold decode and scheduler/ROB, for the three-tier count. Flagged for coordinator check.
- Base (06E): L1 instruction and data arrays, and the 2 MB cluster L2.

The order replaces the earlier tier 1 front-end / tier 2 integer / tier 3 AVX ordering (the bottom tier now runs the cooler logic).

The top view stays a 3×3 grid. Nothing in this split changes the core count or the full-width AVX-512 decision.

### Sizing (coordinator estimates, ratios only)
Basis: UHP core = 1 big-core unit = 0.84 mm² (04A, Solar Eclipse). Both cores are on 04A, so the ratio is node-consistent. The 0.31 ratio is Gracemont vs Golden Cove on Intel 7 and is applied here as a ratio only, which is an assumption.

| Quantity | Estimate | mm² (04A, from 0.84) |
|---|---|---|
| SPE full core, 0.31 × UHP core | 0.31× | ≈0.26 |
| 3-tier top footprint per core | 0.13–0.15× | ≈0.11–0.13 |
| 9 cores (3×3 top footprint) | 1.2–1.35× | ≈1.0–1.15 |
| UHP slot (core + 0.46 mm² L2) | 1.55× | 1.30 |

Fit: 9 cores take about 1.0–1.15 mm² of the 1.30 mm² slot, leaving about 0.15–0.30 mm² (≈12–23%) for cluster logic. Caveats:
- The 0.84 mm² UHP core and the 0.46 mm² L2 are overnight-research figures, not confirmed as excluding L2 on the same basis.
- The 0.31 ratio is Intel 7 Gracemont vs Golden Cove, applied to a 04A SPE. Gracemont is probably smaller than an SPE, so 0.31 is likely a floor.
- An earlier two-tier target of ≈0.17 mm² per core (see "Node basis and stacked footprint") is superseded by this 3-tier split.

### Condition: cooling
Stacked logic tiers (tiers 1–3) must be cooled between and across tiers. SPE cores run at low clocks, so this is a condition for the layout, not yet sized. Heat, not area, is the likely limit (see the 04A STACKING note).

### Not sized
Hybrid-bond pitch and via count for 288 cores, clock and power delivery across three tiers, and the 06E base cache layout.

## Francis's Q1 pick: keep the 3-tier stack, size the heat path (coordinator relay, Dec 16 21:13 PH)

Francis picked option (a): keep the 3-tier stack, add a heat path through the base plus a top-tier spreader, building on 04A's microfluidic stack cooling. Recorded as his **current** decision, open to change (not locked).

### Inputs (from v2-docs, 04A)
- X9 CPU block: 119 W on 43 mm² = 2.8 W/mm² single tier (04A STACKING.md §3).
- Two active logic tiers double W/mm² in a footprint; the lower tier cannot reach the lid (same section).
- Bonded diamond spreader: 3× Si (450 W/m·K) is the grounded lead route, 850 W/m·K stays S (04A RULINGS-AND-SPREADER.md).
- Microfluidic cooling inside the logic tiers is listed in the 04A README thermal row; its numbers are not in the node docs and are not used here.

### Sizing (coordinator estimates, derived; not measured)
| Quantity | Estimate |
|---|---|
| Power density, 3 logic tiers in one footprint | 3 × 2.8 ≈ 8.4 W/mm² |
| Per 3×3 cluster top footprint (1.0–1.15 mm², from PR 410) | ≈8–10 W per cluster |
| Per SPE core (÷9) | ≈0.9–1.1 W (derived from the 04A density, not a per-core power figure) |
| Flux through the stack | q ≈ 8.4 × 10⁶ W/m² |
| Temperature drop per 1 µm of dielectric bond (k ≈ 1.4 W/m·K) | q·t/k ≈ 6 K |
| Temperature drop through a 100 µm diamond spreader at 450 W/m·K | ≈1.9 K |
| Same spreader at 850 W/m·K (S) | ≈1.0 K |

Read-out: the spreader and the bond layers are small next to the lid and cooler, so the binding term is the lid-to-coolant resistance, which is not in the node docs and is not sized here. Heat, not area, remains the limit (STACKING.md rule R5: total W/mm² capped by the heat path to the lid).

### Heat path, as proposed
1. Top-tier diamond spreader (bonded, 3× Si route) on the top logic tier (integer core and front end), to the lid.
2. Thermal vias through the 06E base to a base-side spreader for the cache, which runs cooler.
3. Microfluidic option inside the logic tiers, per the 04A STACKING note, if the lid path alone is short.
4. Put the cooler, low-density tiers (cache, load/store SRAM-side) under the hot logic (STACKING.md §3).

### Tier order (decided Dec 16 21:14 PH, coordinator relay, open to change)
The always-busy integer core and front end sit on the top tier, next to the lid and spreader. AVX-512 sits in the middle, bursty and power-gated when idle. Caches sit in the 06E base. The bottom logic tier is the cooler one by the STACKING rule, and it still needs a check: the relay does not name its content, so the bottom tier is assumed to hold decode and scheduler/ROB.

### Still not sized
Lid-to-coolant resistance, thermal-boundary resistance at the bond (the 850 S case), per-core power on SPE (the 0.9–1.1 W above is derived), and clock headroom at the stack.

## Heat path, revised (coordinator check, Dec 16 21:15 PH)

Corrections to the Dec 16 21:13 PH heat-path sizing:
- **Power is a scenario, not a pick.** V1 gives no per-SPE watt figure. Its wording: "Idle cores draw sub-µW. 288-core population remains viable at mobile TDP through selective activation." Flux = P_core ÷ per-core top area (0.11–0.13 mm²). Both scenarios are kept:
  - P_core 0.3 W → ≈2.5 W/mm².
  - P_core 1.0 W → ≈8.3 W/mm².
  AVX-512 is power-gated most of the time, so the middle tier is not at full density on average. The worst case is still all cores active.
- **Bonds.** Hybrid-bond oxide is about 0.2–0.5 µm, not 1 µm. Cu bond pads and dummy thermal pads raise effective k (value not sourced; 5 W/m·K used as a placeholder). Per interface at 0.5 µm oxide (k 1.4): ≈0.36 K per W/mm²; with the pad-raised k: ≈0.1 K per W/mm².
- **Spreader** (100 µm, 450 W/m·K): ≈0.22 K per W/mm².

Lid-to-coolant budget (Tj 105 °C, coolant 35 °C, both assumptions):

| Scenario | Flux | Bonds (2 interfaces) | Spreader | Required R″ (lid-to-coolant, per footprint) |
|---|---|---|---|---|
| P_core 0.3 W | ≈2.5 W/mm² | ≈0.5–1.8 K | ≈0.6 K | ≈26 K·mm²/W (0.26 K·cm²/W) |
| P_core 1.0 W | ≈8.3 W/mm² | ≈1.6–6 K | ≈1.8 K | ≈7.8 K·mm²/W (0.078 K·cm²/W) |

Reference for embedded microfluidics: van Erp, R., Soleimanzadeh, R., Nela, L. et al., "Co-designing electronics with microfluidics for more sustainable cooling", *Nature* 585, 211–216 (2020), https://doi.org/10.1038/s41586-020-2666-1.
- Abstract: "heat fluxes exceeding 1.7 kilowatts per square centimetre can be extracted" (checked, abstract text).
- Temperature rise: "a maximum surface temperature rise of 60 K" is in the Extended Data Fig. 6 caption, not the abstract (checked).
- Implied: 60 K ÷ 1.7 kW/cm² ≈ 0.035 K·cm²/W. The paper's rise is a maximum surface value, so it is a reference point, not a like-for-like match to the lid-to-coolant budget above.

Read-out: at ≈0.035 K·cm²/W demonstrated (cited), the 1.0 W case (0.078 K·cm²/W required) closes with margin. The 0.3 W case closes easily. Microfluidic cooling inside the logic tiers is therefore a sufficient option, not only a fallback. Still not sized: the lid-to-coolant path itself, the bond thermal-boundary resistance, and the coolant temperature.

## PROPOSED: extremes of the SPE niche (Francis, Dec 17 12:20 PH; coordinator relay)

Status update (Dec 17 18:54 UTC): items A1–A4, B1–B3, B5, C1, D1, E1 are KEPT on Francis's card. B4 (core fusion) stays PROPOSED and is being carded. Francis's caveat: consequential or massive items still go to him on cards. Items with unsized area or energy cost (A3, A4, B3, B5, C1) are flagged for that check.

Francis: push each core architecture to fill its niche completely, "new and old, where appropriate". Nothing here is decided. Each item is PROPOSED, open to coordinator checks and Francis's picks. No page plans.

Re-read first: V1 SPE page feature titles are "Fine Power Gating", "Full-Width AVX-512", "9-SPE Cluster L2", "TD Class 3 Dispatch". Badges include "AVX-512 + VNNI2 Full Width" and "4-Wide Decode · Area-Optimized". The ISA pills show CET present and AMX absent. Not re-proposed: APX, AVX10.2, DSA, HWTD, Kache, the 3-tier stack, the heat path, P5–P9, the 288-core count, and the no-L0 decision.

Cost note on every item: Francis's rule is no serious performance cost (contention, bandwidth, IPC, predictor accuracy). Items marked **cost** need Francis's call. None is sized.

### A. Efficiency (the niche is perf per watt at scale)
- **A1. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Drowsy L1 on the 06E base.** Low-voltage state-retaining SRAM for idle lines, woken on access. Old: Flautner et al., "Drowsy Caches", ISCA 2002. Cost: a wake penalty on drowsy hits.
- **A2. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Operand-width value gating in the integer ALUs.** Narrow-width operands gate the upper datapath. Old: Brooks & Martonosi, HPCA 1999. No performance cost.
- **A3. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Micro-op cache with decode power-gating.** Hot loops bypass the 4-wide decoder, which gates when hit. Lineage: Pentium 4 trace cache and later Intel uop caches. Cost: uop-cache area (not sized).
- **A4. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] State-retention flops on the cluster power islands.** Retained context lets an island wake cheaply. Distinct from Solar P2 (wake ramp). Cost: retention flop area.

### B. Performance and IPC (the niche is one thread fast enough, narrowly)
- **B1. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Macro-op fusion.** cmp/test + jcc and load-op pairs fuse at decode. Old: Core 2 lineage. No perf cost; decode logic only.
- **B2. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Zero-idiom and move elimination at rename.** Old. No perf cost; rename port logic.
- **B3. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Memory renaming with a store-to-load forwarding predictor.** Old: Moshovos et al., 1997; Tyson & Austin, 1997. Cost: predictor tables. Predictors were dropped from sharing for side-channel reasons, so these stay private per core.
- **B4. Core fusion for single-thread bursts. DECLINED (Francis card, "Let two Venusmont cores fuse into one for single-thread bursts?", Dec 17 19:26 UTC, answer "Skip it"; card note: "Single threads go to bigger cores.").** Not pursued. Two adjacent SPE cores would act as one 2-wide core when HWTD asks for it. Lineage: Ipek et al., "Core Fusion", ASPLOS 2007. Cost: cross-core wiring, fused-mode latency, and merged predictors (a side-channel question).
- **B5. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Runahead on stalled SPE lanes.** Runs only during memory stalls, so hits are unaffected. Lineage: Mutlu et al., HPCA 2003. Cost: checkpoint state and energy during runahead.

### C. Multithreading (the niche is scale across the 288 cores)
- **C1. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Cluster hardware task queue and work-stealing unit.** Scales the scheduling principle to the cluster without a software scheduler. Lineage: Carbon (Kumar et al., ISCA 2007). Cost: queue area; HWTD interaction to define.
- **C2. Barrel-interleaved cluster mode. DECLINED (Francis, Dec 17 12:24 PH).** Francis's SMT rule: only the DP core gets SMT, because DP has the specific technology that removes SMT's disadvantages. The other cores do not SMT, as in Arrow Lake and Nova Lake. A barrel-interleaved mode puts multiple threads on one core, so it falls under the same rule and is not proposed for SPE. A 9-core cluster can switch to interleaved threads per core for throughput-class work. Lineage: Tera MTA; Sun Niagara. Cost: single-thread IPC drops in this mode, so it is a mode, not a default.
- **C3. Cluster-local transactional memory. CURRENT PICK (Francis card, "Add transactional memory inside each Venusmont SPE cluster?", Dec 17 12:27 PH; open to change).** Transactional memory scoped to each 9-core cluster and its shared 2 MB L2. Transactions do not cross clusters. Note: Intel removed TSX, so this is a re-proposal of a removed feature; the scope limit is what keeps it inside the no-serious-performance-cost rule (conflicts stay inside one cluster). Cost: removed-feature precedent, conflict behaviour not sized.

### D. Inventive (new)
- **D1. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] Idle AVX lanes as scalar integer pipes.** When the full-width AVX-512 unit is power-gated, its lanes take scalar integer work. Uses silicon that the power-gating rule already sleeps. Cost: wiring and mux power when the lanes are borrowed.

### E. ISA (V1 check needed)
- **E1. [KEPT: Francis card "Mark every listed core technology as approved in the notes?" → "Yes, approve all", Dec 17 18:54 UTC] VAES and GFNI on the full-width AVX-512 units.** Crypto and bit-matrix throughput at no extra datapath, if the units are full width. V1 lists only "AVX-512 + VNNI2 Full Width", so this is an addition to V1. No perf cost.
- **E2. AMX. CLOSED (Francis card, "Keep AMX out of the Venusmont SPE cores?", Dec 17 12:27 PH).** No AMX on SPE. V1 stands: the SPE page marks AMX absent.

### Coordinator checks
1. Confirm no item re-proposes a V1 or decided item (see the not-re-proposed list above).
2. Francis picks: items with a cost (A3, A4, B3, B4, B5, C2, C3, D1) need his call under the performance rule.
3. Sizing: none sized. Start with the zero-cost items (A2, B1, B2, E1) if he wants a first list.

## PROPOSED: Swarm, speculative task execution across the cores (Francis, Dec 17 20:00 UTC; coordinator working spec)

Francis's words (Dec 17 20:00 UTC): Swarm "seems good as well with enough polish and battle hardening." Conditional, so this is recorded as **PROPOSED**, not Kept. Francis also said that Blink "sounds good if polished", and that Sprint Reservoir and Hush Loops are worth adding. Those are not recorded here.

Working spec (coordinator's draft, not Francis's words; polish in progress):
- Ordered tasks run speculatively across all 288 cores (precedent: MIT Swarm, Jeffrey et al. 2015).
- Extends the kept cluster-local transactional memory (C3) and the kept cluster task queue (C1).
- Cross-cluster conflicts are tracked with address signatures at the L3 directory. This is a change to the L3 directory, which is not sized.
- The oldest task never aborts, which guarantees forward progress.
- Speculative cache fills stay invisible until commit, an InvisiSpec-style side-channel guard.

Cost, not sized: directory signature storage, abort and re-execution energy, and the effect of speculation on shared bandwidth. Under Francis's rule for consequential items (he wants cards on those), this needs his card before it is Kept.

Note on V8 HyperBOOST: Francis wrote that "forecast threads are ass" and that V8 HyperBOOST is an inferior version of the same idea, which flickers threads to 10 GHz. Recorded as his comparison, not as a proposal.

## PROPOSED: Swarm polish loop, sizing at 288 cores (coordinator order, Dec 17 20:39 UTC)

Status: PROPOSED (signature, favoured by Francis, polish in progress). Docs only. Nothing here is decided.

### Sourced anchors
- Swarm (Jeffrey et al., MICRO 2015), Table 3 as read by the reviewer tool: 2048-bit 8-way Bloom filters with H3 hashes; 64 cores in 16 tiles (4 cores per tile); 64 task-queue entries and 16 commit-queue entries per core. The paper gives no false-positive rate, and says only that the default filters are within 10% of perfect conflict detection. Source: https://www.eecg.utoronto.ca/~mcj/papers/2015.swarm.micro.pdf
- Fractal (Subramanian et al., ISCA 2017): 2 Kbit 8-way Bloom filters, H3, 256 cores. Abort rule: an abort removes only the task's descendants and data-dependent tasks, recursively within the domain. Source: https://www.eecg.utoronto.ca/~mcj/papers/2017.fractal.isca.pdf
- Spatial hints (Jeffrey et al., MICRO 2016): cited for the hint mechanism; the signature sizes were not read in this pass.
- Bloom false-positive formula: the partitioned 8-way form (1 − e^(−n/(m/k)))^k equals the coordinator's (1 − e^(−kn/m))^k when m = 2048 and k = 8. They are the same number.

### Signature bits per task
- Read and write signature per task: 2048 bits each, 8 ways of 256 bits, one bit per way. That is 4096 bits per task, or 512 bytes.
- In flight: 288 cores × 16 commit-queue entries = 4,608 entries chip-wide (about 64 per 4-core tile; 72 tiles at 4 cores per tile). Each entry holds two filters, so 9,216 filters at 2 Kbit: about 2.3 MB of signature SRAM chip-wide (estimate).

### False-positive rate at real in-flight counts
n = addresses inserted per filter (not sourced; swept). Per-filter p, and per-check probability that a check hits at least one of the 64 entries of a tile:

| n | per-filter p (2048-bit) | per-check over 64 entries |
|---|---|---|
| 16 | 1.8 × 10⁻¹⁰ | 1.2 × 10⁻⁸ |
| 32 | 3.6 × 10⁻⁸ | 2.3 × 10⁻⁶ |
| 64 | 5.7 × 10⁻⁶ | 3.7 × 10⁻⁴ |

Spurious conflicts chip-wide, assuming one memory access per 10 cycles at 1.8 GHz base per core (assumption, not sourced): about 600 per second at n = 16, and about 120,000 per second at n = 32.

### What fits, and the fallback
- At n ≤ 16, 2048-bit filters hold. At n = 32 they do not: each spurious conflict is an abort and cascade.
- At n = 32, the per-check target of 10⁻⁷ needs m ≈ 3,328 bits, so 4096-bit filters with the same 8 ways (per-check 1.2 × 10⁻⁸). That doubles signature SRAM to about 4.6 MB chip-wide.
- At n = 64, 8192-bit filters are needed for 2 × 10⁻⁸. That is a large SRAM cost, so the hierarchy below is the preferred route.
- Hierarchical fallback (as the coordinator asked): per-tile signatures with a hub summary at the L3 directory. A check goes to the tile first and to the hub only on a tile hit, so the hub filter sees one summary per tile, not per task.

### Abort energy
Not sized. No sourced per-abort energy figure was found in this pass. Form for the estimate: abort energy per event ≈ (wasted task cycles + cascaded descendant cycles) × per-cycle SPE energy + the L3 signature check. The cascade is bounded by Fractal's domains. Fractal's nested domains (ISCA 2017) limit an abort to the domain, not the chip. This is a fold-in, not yet a number.

### Follow-ups folded in (PROPOSED)
- Spatial hints (MICRO 2016): route each task to the tile that holds its data. This reduces cross-tile signature checks.
- Fractal nested domains (ISCA 2017): an abort stays inside its domain.
- Hierarchical commit/GVT tree across the hub: tile-level commit, one hub summary.

### Open for the coordinator
1. n (addresses per task) is the number that decides 2048 vs 4096 vs hierarchical. Please provide a value or a measured range.
2. Abort energy needs a per-abort energy source.
3. Consequential items go to Francis on a card (his 19:26 UTC rule), including the L3 change.

## PROPOSED: Swarm sizing, revised (coordinator order, Dec 17 20:41 UTC)

Footprint assumption (not sourced; the per-task footprints in the Swarm papers were not read in this pass): **32 read lines and 16 write lines per task.** In-flight count: 288 cores × 64 tasks = **18,432 tasks chip-wide**, or 256 per tile (4 cores × 64), 72 tiles.

### Per-filter size, Bloom formulas
m = −n·ln p / (ln 2)², k = (m/n)·ln 2.

| Filter | n | m for p ≤ 1% | k |
|---|---|---|
| read | 32 | 307 bits | 6.6 (use 7) |
| write | 16 | 153 bits | 6.6 (use 7) |

### The 1% target fails at the real in-flight count
A check tests an address against every in-flight filter in its scope. The probability that a check hits at least one spurious filter is 1 − (1 − p)^N:

| Filter sizing (p ≤ 1% each) | per-check, tile (N = 256) | per-check, chip (N = 18,432) |
|---|---|---|
| 1% per filter | 0.92 | 1.00 |

So a per-filter target of 1% is far too loose. The same sizes must hold a per-check target. For per-check ≤ 10⁻³:

| Scope | Per-filter p | Read filter | Write filter |
|---|---|---|---|
| Tile (N = 256), hierarchical | 3.9 × 10⁻⁶ | 829 bits (k = 18) | 415 bits (k = 18) |
| Chip (N = 18,432), flat | 5.4 × 10⁻⁸ | 1,114 bits (k = 24) | 557 bits (k = 24) |

Bytes per task, tile-scoped: about 104 B read and 52 B write, so about 156 B per task (the bits are per task; the tile scope needs the per-tile check, not a bigger chip-wide array). Flat chip-scoped: about 209 B per task. For 18,432 tasks, the tile-scoped design needs about 2.9 MB of signature SRAM and the flat design about 3.8 MB (estimates).

### Hierarchy (the fallback, now the preferred route)
- Per-tile filters checked first (256 tasks per tile).
- A hub summary, one entry per tile, is checked only when the tile filter hits. Its size is not sized here: a union of 256 filters saturates, so the hub needs its own design. This is open.
- Result: the tile scope needs the 829 / 415-bit filters, not the chip-wide 1,114 / 557 bits.

### Correction to the earlier section
The Dec 17 20:02 UTC section used a per-check target over 64 entries per tile and a footprint of 16–64 lines. It understated in-flight count: the real tile-level count is 256 tasks, so the earlier per-check numbers were optimistic by about 4× in N. The per-filter 2048-bit Swarm figure still holds as Swarm's configuration; it is not enough at 256 tasks per tile for a 10⁻³ per-check target at this footprint.

### Abort energy: formula, not sized
E_abort ≈ (W_wasted cycles × ops per cycle × E_op) + (rollback log entries × E_log_write). E_op and E_log_write are not sourced, so no number is given. The rollback log size per task is also not sourced. Under Fractal's domain rule, the cascade stays inside the domain, which bounds W_wasted to the domain's descendants.

### Open inputs for the coordinator
1. The per-task footprint: confirm 32 read / 16 write, or give the paper's measured numbers.
2. E_op and E_log_write for the 04A SPE node. These are not in the node docs.
3. The hub summary design (one entry per tile).
4. The L3 change is consequential: it needs Francis's card before it is Kept.

## PROPOSED: Swarm design point, final numbers (coordinator order, Dec 17 20:41 UTC)

**Design point:** n = 32 addresses per task (the small fine-grained tasks the Swarm papers target; coordinator's choice). 4096-bit per-task filters. Target: false-positive rate ≤ 10⁻⁷ per check.

### Filter form (hardware)
- Optimal single-array Bloom at m = 4096, n = 32 needs k ≈ 89 hashes. That is not a hardware option.
- Use the 8-way partitioned form, as in Swarm: 8 ways × 512 bits, one hash per way, n = 32 per way.
- p = (1 − e^(−32/512))⁸ = **1.8 × 10⁻¹⁰** per filter.
- Per check, over the in-flight filters in scope: tile (N = 256) **4.7 × 10⁻⁸**; chip-flat (N = 18,432) **3.4 × 10⁻⁶**. Both are at or under 10⁻⁷ for the tile scope, which is the hierarchical design.
- Minimum for 10⁻⁷ per check (single-array formula, for reference): 1,443 bits tile-scope, 1,728 bits chip-scope. 4096 bits clears both.

### Signature SRAM
- Coordinator figure: about **4.6 MB** chip-wide. This matches 4,608 commit-queue entries (288 cores × 16) × two 4096-bit filters.
- Mismatch to flag: at 64 tasks per core (18,432 tasks), two 4096-bit filters per task is about **18.9 MB**. The 4.6 MB figure holds only if signatures sit on the commit-queue entries, not on every in-flight task.
- Both are stated. Which one applies is a coordinator call on where the filters live.

### Abort energy (coordinator estimate, not sourced)
- Wasted work: 1,000 instructions × 20 pJ = 20 nJ.
- Rollback: 16 write lines × 64 B = 8,192 bits × 1 pJ/bit = 8.2 nJ.
- **Total ≈ 28 nJ per abort** (the coordinator's "about 30 nJ").
- The 1,000-instruction wasted-work count, 20 pJ/op and 1 pJ/bit are coordinator estimates, not sourced.

### Hierarchy
- Per-tile filters (256 tasks per tile, 4096-bit) first.
- Hub summary: one entry per tile, checked only on a tile hit. Its size is still not sized.

### Status
- PROPOSED (signature, favoured by Francis, polish in progress).
- The L3 directory change is consequential and stays flagged for Francis's card.

## PROPOSED: Swarm signature SRAM, which tasks carry signatures (coordinator note, Dec 17 20:42 UTC)

- Only tasks that have started running carry read and write signatures: running tasks, plus finished-but-uncommitted entries in the commit queue. Queued tasks that have not started have no read or write set, so they carry nothing.
- **Working figure: about 4.6 MB chip-wide** (4,608 commit-queue entries × two 4096-bit filters). This is the bound for the signature-bearing set.
- **Upper bound, not applicable:** about 18.9 MB if every queued task (18,432 at 64 per core) carried two 4096-bit filters. That does not apply, because queued tasks carry no signatures.
- The abort-energy estimate (about 28 nJ) and the 8-way × 512-bit filter form are unchanged.
