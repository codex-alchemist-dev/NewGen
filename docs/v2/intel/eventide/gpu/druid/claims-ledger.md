# Druid V1 claims ledger

Each row: the claim, the mechanism it needs, the precedent, the gap, and the label. The coordinator does the physics; rows marked S or P are queued in OPEN-QUESTIONS.md.

| # | V1 claim | Mechanism | Precedent | Gap | Label |
|---|---|---|---|---|---|
| D1 | Per-shader power gating is "the defining microarchitectural innovation", applied "for the first time in a production graphics processor" | Sleep transistor per EU with state retention | Coarser gating is shipping: slice / sub-slice and CU / SM gating in current GPUs | The "first time" and per-EU granularity need a prior-art check | S |
| D2 | EU sleeps "within a single clock cycle" and wakes "within two cycles" | Power-gate wake with rush-current limiting and retention | CPU core power gating wakes in the ns to µs range | At 2.4 GHz, two cycles is about 0.8 ns. Wake energy, rush current and retention cost are not addressed | S (coordinator physics) |
| D3 | Active shader count runs "from a single EU to all 3,584" on D390 | Arithmetic | 14 Xe4E cores × 256 lanes = 3,584 | None | G |
| D4 | Clock ladder: "32-step", "every 100μs" (index) vs "sub-millisecond" (page) vs "within the same frame" | Per-core DVFS | Per-core DVFS is standard on CPUs | Two granularities in V1 (100 µs vs sub-ms). Pick one | G mechanism, P value |
| D5 | "3W sustained active floor" for "UI compositing", and "Min active 3W (single EU)" | Floor = lowest power in active state | None | Three definitions in one page. A single EU cannot have a 3 W floor. UI compositing belongs to 2DKR. The floor is also D390-only (D380 floor is 2 W, D310 is 1 W) | Internal conflict, fix in V2 |
| D6 | TDP 3 to 22 W, adaptive | Spec | Spec | None | G (spec) |
| D7 | +58% perf/W vs B390; −62% active power floor; +40% shader utilization | Vendor generational claim | None here | Within-family, no test basis in the repo. Page itself says so | S (vendor claim) |
| D8 (ruled Q8: headline dense FP4 / MXFP4, sparse, INT8 and FP8 rows below) | ~553 TOPS INT4 on D390 "sustained ... measured under continuous inference load" | 112 XMX4E units | None | Arithmetic: 553 / 112 = 4.9 TOPS per unit, which is about 2,060 INT4 ops per clock per unit at 2.4 GHz (about 1,030 MAC/clk). Precision and dense/sparse are not stated. "Measured" is wrong for pre-silicon. Use "targeted" | S |
| D9 | "3-5W during inference"; "−45% power during inference" | Model | None | Needs a workload. Unstated | S |
| D10 | "+280% AI TOPS" is "(sustained)" on the page and "(always-on)" in the Eventide index | Label | None | Two labels for one number | Internal conflict |
| D11 | RTU4 brings HW ray tracing to efficiency-class GPUs "for the first time" | Fixed-function BVH traversal | Hardware RT is now in shipping mobile and console GPUs | "First in Intel's lineup" is checkable. "First in efficiency class" is not established | S |
| D12 | RTU4 uses BVH2 (binary traversal) | Binary tree | Wide BVHs (4 to 8 children per node) cut node fetches per ray | Binary is the cheapest unit but costs more fetches, so power per ray is higher. Elementalist V2 already moved to BVH8 + oriented boxes. Druid should follow | P (widen to BVH4 or BVH8) |
| D13 | Area-light sampling gives "3–4× fewer rays per light" and "+300% shadow quality per ray" | Light importance sampling in hardware | ReSTIR-class resampling (Bitterli et al. 2020) and RTXDI show large ray reductions | "Hardware-level" needs a unit definition: light tree or alias table fetch and a reservoir | S |
| D14 | "5–10× perf/W vs software RT"; "RT rays/s at 10W +500%" | Vendor comparison | None | No baseline cited | S |
| D15 | XMX4E "GPU-coupled ... direct access to on-die frame buffers" | Tile-local matrix engine | Matrix engines inside GPU cores are standard | None | G (design) |
| D16 | 06E gives "−35% power per transistor vs 04A at equivalent logic density" | Node | None in repo | Node figure needs a source. Coordinator | P (coordinator physics) |
| D17 | "Leakage below TSMC N5 at standby" | Cross-company comparison | None | N5 is a different node family and corner. Not like-for-like | S (drop or restate) |
| D18 | "Standby draw <50mW (full Xe4E die)" | Leakage plus retention | None | Needs a number source | S |
| D19 | 06E and 04A share upper metal pitch; FOveros 2.0 bonds with "no bridge logic" | Die-to-die bond | Die stacking with TSV base dies is shipping. Bridge-based links (EMIB) are also shipping | "No bridge" is a packaging claim, and the floorplan already has the bond in a different form | P (packaging) |
| D20 | Adaptive Body Bias on 06E | Body bias | Body bias is used in shipping CMOS | None | G (mechanism) |
| D21 | "the most power-efficient process node Intel has ever built" | Superlative | None | Marketing superlative, not checkable in the repo | Keep off the spec; state the numbers |
| D22 | Druid is always-on, handles sub-threshold GPU tasks without waking Elementalist | Tile role | None | Needs the tile-sleep and driver policy from multi-tile.md and the NewGen driver | G (design) |
| D23 | "Standby · low-activity · full (no shutdown)" power states; "GPU-switch Safe (instant on/off)" | Power states | Standard | "Instant" needs a latency number | S (add number) |
| D24 | Xe4E is backward compatible with Xe4; Elementalist notes say Xe5 is Xe4E backward compatible | ISA | Standard practice for GPU ISA families | None | G |
| D25 | "Druid D390 targets RTX 5060M-class raster at 22W" | External comparison | None | Needs an external measure | S |

## Internal conflicts to fix in the V2 page (not physics)
- D5: one floor definition, per SKU, and not for desktop UI.
- D4: one clock granularity.
- D10: one AI label.
- D8: state precision and dense or sparse for every TOPS figure.
