# V1 CPU core ladder (all five Eventide core classes)

Sources: the five CPU pages and the overview "Core Architecture · Five core types. One unified vision." section. Values verbatim from V1. The overview tagline: "Eventide introduces the most segmented core architecture in x86 history — each core type purpose-built for a specific performance regime. Complexity is managed by the dedicated Thread Director tile and FOveros 2.0 photonic scheduling bus, not software."

## Spec ladder

| | UHP Solar Eclipse | DP Sunset Cove | SPE Venusmont | UHE Lunar Eclipse | LPE Darkmont |
|---|---|---|---|---|---|
| Tile / node | Compute · 04A | Compute · 04A | Compute · 04A | LP Island · 06E | LP Island · 06E |
| Class name | Ultra High Performance | Dense Performance | Spammable (Performance) E-Core | Ultra High Efficiency | Low Power Efficiency |
| Base / turbo | 2.4 / 6.0 GHz | 2.1 / 5.2 GHz | 1.8 / 3.6 GHz | 1.6 / 4.8 GHz | 0.8 / 3.0 GHz |
| Boost tech | TBM 5.0 + V8 HyperBOOST 10 GHz | none (no V8) | none | none | none |
| SMT | none | P-SMT 2T | none | none | none |
| Decode | 8-wide | 10-wide | 4-wide | 6-wide | "PTL E-core width" |
| ROB | "streamlined" (no number) | 720 | "streamlined" | "efficiency-sized" | "compact" |
| Ports | not given | 20 (10/thread, disjoint) | not given | not given | not given |
| L0 | 96 KB/core | 128 KB/core | 24 KB "/core shared" | 48 KB/core | none |
| L1 | 256 KB/core | 256 KB/core | 128 KB / 9-cluster | 128 KB/core | 128 KB / 4-cluster |
| L2 | 4 MB/core | 6 MB/core | 2 MB / 9-cluster | 3 MB/core | 1 MB / 4-cluster |
| L3 | 12 MB / Compute Tile (48 MB ×4) | same | same | 8 MB LP Island | 8 MB LP Island |
| L4 | Kache Kore 4 GB | same | same | same | same |
| AVX-512 | yes | yes | yes (full width) | no | no |
| AMX | yes | yes | no | no | no |
| Other ISA | VNNI2, TSX-NI, CET, ENQCMD, CLDEMOTE | VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE | VNNI2, AVX-VNNI, CET | AVX2, VNNI, CET, 06E-DVFS, SSE4.2 | SSE4.2, AVX2, VNNI, CET |
| TD class | Class 1 Frequency-Bound | Class 2 IPC-Bound MT | Class 3 Parallel Density | Class 0 First Assignment | (unnumbered) |
| Overview TD label | LATENCY | THROUGHPUT | PARALLEL | BALANCED | BACKGROUND |
| Power facts | "Large (thermal)"; 0.35 V floor | — | per-core <1 ns gate, sub-µW idle | 1.2–8 W, <0.2 W idle | 0.18 W/core min, 1–5 W system |
| Gen-on-gen baseline | PTL P-core (Cougar Cove) | PTL P-core | PTL E-core | PTL LP-E (Darkmont 14A) | PTL E-core (Darkmont 14A) |
| Gen-on-gen | clock +67%, IPC +18%, V8 ST +210%, perf/mm² +62%, active power −48% | IPC +38%, MT +92%, perf/W MT +44%, ROB +2.4× | density +320%, MT +280%, perf/W +38%, threads +900%+ | ST +52%, PPW +68%, min power −55%, node PPW +54% | min power −72%, idle −60%, IPC +22%, node +48% |

## Ordering checks

- Turbo order: UHP 6.0 > DP 5.2 > UHE 4.8 > SPE 3.6 > LPE 3.0. UHE out-clocks SPE (intended: SPE is density, UHE is ST efficiency).
- Decode order: DP 10 > UHP 8 > UHE 6 > SPE 4. LPE "PTL E-core width", which in reality is 9-wide (3×3 clustered Darkmont), i.e. wider than UHE and UHP on paper. V1 doesn't state the number, so no on-page conflict, but V2 should be aware.
- L2/core order: DP 6 > UHP 4 > UHE 3 > SPE 0.22 > LPE 0.25.
- L0 is called "extra-LLC" (UHP, DP, UHE prose) but is described as a level *between L1 and L2* on UHP ("sitting between L1 and the private 4 MB L2") while the cache-tier diagrams put L0 *above* L1. Contradiction inside the Solar Eclipse page and in the naming ("extra-LLC" suggests last level).

## Ladder-level inconsistencies (summary; details in each dossier)

1. First-assignment class: UHE (Lunar Eclipse page, "Class 0") vs LPE (Darkmont page, "handles everything it can before any other core wakes up").
2. "Five-class dispatch taxonomy" numbers 0–3 on four pages; LPE never gets a number; overview AI/graphics offload rows ("AI TASK → HNPU/LPNPU", "GRAPHICS → Arc E1080 / Druid") suggest more than five classes.
3. Node PPW 06E vs 14A: +54% (UHE, overview) vs +48% (LPE).
4. TBM 5.0: "exclusive" to UHP vs present on DP fetch stage vs "continuous per-core" on overview.
5. "Widest decode": UHP SVG and hero claim widest; DP is 10-wide.
6. All Panther Lake comparisons call PTL "14A"; PTL is Intel 18A in reality.
7. PTL baselines used: P-core turbo implied 3.6 GHz (+67%), E-core L2 1 MB/4 cores, LP-E peak 0.6× P-core at 8 W. Real PTL: 5.1 GHz top turbo, 4 MB L2 per E-cluster, LP-E L2 4 MB.

## Thread Director facts V1 states (overview + Solar Eclipse)

"dedicated silicon"; "sub-100ns arbitration latency"; "Process node: Intel 14A-E (scheduler logic)"; "OS dependency: None — fully hardware-native"; "5 (UHP, DP, SPE, UHE, LPE)"; LPNPU co-pilot "88 TOPS, <1.4W, always-on"; duties: 5-class arbitration, LPNPU co-pilot, V8 sequencer "coordinates the 1-4-6-3-8-5-7-2 offset sequence", tile sleep/wake "in microseconds … below OS visibility", GPU escalation + NPU offload "without driver round-trip". AFFINITY: "The same physical chip glides at 0.5W on battery and, on high-end SKUs, scales to a 2,000W monster in its dock". (Coordinator mistake #9 note: the HW TD latency is <100 ns per V1; do not confuse with OS scheduler figures.)
