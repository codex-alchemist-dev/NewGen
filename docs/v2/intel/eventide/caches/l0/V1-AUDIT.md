# L0 cache: V1 audit (verbatim)

Written Dec 18 2026 after Francis rejected all V2 proposals. Every quote below is copied word for word from the V1 site on `main` (commit e240fba). Page paths are repo paths. Nothing here is a proposal.

Pages searched: all of `Intel/Eventide/` (hub, 5 CPU pages, GPU pages, 6 Family pages, 3 Technology pages, 107 SKU pages) plus `scripts/eventide-sku-model.js` and `scripts/generate-eventide-skus.js`, which generate the SKU pages.

Pages with **no** L0 mention: all six Family pages (Atom500, AtomUltra500, Core500, CoreI500, CoreUltra500, CoreXeon500) and all three Technology pages (AcoustX, Sonoral, ThreadDirector).

---

## 1. Solar Eclipse (UHP), `Intel/Eventide/CPU/SolarEclipse/index.html`

Hero stat:
- "4MB" "L2 Per Core" "+ 96 KB L0 extra-LLC" "+67%"

Spec table:
- "L0 extra-LLC cache" | "96 KB / core"
- "Voltage floor (04A)" | "0.35V minimum operating"

Front-end prose:
- "The 96 KB L0 extra-LLC is an additional on-core cache layer unique to the UHP tier that feeds the wide decode front-end without starving it. Even at 8-wide dispatch rates, the L1 instruction cache alone can become a bottleneck in working sets that slightly exceed it. The L0 extra-LLC, sitting between L1 and the private 4 MB L2, acts as a second-level instruction buffer that keeps the front-end fed at maximum decode rate across longer code paths."
- "The µOP Cache and Loop Stream Detector work hand-in-hand with the wide front-end. Once the processor identifies a hot loop, it begins serving the decoded µOPs from the µOP cache, bypassing the decode stage entirely. This does two things: it eliminates the power draw of the decode hardware during loop execution, and it reduces front-end latency to near-zero since the µOPs are already decoded. In frequency-bound workloads where the same code paths are repeatedly hot, this is where a large fraction of the Solar Eclipse's performance comes from — not from raw decode width alone, but from decode width combined with aggressive loop caching."

Pipeline diagram ("SOLAR ECLIPSE · SIMPLIFIED PIPELINE DIAGRAM"):
- "INST FETCH" | "TBM 5.0 thermal-aware"
- "BRANCH PREDICTOR" | "indirect + cond. hybrid"
- "8-WIDE DECODE" | "8 instr/cycle → µOPs" | "widest on chip ↑"
- "µOP CACHE / LOOP STREAM DETECTOR" | "hot loops bypass decode → thermal relief during sustained workloads"
- "LOAD / STORE PORTS" | "L0 96KB → L2 4MB → bLLC"
- "feeds L0 96KB extra-LLC · miss → Kache Kore™ bLLC via FOveros 2.0"

Cache section ("Cache Hierarchy · L0 through bLLC", "Feed the Front-End"):
- "A wide front-end is only as useful as the memory system that feeds it. The Solar Eclipse carries a four-tier cache hierarchy — a dedicated 96 KB L0 extra-LLC, 256 KB private L1, 4 MB private L2, and a 12 MB Compute Tile shared L3 — that ensures the 8-wide decode is never instruction-starved, even in large working-set workloads that would exceed the private caches alone."
- "The 96 KB L0 extra-LLC is the outermost ring of the core's personal cache, serving as a second-level instruction buffer between L1 and the 4 MB L2. During high-frequency operation — especially at the 6.0 GHz turbo ceiling — instruction fetch bandwidth requirements grow proportionally with clock. Without the L0, the 8-wide decode would routinely stall waiting for L2 misses at high frequencies. The L0 absorbs these misses at near-zero additional latency, keeping the decode stage filled on every cycle."
- "When working sets exceed the private hierarchy, the Kache Kore™ 4 GB bLLC acts as a shared, APU-wide fourth tier."

Cache table:
- "L0" | "L0 Extra-LLC" | "96 KB / core" | "First-level instruction buffer — feeds 8-wide decode under high-freq load"
- "L1" | "L1 I-Cache + D-Cache" | "256 KB / core"

Thread Director tie-in (fetch-side frequency staging):
- "…the target UHP core has pre-staged its TBM 5.0 frequency target accordingly."

## 2. Sunset Cove (DP), `Intel/Eventide/CPU/SunsetCove/index.html`

Spec table:
- "L0 extra-LLC cache" | "128 KB / core" (row neighbour: "Disjoint — no thread contention")

Prose:
- "The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB — because a 10-wide decode front-end serving two threads simultaneously has proportionally higher instruction fetch bandwidth requirements. The 6 MB private L2 is similarly the largest per-core L2 in the lineup, reflecting the working set pressure that two active threads generate."
- "The Sunset Cove carries the largest private cache of any core in the Eventide lineup. The 128 KB L0 extra-LLC, the 256 KB private L1, and the 6 MB private L2 are all sized for the bandwidth requirements of two active hardware threads simultaneously feeding a 10-wide decode front-end. L2 misses are absorbed first by the 12 MB Compute Tile shared L3 before reaching the photonic fabric."

Pipeline diagram ("SUNSET COVE · P-SMT PIPELINE DIAGRAM"):
- "INST FETCH" | "TBM 5.0 · dual-thread"
- "BRANCH PRED" | "per-thread predictor"
- "10-WIDE DECODE" | "10 instr/cycle → µOPs" | "widest on-chip ↑"
- "µOP CACHE / LOOP STREAM DETECTOR · DUAL-THREAD AWARE" | "128KB L0 feeds both threads simultaneously"
- "P-SMT THREAD ARBITER"

Cache table:
- "L0" | "L0 Extra-LLC" | "128 KB / core" | "Largest L0 in lineup — feeds 10-wide decode under dual-thread load"

## 3. Lunar Eclipse (UHE), `Intel/Eventide/CPU/LunarEclipse/index.html`

Prose:
- "Despite living on the Low Power Island — a physically separate tile manufactured on the Intel 06E node — the Lunar Eclipse UHE cores carry a 48 KB L0 extra-LLC and 128 KB private L1 feeding a 3 MB private L2, with full, first-class access to the 4 GB Kache Kore™ L4 bLLC. L2 misses are first served by the 8 MB LP Island shared L3 before reaching the FOveros 2.0 photonic fabric."

Pipeline diagram ("LUNAR ECLIPSE UHE · 6-WIDE PIPELINE · EFFICIENCY-BIASED"):
- "INST FETCH" | "06E resonant mesh clk"
- "BRANCH PREDICTOR" | "efficiency-tuned TAGE"
- "6-WIDE DECODE" | "6 instr/cycle → µOPs" | "balanced width ↑"
- "µOP CACHE / LOOP STREAM DETECTOR" | "hot loops bypass decode → power savings during sustained workloads"

Cache table:
- "L0" | "L0 Extra-LLC" | "48 KB / core" | "Instruction buffer — efficiency-optimized for LP Island workloads"
- "L1" | "L1 I-Cache + D-Cache" | "128 KB / core"

Circuit features that apply to every array on the core, the L0 included:
- "Multi-Vt adaptive body biasing (ABB) provides per-cluster dynamic leakage control."
- "…the UHE core's <0.2W gate-off idle power and sub-nanosecond clock gating transitions."
- "per-cluster granular DVFS"

## 4. Venusmont (SPE), `Intel/Eventide/CPU/Venusmont/index.html`

- Spec table: "L0 cache" | "24 KB / core shared"
- Diagram ("SINGLE VENUSMONT SPE · PIPELINE"): "INST FETCH" | "branch pred."; "L0: 24 KB / CORE (SHARED IN CLUSTER)" | "feeds 4-wide decode · small L0 acceptable at 4-wide rate"
- Cache table: "L0" | "Per-Core L0" | "24 KB / core"

## 5. Darkmont (LPE), `Intel/Eventide/CPU/Darkmont/index.html`

No L0. Front-end only:
- "INST FETCH" | "PTL E-Core arch base"; "BRANCH PREDICTOR" | "area-optimized TAGE"; "DECODE" | "PTL E-core width"; "uOP CACHE / LOOP STREAM DETECTOR"

## 6. Hub, `Intel/Eventide/index.html`

Core spec boxes:
- UHP: "8-wide decode" | "L0 extra-LL cache" | "96 KB/core"
- DP: "L0 extra-LL cache" | "128 KB/core"
- SPE: "4-wide decode" | "L0 cache" | "24 KB/core shared"
- UHE: no L0 box.
- 04A box: "Voltage scaling" | "0.35V min operating; sub-threshold Vt control ±2mV"

Hub script: `formatCache` prints `L0 ${l0} · L1 ${l1} · L2 …` per core type.

## 7. SKU pages (generated), `Intel/Eventide/SKU/*/index.html`

Rows emitted by `scripts/generate-eventide-skus.js` lines 159–161 and 171:
- "L0 (UHP, per core)" | "96 KB instruction + 64 KB data" (46 SKUs)
- "L0 (DP, per core)" | "128 KB instruction + 80 KB data" (46 SKUs)
- "L0 (UHE, per core)" | "48 KB instruction buffer" (87 SKUs)
- "Total L0 / L1 / L2 (approx.)" (107 SKUs)

Model (`scripts/eventide-sku-model.js`):
- Line 15–19: `uhp l0: "96 KB / core"`, `dp l0: "128 KB / core"`, `spe l0: "24 KB / core (cluster-shared)"`, `uhe l0: "48 KB / core"`, `lpe l0: null`.
- Line 297: `totalL0KB = uhpTotal * 96 + dpTotal * 128 + speTotal * (24 / 9) + uheCores * 48` (comment: "SPE shares 1 L0/L1/L2 per 9-core cluster … LPE has no dedicated L0 at all").

## 8. Elementalist GPU (owned by the Elementalist thread, listed for completeness)

- "16 KB private L0-data"; "per-16-core-cluster L0 instruction"; "L0i … per 16-core cluster · unchanged this generation". GPU L0 is out of this thread's scope.

---

## Gaps and conflicts found (V1 against V2 L0 docs)

| # | V1 item | V2 status before this audit | Action |
|---|---|---|---|
| G1 | **Data L0** on SKU pages: UHP "64 KB data", DP "80 KB data" | Missing. V2 treated L0 as instruction-only. | **Carried as V1** (coordinator, Dec 18): CPU and family pages are silent, so the family-wins rule does not apply. README sizes now read 96+64 KB (UHP) and 128+80 KB (DP). |
| G2 | Name "L0 extra-LLC" (hub: "L0 extra-LL cache") | Used only in V1 quotes, not as the V2 product name | Written in README as the product name |
| G3 | Sunset Cove "DUAL-THREAD AWARE", "128KB L0 feeds both threads simultaneously" | Missing | Written in README |
| G4 | µOP cache / loop stream detector on all three L0 cores (thermal relief on UHP, power savings on UHE, dual-thread aware on DP) | Mentioned, not per core | Written per core in README |
| G5 | Fetch: "TBM 5.0 thermal-aware" (UHP), "TBM 5.0 · dual-thread" (DP), "06E resonant mesh clk" (UHE) | Missing | Written in README |
| G6 | Predictors: "indirect + cond. hybrid" (UHP), "per-thread predictor" (DP), "efficiency-tuned TAGE" (UHE) | Missing as V1 items | Written in README |
| G7 | "near-zero additional latency" | Superseded | README names the replacements: 0.2 ns at 5 GHz (UHP, DP), about 0.1 ns on V8, 0.5 ns on UHE (Francis) |
| G8 | "unique to the UHP tier" vs DP and UHE L0s on their own pages | V1 conflicts with itself | Logged, not resolved. Sizes on each core page stand (Francis Dec 16). |
| G9 | "second-level instruction buffer" (prose) vs "First-level instruction buffer" (table) | V1 conflicts with itself | Logged. V2 placement "between L1 and L2" follows the prose and the diagram. |
| G10 | "four-tier cache hierarchy" (L0, L1, L2, L3) vs bLLC "fourth tier" | V1 conflicts with itself | Logged, not resolved |
| G11 | Diagram "miss → Kache Kore™ bLLC" and "L0 96KB → L2 4MB → bLLC" skip L1 and L3 | Diagram shorthand | Logged. V2 path is L1 → L0 → L2 → L3 → bLLC per the prose. |
| G12 | 12 MB Compute Tile L3 | Superseded by 24 MB per tile (CACHES.md D3) | Replacement named in README |
| G13 | Venusmont "24 KB / core shared" | Superseded (decision D1: no L0) | Replacement named in README |
| G14 | 04A "0.35V min operating" | Superseded by the 04A/06E Vmin Ladder | Replacement named in README |
| G15 | SKU totals: data L0 left out; SPE counted as 24/9 KB per core, against "24 KB / core" | Generator inconsistency | Logged for the SKU rebuild |
| G16 | 6 LPE-only Atom SKUs (A3-533U to A3-538VXL) print "L0 (UHE, per core) 48 KB instruction buffer" while their own pages say "UHE Cores … Not present" and total L0 0 KB | Generator bug | Logged for the SKU rebuild |
| G17 | README said L0 lines "also live in L1" | Conflicts with V1 placement (L0 is behind L1) | Corrected to L2 in README |
| G18 | UHE ABB, <0.2 W gate-off, sub-ns clock gating, per-cluster DVFS | Not tied to L0 in V2 | Written in README as the circuit base of the UHE L0 |

## For Francis

Logged for him; nothing here is decided.

- **V1 self-conflicts:** G8 ("unique to the UHP tier" vs DP and UHE L0s), G9 ("second-level instruction buffer" vs "First-level instruction buffer"), G10 ("four-tier cache hierarchy" vs bLLC "fourth tier").
- **SKU generator bugs:** G15 (SKU L0 totals leave out the data L0 and count SPE as 24/9 KB per core), G16 (6 LPE-only Atom SKUs print a UHE 48 KB L0 although UHE is "Not present").
