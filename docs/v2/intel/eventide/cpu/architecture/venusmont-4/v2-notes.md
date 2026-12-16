# Venusmont 4 (SPE) V2 notes

Status: first batch sent to the coordinator (Dec 16 2026). Proposed items await coordinator checks. Nothing here is a page plan.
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

P1. **Cluster as power island.** Each 9-SPE cluster is one island for the 04A per-island regulators and Vmin Ladder. Estimated about 32 islands per X9 (derived). Open: regulator area per island.

P2. **Telemetry per cluster.** One HWTD counter block per 9-core cluster (IPC, stall class, L2 miss, gate state) instead of per core. Meets the sensors-everywhere approval at lower sensor area than per-core counters. Open: area estimate.

P3. **Idle-core self-test.** Gated SPE cores run BIST and ageing checks during idle windows. V1 says most of a 200+ core population is idle at any time, so the test runs with no performance cost. Results feed HWTD (reliability rule). Open: test wrapper area per core.

P4. **Hot-spot spreading.** Above a temperature threshold only, HWTD spreads Class-3 work across clusters to avoid one hot cluster. Below the threshold behaviour is unchanged. Trade-off: cluster L2 locality falls while spreading is active.

## Physics check (estimate, for the coordinator)

- Budget: 0.84 mm² per UHP core (V1 density claim gives about 0.093 mm² per SPE core).
- Cluster SRAM at TSMC N2 high-density SRAM (0.0175 µm² per bit, about 38 Mb/mm² including periphery; ISSCC 2025 as reported by Tom's Hardware, https://www.tomshardware.com/tech-industry/tsmcs-n2-process-has-a-major-advantage-over-intels-18a-sram-density):
  - 2 MB L2 ≈ 0.44 mm²
  - 128 KB L1 ≈ 0.03 mm²
  - 9 × 24 KB L0 ≈ 0.05 mm² (flop-based L0 may be larger)
  - Total ≈ 0.5 mm² per cluster
- Remaining for nine cores' logic, full-width AVX-512 and VNNI2 units, and the 4-wide front ends: about 0.34 mm², or about 0.04 mm² per core.
- Proxy node, since 04A is not N2. Treat as a risk to the 9× claim until the coordinator's check.

## Open questions (sent to the coordinator)

1. SPE cache sizes (L0, L1, L2) are not in the decided cache list. Keep V1 sizes until told otherwise.
2. Canon SPE expansion (three forms in V1).
3. Does the cluster SRAM fit the 0.84 mm² budget, and by how much?
4. Area estimates for P1 regulators, P2 telemetry and P3 self-test wrappers.
