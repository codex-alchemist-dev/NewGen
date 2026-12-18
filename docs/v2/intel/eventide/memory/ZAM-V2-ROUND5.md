# ZAM memory tile V2: round 5, the refresh figure traced, and active-mode figures (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - §1.4 per-family idle excludes patrol scrub. With scrub (round 6 §4) X9 is 7.3 mW. The 85 °C figures are in round 7 §3, conditional per round 8.
> - §4's 70% In-Stack Decode bank-time cap does not bind: decode is power-bound (~a quarter of internal bank time).

Status: PROPOSED. Docs only. Nothing here is decided. Francis decides.
The coordinator accepted round 4's 0.81 mW per stack stretch floor. This round (1) traces the decided 0.161 W per stack and proposes a corrected figure beside it, for Francis, and (2) adds active-mode figures beyond pJ/bit: latency per access class, row-hit behaviour under Z1 and Z5, and QoS between GPU, NPU and 2DKR.

## 1. Where 0.161 W per stack came from

### 1.1 Trace (git history on `v2-docs`)
| Step | Commit / PR | Date | What it set |
|---|---|---|---|
| Origin | commit `447600e` "Eventide X9 floorplan V2: parametric model, candidates A/B, HotSpot maps" (floorplan thread) | Dec 14 | `scenarios_x9.json` → `memory_energy`: `stack_selfrefresh_W: 0.08`, `stack_idle_W: 0.4`, `dram_pJ_per_bit: 2.0`, for an **"HBM4E-class"** stack. No basis is given for 0.08 W: no retention interval, no temperature, no split. |
| Scaled | commit `8a9e67b`, PR #213 "Eventide X9 round 14: B6c table aligned with rulings (ZAM 2 TB, PSM EGP)" | Dec 15 | "idle/self-refresh scaled with capacity, 128 GB basis x2.0 for 256 GB/stack (2 TB); was x1.258 for 161 GB" → **0.161 W**, idle 0.80 W. |
| Recorded | PR #327 (memory NOTES) | Dec 16 | Copied as "V2 notes give ZAM self-refresh 0.161 W per stack". |
| Retention decided | Francis card, Dec 16 | Dec 16 | 06E-M cells, ≥10× JEDEC (≥640 ms), plus active power-down. |

### 1.2 What it is
- **It is an all-in number.** One value covers refresh plus every self-refresh periphery cost. It is not refresh only.
- **Its basis is commodity HBM-class DRAM**, at the commodity refresh window (64 ms class), with no temperature stated. It was set two days **before** 06E-M and the 640 ms retention were decided, and was never updated for them. It was scaled linearly with capacity, which treats the periphery as if it grew with gigabytes (it grows with the number of dies).
- Plausibility check against the LPDDR5 anchor of round 4 (Micron MT62F512M32D1, IDD6): 0.08 W per 128 GB is 0.63 mW per GB. Commodity self-refresh is 0.77 mW per GB at 25 °C and 1.23 at 45 °C. **So 0.161 W is a fair commodity figure at roughly room temperature, and does not credit 06E-M.**

### 1.3 Proposed corrected figure, for Francis (the decided figure stays until he picks)
Method: LPDDR5 IDD6 per GB, minus the temperature-flat floor (about 0.31 mW per GB on the 1.8 V generator rail), gives refresh at the commodity window. Divide by 10 for 06E-M's decided ≥10× retention. Add the floor per stack (8 dies) from round 4.

| Temperature | Refresh, 256 GB stack, flat 640 ms | Floor (base 4.9 / stretch 0.81 mW) | **Corrected all-in per stack** | X9 (8 stacks) | Decided figure |
|---|---|---|---|---|---|
| 25 °C | 11.9 mW | 4.9 | **16.8 mW** | 134 mW | 161 mW per stack, 1,288 mW X9, no temperature |
| ≤45 °C | 23.5 mW | 4.9 | **28.4 mW** | 228 mW | ″ |
| 65 °C | 65.0 mW | 4.9 | **69.9 mW** | 559 mW | ″ |
| 85 °C (datasheet max, not typical) | 248 mW | 4.9 | **253 mW** | 2,022 mW | ″ |

- **Proposal:** replace the single 0.161 W with a split figure: **refresh 0.092 mW per GB at 640 ms and ≤45 °C (doubling-ish with temperature per the table), plus a floor per stack (4.9 mW base, 0.81 mW stretch)**. The headline idle figure at ≤45 °C becomes **28 mW per 256 GB stack (all-in, flat 640 ms)**, about 5.7× below 0.161 W.
- The decided 0.161 W sits between the corrected 65 °C and 85 °C rows. So it is not wrong as a warm figure. It is missing the temperature and the 06E-M credit.
- The floorplan's thermal results do not move, since self-refresh only appears in its idle cases.

### 1.4 Per-family idle with the corrected refresh basis (≤45 °C; Z6 8× and Z7 from round 3)
| SKU | Flat 640 ms refresh | Z6 + Z7 refresh | Total, base floor | Rated floor | **Stretch floor** |
|---|---|---|---|---|---|
| C3 / C9 | 2.9 / 6.6 mW | 0.09 mW | 9.9 mW | 5.1 mW | **1.7 mW** |
| U3 | 5.9 mW | 0.18 mW | 10.0 mW | 5.2 mW | **1.8 mW** |
| U7 | 23.5 mW | 0.18 mW | 19.8 mW | 10.2 mW | **3.4 mW** |
| U9 | 47.1 mW | 0.18 mW | 29.6 mW | 15.2 mW | **5.0 mW** |
| X7 | 94.2 mW | 0.74 mW | 30.1 mW | 15.7 mW | **5.6 mW** |
| X9 | 188 mW | 0.74 mW | 39.9 mW | 20.7 mW | **7.2 mW** |

With the corrected basis, the floor is the larger share on every family. X9's 2 TB idles at about **7.2 mW** at the stretch floor.

## 2. Latency per access class (model)
Basis: commodity DRAM timings (tRCD ≈ tCL ≈ tRP ≈ 14 ns); V1's FOveros signalling "<2 ns" each way; controller queue and schedule 5 ns; base-die pipeline 6 ns (ECC 1, XTS decrypt 3, decompress 2); data burst 2 ns. Unloaded, measured at the requesting tile.

| Access class | Path | Unloaded latency | With Z5 Near Rows (array time −50%) |
|---|---|---|---|
| Kache Kore hit (reference) | V1 SKU pages | 9 ns (12 ns on Core 500) | — |
| ZAM row hit (row already open) | fabric 2 + MC 5 + tCL 14 + burst 2 + base die 6 + fabric 2 | **31 ns** | **24 ns** |
| ZAM row closed (bank idle) | + tRCD 14 | **45 ns** | **31 ns** |
| ZAM row conflict (other row open) | + tRP 14 | **59 ns** | **38 ns** |
| External DRAM (third controller), row closed | commodity DDR6 path, off package | ~60–80 ns (model) | — |
| External DRAM after P1 hand-off cut | + rail restore and PLL lock | ≤2 µs on the first access, then as above | — |

- Loaded latency (model, single class, no QoS): queueing adds about 1.5× at the median and 3× at p99 at 80% bandwidth use. Section 4 caps this for the latency and real-time classes.
- V1's page line "raw access latency is approximately 40% higher than GDDR7" stays as the general statement. These figures are the per-class detail under it. Z5 only speeds rows that HWTD pins.

## 3. Row-hit behaviour under Z1 (mini-rows) and Z5 (near rows) (model)
| Traffic class | Typical row-hit ratio (literature range, recalled) | Activation mode | Effect |
|---|---|---|---|
| GPU texture / RT streaming | 70–90% | Full 1 KB page | Unchanged. Z1 is not used for streams. |
| XMX5 / NPU weight streaming, In-Stack Decode | >95% | Full page | Unchanged. Activation is fully amortized. |
| 2DKR scanout | >95% (sequential) | Full page | Unchanged. |
| CPU cache-line fills that miss Kache | 20–50% | Z1 128 B mini-row | Row hits fall (smaller rows) but each miss costs 3.3× less activation energy (0.45 → 0.135 pJ/bit, round 3). |
| CPU fills on HWTD-pinned Z5 near rows | n/a | Near segment | Array time −50% on hit, closed and conflict. |

- **Z5 coverage.** The near segment is 1/8 of each bank: 4 GB on C3 (32 GB), 256 GB on X9. That is far more than a CPU's hot set that misses Kache.
- **CPU effect.** If 90% of latency-critical Kache misses land on pinned near rows, average CPU ZAM latency in the closed-row class goes from 45 ns to 0.9 × 31 + 0.1 × 45 ≈ **32 ns (−28%)**.
- **Cost.** Tiered-Latency DRAM (HPCA 2013, recalled) reported about 3% die area for the isolation transistors. Pinning uses the P3 telemetry and the P4 migration engine; no new block.

## 4. QoS between GPU, NPU, 2DKR and the rest (PROPOSED)
V1 gives the base: "prioritises requests based on source tile and workload class: GPU texture fetches get bandwidth priority; CPU cache-line fills get latency priority", fed by the HWTD's classification. V2 makes it four classes with figures. HWTD sets the weights in the V1 10–100 ns decision class.

| Class | Who | Rule | Figure (X9 at 42 TB/s; scales by stack count) |
|---|---|---|---|
| 0, real time | 2DKR scanout, display engine, Klangkerne audio | Reserved bandwidth plus a deadline; may preempt between bursts | Reserve **0.25 TB/s** (0.6%). Worst-case line fetch at the controller **≤100 ns** (one row cycle plus queue). Four 8K120 HDR outputs need about 64 GB/s, so the reserve has about 4× headroom. |
| 1, latency | CPU fills, HWTD, coherence traffic, page-table walks | Strict priority over classes 2 and 3, rate-capped | Cap **20%** of bandwidth so it can never starve streams; p99 at the controller **≤150 ns** at 80% total load. |
| 2, bandwidth | Elementalist GPU, XMX5 weight streams, HNPU prefill, In-Stack Decode bank time | Weighted fair share; HWTD sets GPU : NPU weights from its classification | Default weights follow the active workload (for example 3 : 1 in a game, 1 : 3 during local AI). In-Stack Decode is capped at **70% of bank time** while class 0 or 1 traffic exists in that stack. |
| 3, background | P4 page migration, scrub, DirectStorage staging, Z6 re-bin demotions | Idle slots only, with a minimum | Minimum **1%** so background work always progresses. |

- **2DKR in low-power states.** When the 3D GPU tiles are power-gated (V1: 2DKR "lets 3D GPU tiles power down entirely at idle"), class 0 is the only active streaming class. HWTD can then run ZAM at its lowest DVFS step, as long as the class 0 reserve holds.
- **Arbitration cost:** about 1 ns added in the controller pipeline. No new tile.
- Base for the NPU numbers: HNPU round 2 asks for a 1 TB/s ZAM port (0.25 TB/s on battery). Under class 2 weights, 1 TB/s is 2.4% of X9's 42 TB/s, so it fits with large margin.

## 5. Open questions (for Francis's morning list)
1. Replace the decided 0.161 W per stack (all-in, commodity basis, no temperature) with the split figure: refresh 0.092 mW per GB at 640 ms and ≤45 °C, plus a floor per stack? The headline would be 28 mW per stack all-in.
2. QoS: four classes with a 0.25 TB/s real-time reserve and a 20% latency-class cap?
3. In-Stack Decode bank-time cap of 70% when other traffic is present?
4. Z5 near segment at 1/8 of each bank (about 3% die area)?

## Sources
- Git history on `v2-docs`: commits `447600e`, `8a9e67b` (PR #213), PR #327.
- Micron MT62F512M32D1 LPDDR5 datasheet, Table 16 (as in round 4).
- V1 `Intel/Eventide/Tile/ZAM/` (controller scheduling and coherency lines) and the V1 SKU pages (Kache latency).
