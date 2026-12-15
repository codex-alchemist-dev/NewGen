# Dossier: Sunset Cove (DP), V1

Source: `Intel/Eventide/CPU/SunsetCove/index.html` (main e240fba). Verbatim: `../verbatim/CPU_SunsetCove.txt`. Overview card "Compute Tile · DP Core".

## 1. V1 framing (verbatim)

- Eyebrow: "Compute Tile · Intel 04A · DP Core · Architecture Deep Dive"
- Tagline: "The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it."
- Badges: "Intel 04A · 0.4nm-class GAA" · "P-SMT · 2T Per Core · Returns" · "10-Wide Decode — Widest On-Chip" · "720-Entry ROB" · "20 Disjoint Execution Ports" · "No V8 HyperBOOST"
- Stats: "+38% IPC Over PTL P-Core / highest IPC in lineup" · "10W Decode Width / widest on-chip" · "720 ROB Entries / deepest OOO window" · "+92% MT Throughput vs PTL / P-SMT · 2T · disjoint ports"
- Section titles: "The IPC Workhorse" · "P-SMT Returns — Zero Port Contention" · "Why Intel Removed SMT — And Why It's Back" · "10-Wide Decode, 720-Entry ROB" · "Where IPC Is Everything"
- Key lines: "This is not a compromise configuration. This is a dual high-performance execution engine housed in a single core." · "SMT that genuinely behaves like having two narrower cores within one core's die footprint" · overview: "its instruction throughput per mm² is unmatched in the x86 landscape."
- Overview card: "SUNSET COVE / Dense Performance · SMT P-Core".

## 2. Spec table (verbatim, L38–L66)

| Field | V1 |
|---|---|
| Core class | DP — Dense Performance |
| Codename | Sunset Cove |
| Process node | Intel 04A · 0.4nm-class GAA |
| Base clock | 2.1 GHz |
| Max turbo | 5.2 GHz |
| SMT | P-SMT · 2 threads/core |
| Logical threads | 2× physical core count |
| Decode pipeline width | 10-wide (widest on-chip) |
| OOO ROB depth | 720 entries |
| Execution ports | 20 — dual-thread aware |
| Port allocation model | Disjoint — no thread contention |
| L0 extra-LLC cache | 128 KB / core |
| L2 private cache | 6 MB / core (largest on-chip) |
| V8 HyperBOOST | Not supported |
| IPC class | Highest on-chip |
| TD dispatch class | Class 2 — IPC-Bound MT |

ISA pills: **exclusive** P-SMT 2T; **present** AVX-512, AMX, VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE. (TBM 5.0 not listed.)

## 3. P-SMT port split (verbatim, L79–L111)

Per thread (Thread 0 and Thread 1 identical): "Integer ALU (×4 dedicated) · FP / Vector units (×2) · Load port (×2) · Store port (×1) · AGU (×1)" = 10 ports per thread, "20 execution ports total · no inter-thread contention · disjoint allocation enforced in hardware".
SVG: "P-SMT THREAD ARBITER | Thread 0 + Thread 1 · disjoint port allocation · no contention", "RENAME T0 / ROB | 720-entry · shared window", "T0 EXEC PORTS (10 disjoint)", "RETIRE / WRITEBACK — UNIFIED", "INST FETCH | TBM 5.0 · dual-thread", "BRANCH PRED | per-thread predictor".

## 4. Cache hierarchy (L116–L148)

| Tier | Size | Caption |
|---|---|---|
| L0 | 128 KB / core | "Largest L0 in lineup — feeds 10-wide decode under dual-thread load" |
| L1 | 256 KB / core | — |
| L2 | 6 MB / core | "Largest per-core L2 on-chip — 6 MB shared across 2 hardware threads" |
| L3 | 12 MB / tile · 48 MB total | "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB" |
| L4 | Kache Kore™ 4 GB | "Shared across all CPU + GPU + NPU tiles via photonic fabric" |

## 5. Gen-on-gen (vs Panther Lake P-core, Cougar Cove) (L149–L157)

IPC single-thread +38% · MT throughput +92% · Perf/W (multi-thread) +44% · ROB depth increase +2.4×.

## 6. Workloads / feature cards (L158–L186)

Thread Director Classification ("Class 2 — IPC-Bound MT … when instruction-level parallelism is high and working set fits in the large L2 hierarchy") · P-SMT Always Active ("does not degrade single-thread performance due to disjoint port allocation. Both threads can run simultaneously at full execution width.") · Deep OOO Window · AMX + AVX-512 Full Width ("Both hardware threads have dedicated access to full-width VNNI2 and AMX matrix acceleration units. No sharing") · Productivity · Runtimes & Scripting · Local AI Inference · Server-Class MT ("the X500 SKU's Sunset Cove population delivers server-grade multi-thread density in a mobile chassis").

## 7. Internal inconsistencies

1. **Single-thread width vs "full execution width".** Each thread owns 10 of 20 ports. A single thread running alone therefore has a 10-port engine, yet the card says "Both threads can run simultaneously at full execution width" and "P-SMT does not degrade single-thread performance". V1 never says whether a lone thread can borrow the idle thread's 10 ports. This matters for the +38% ST IPC claim.
2. **Overview vs page on contention**: overview says "disjoint execution ports, minimizing thread contention"; page says "zero port contention" / "no contention". (Minimizing vs zero.)
3. **"Highest IPC … in lineup"** vs Solar Eclipse "+18% IPC": consistent. But overview Thread Director classification table maps "THROUGHPUT → DP Sunset Cove" while this page and Solar Eclipse say DP = "Class 2 — IPC-Bound MT". Labels differ (Throughput vs IPC-Bound MT).
4. **"10W Decode Width"** hero typo pattern (see Solar Eclipse).
5. **TBM 5.0** shown in the SVG fetch stage but not in ISA pills; Solar Eclipse claims TBM 5.0 exclusive.
6. **SKU naming**: "the X500 SKU" (here and Venusmont) vs family name "Core Xeon 500" / "X500" tier label. The generator never uses a SKU called "X500".
7. **DP count per SKU**: SKU model gives 2–8 DP per Compute Tile; Xeon tiles carry 6 DP each (12 or 24 total). No V1 page states a DP count.

## 8. Real-world statements to check

- "Lion Cove in Lunar Lake removed SMT entirely from P-cores": true for Lunar Lake and Arrow Lake (no HT on Lion Cove client).
- "Intel's original Hyper-Threading, as implemented through Alder Lake and prior generations": Raptor Lake (13th/14th gen) also had HT; wording "through Alder Lake" undersells, minor.
- **ROB "+2.4×"**: Lion Cove's ROB is 576 entries (Chips and Cheese / Intel Tech Tour 2024). 720 / 576 = 1.25×. For +2.4× the PTL baseline would have to be ~300 entries. Cougar Cove ROB is not publicly given as far as found, but it is a Lion Cove derivative, so 2.4× is very unlikely. Flag for Francis; don't change.
- Real Cougar Cove L2 is 3 MB/core (wccftech). V1's 6 MB = 2×, fine as an invention.

Sources: [Chips and Cheese Lion Cove](https://chipsandcheese.com/2024/06/03/intels-lion-cove-architecture-preview), [wccftech PTL deep dive](https://wccftech.com/intel-panther-lake-deep-dive-18a-compute-tile-cougar-cove-p-cores-darkmont-e-cores/).

## 9. Open questions

- Can one thread use all 20 ports when its sibling is idle (dynamic disjoint partition), or is it a hard 10/10 split? Which reading does the +38% ST IPC assume?
- Is the 720-entry ROB statically split 360/360 under SMT or competitively shared ("shares 720-entry ROB pool" in SVG suggests shared)?
- Ports: V1 lists 4 ALU + 2 FP/vec + 2 load + 1 store + 1 AGU per thread. Only 1 AGU for 3 memory ports per thread looks thin; keep or revisit in V2?
