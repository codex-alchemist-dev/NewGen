# Venusmont 4 (SPE) V2 notes

Status: first batch and the locked-node area redo done (Dec 16 2026). Coordinator approved P1–P4 and the merge after the redo. Nothing here is a page plan.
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

## Kept (decided items that apply to Venusmont 4)

- 04A locked (Dec 16). Changes need Francis's go-ahead. Node heroes approved (04A: "The world's first process node below half a nanometre.").
- Kache: SRAM hot tier on 04A, IGZO capacity on 06E; Kache stays central. Venusmont's L4 path touches the 04A hot tier.
- L3 24 MB per compute tile (X9 = 96 MB). V1's 12 MB per tile is superseded. Per-core L3 share rises from about 167 KB to about 333 KB at 288 cores.
- HWTD = scalable director cores. Cluster scheduling stays with HWTD.
- Power fully dynamic; every chip idles below 1 W. Per-core fine gating (V1) stays.
- Reliability rule: nothing that costs performance, efficiency or meaningful area.
- Sensors everywhere, with the sensing cost shared as HWTD telemetry (Francis, Dec 16).
- Per-island regulators and thick backside rails on 04A (Dec 16 card). The Vmin Ladder on 04A is 0.25/0.30/0.35 V (Dec 16 post-lock change).
- Operating range: external −55 to 125 °C, self-heating Tj ≤ 105 °C enforced by HWTD.

## Proposed (awaiting coordinator checks)

P1. **Cluster as power island.** Each 9-SPE cluster is one island for the 04A per-island regulators and Vmin Ladder. Estimated about 32 islands per X9 (derived). Area: regulator per island is decided under 04A; the coordinator still needs its area figure for the 9-core island.

P2. **Telemetry per cluster.** One HWTD counter block per 9-core cluster (IPC, stall class, L2 miss, gate state) instead of per core. Meets the sensors-everywhere approval at lower sensor area than per-core counters. Area: negligible per the coordinator (counter block per cluster).

P3. **Idle-core self-test.** Gated SPE cores run BIST and ageing checks during idle windows. V1 says most of a 200+ core population is idle at any time, so the test runs with no performance cost. Results feed HWTD (reliability rule). Area: negligible per the coordinator (BIST wrapper).

P4. **Hot-spot spreading.** Above a temperature threshold only, HWTD spreads Class-3 work across clusters to avoid one hot cluster. Below the threshold behaviour is unchanged. Trade-off: cluster L2 locality falls while spreading is active.

### Bold throughput-per-area proposals (coordinator request)

B1. **Cluster L2 on the 06E base die.** The 2 MB cluster L2 sits on the 06E SRAM base under the 04A logic die (cross-node Foveros base). Gain: about 0.23 mm² of 04A area per cluster freed, about 0.025 mm² per core, which the logic budget can use. Cost: L2 hits cross the vertical link, so L2 latency rises by the link hop. Latency number not sourced yet. Precedent: AMD 3D V-Cache (SRAM die bonded under logic); Intel Foveros base-die concept in the node docs.

B2. **AVX-512 upper-lane power gating in SPE cores.** The wide units gate when a core runs no vector code and wake on the first vector op. Gain: AVX-512 leakage leaves idle and scalar-heavy cores, which fits the sub-µW idle goal. Cost: a warm-up delay on the first vector op after a gated period. Precedent: Skylake-SP AVX-512 power gating with a warm-up period of roughly 10 µs (Intel public documentation, to verify). The V1 claim of full-width AVX-512 per core stays.

B3. **Cluster sleep with L2 kept on its own rail.** Whole 9-SPE clusters gate while their L2 stays on the 06E dynamic rail (about 0.45 V). Gain: a woken cluster does not refill L2 from Kache, which avoids the warm-up cost. Cost: L2 keeps leaking on its rail while the cluster sleeps. Precedent: 06E dynamic rail already decided for large arrays; per-island gating is decided on 04A.

## Physics check (redo, Dec 16 2026, on the locked nodes)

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

1. **Name:** "Spammable Performance E-Core" (subhead), "SPE — Spammable E-Core" (spec table), "SPammable E-Core" (overview card). Which is canon?
2. **04A badge:** this page says "Intel 04A · 0.4nm-class GAA". The approved 04A hero is "The world's first process node below half a nanometre." The page wording may need an update.
3. **GaNSi gate material:** V1 body text ("GaNSi gate material") and the overview 04A card. The 04A README says no GaN or GaN-Si gate stack is in production and marks the claim "Remove". Francis's call.
4. **Voltage floor:** the overview 04A card says "0.35V min operating". Decided floor is 0.25 V with the Vmin Ladder. Not on this page, but this page's cluster islands depend on it.

## Open questions (coordinator answers, Dec 16)

1. SPE cache sizes: answered. Keep V1 sizes.
2. Canon SPE expansion: carried to Francis (see V1 conflicts 1).
3. Cluster SRAM fit: redone on locked nodes above. About 0.05 mm² on 04A per cluster; logic budget about 0.088 mm² per core.
4. Area for P2 and P3 is negligible per the coordinator. P1 regulator area is still open.

## AVX-512 check (coordinator arithmetic, reviewed Dec 16)

Coordinator's arithmetic, all estimates:
- Skymont-class core about 1.7 mm² on N3 (figure not yet sourced).
- 04A logic density "about 40× N3" (coordinator). Used to scale to about 0.04 mm² per 4-wide core.
- Full-width AVX-512 adds 30–50% (Zen 4 and Sapphire Rapids precedent, not sourced here). Gives about 0.06 mm² per core, inside the 0.088 mm² logic budget.

Review against the locked docs:
- The docs do not contain a 40× ratio between 04A and N3. They give 04A logic at 85× vs Intel 22 nm (04A README), and N3B logic at 13× vs 22 nm (14A-E README). That makes 04A about 6.5× N3B.
- On that ratio a 1.7 mm² N3 core scales to about 0.26 mm², about three times the 0.088 mm² budget. AVX-512 at +30–50% makes that worse.
- So the 9× does **not** close on the locked figures as written. It closes only if 04A logic density is about 40× N3. The locked docs do not support that.
- Open: a sourced Skymont core area (and whether it includes its L2), and the source for the 40× ratio. Both go to the coordinator.

Status of the 9× claim: **not confirmed** on the locked-doc ratio. Carried to the coordinator with this arithmetic.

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

### KEPT trade-offs (Francis, Dec 16: keep 9× with all three)

- **T1 KEPT. Double-pumped AVX-512 on 256-bit datapaths.** Gain: about 0.1 mm² area cost, not a full wide unit. Cost: 512-bit ops take 2× the cycles. Precedent: Zen 4.
- **T2 KEPT. One AVX-512 unit shared per 3 cores, HWTD steered.** Gain: about 0.13 mm² per core. Cost: vector contention when two or more of the three are busy. Precedent: Bulldozer shared FPU.
- **T3 KEPT. L2 on the 06E base die.** Gain: about 0.35 mm² per core off the 04A logic die. Cost: each L2 hit pays the vertical-link hop. Latency not sourced. Precedent: AMD 3D V-Cache (SRAM die under logic).
- The narrow 4-wide core is V1's own spec, so its IPC trade-off is not a new cost.

## Sharing inside the 9-core cluster (Francis, Dec 16: share as much as possible)

Basis: V1 gives the L0 as 24 KB per core (spec table and pipeline diagram), so the per-core L0 is V1's own spec. Francis notes L0 is fast but space-inefficient. The area for L0 depends on whether it is SRAM or flop-based. V1 does not say which. Every area below is an estimate. Per-core logic budget is about 0.088 mm² (see Physics check).

| Item | Share scope | Area saved per core (est.) | Latency or contention cost | Precedent | Verdict |
|---|---|---|---|---|---|
| L0, 24 KB per core (V1) | One L0 per 3 cores | SRAM at 0.0135 µm²/bit: about 0.0023 mm² per core saved (small). Flop-based L0: about 0.01–0.02 mm² saved | +1–2 cycles on L0 hit (arbitration across 3 cores) | none cited; Francis's own point | **Share one per 3 cores.** The SRAM saving is small, so the case rests on flop-based L0. Check which |
| Branch predictor tables | Shared per cluster or per 3 cores | About 0.005–0.01 mm² per core (est., predictor about 5–10% of a small core, unsourced) | Table aliasing across threads. Per-thread history must stay private | Bulldozer shared front end (coordinator) | **Share the tables, keep history private.** Cross-thread sharing weakens isolation (see security note) |
| L2 TLB and page walker | Per cluster | About 0.002–0.004 mm² per core (est.) | Miss contention when several cores walk at once | AMD shared L2 TLB (coordinator) | **Share.** Walks are rare |
| Prefetchers | Per cluster, at L2 | About 0.001–0.002 mm² per core (est.) | Prefetch bandwidth is shared. Aggressiveness must be throttled per core | Intel and AMD shared-L2 prefetch (general) | **Share at L2 level.** Keep the per-core training stream private |
| Microcode ROM | Per cluster | About 0.001 mm² per core (est.) | Sequencing contention on microcoded ops. Rare in V1 workloads | general practice | **Share.** Negligible area, negligible cost |
| FP divider | Inside the shared AVX-512 unit (already KEPT, T2) | About 0.001 mm² per core (est.) | Divider contention across the shared group | included in T2 | **Share.** Already covered by T2 |

Summary:
- Shareable per-core items add about 0.01–0.03 mm² per core (est.). That is a 10–30% cut to the 0.088 mm² logic budget, but the total is small. The large savings already sit in T1–T3.
- Most of the gain is in the predictor and L0 choices. Both carry real trade-offs.
- **Security note (zero-cost rule check):** shared branch predictor state between threads opens a cross-thread side channel. Sharing tables needs a per-thread tag or a flush policy. The cost is not zero. Flag this for Francis, with the security rule, before any predictor sharing is approved.
- Ask for Francis: is the flop-based L0 case real? Sharing its SRAM form saves little. Latency and area of the flop form are not sourced yet.
