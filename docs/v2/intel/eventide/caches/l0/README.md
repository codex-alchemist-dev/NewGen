# Eventide L0 cache

Product document for the L0 extra-LLC, the instruction-side cache across the Eventide cores that have one. Product voice. No page plan.

> **Status, Dec 18 2026:** Francis rejected all V2 proposals for now. Only his own decisions stand (marked "decided, Francis"). Every other item in this folder is **REJECTED** until he says otherwise. The verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md).

## V1 framing (verbatim)

- **Solar Eclipse (UHP):** "The 96 KB L0 extra-LLC is an additional on-core cache layer unique to the UHP tier that feeds the wide decode front-end without starving it."
- **Solar Eclipse, second framing:** "The 96 KB L0 extra-LLC is the outermost ring of the core's personal cache, serving as a second-level instruction buffer between L1 and the 4 MB L2."
- **Solar Eclipse, badge:** "8-Wide Decode Front-End"
- **Sunset Cove (DP):** "The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB."
- **Lunar Eclipse (UHE):** "48 KB L0 extra-LLC"; "6-wide decode front-end".
- **Venusmont (SPE):** "L0: 24 KB / CORE (SHARED IN CLUSTER) feeds 4-wide decode · small L0 acceptable at 4-wide rate." (V2 sets this to no L0, see Sizes.)
- **Darkmont (LPE):** no L0 in V1.

## V1 technologies carried into V2

Every V1 L0 and front-end technology is written in here. Where V2 supersedes one, the replacement is named. Quotes and pages are in V1-AUDIT.md.

| V1 technology (verbatim) | Core | V2 |
|---|---|---|
| "L0 extra-LLC" (hub: "L0 extra-LL cache") | UHP, DP, UHE | Kept as the product name |
| "96 KB / core", "128 KB / core", "48 KB / core" | UHP, DP, UHE | Kept (decided, Francis, Dec 16) |
| "second-level instruction buffer between L1 and the 4 MB L2" | UHP | Kept: L1 → L0 → L2 |
| "feeds the wide decode front-end without starving it" | UHP | Kept |
| "128KB L0 feeds both threads simultaneously" | DP | Kept |
| "µOP CACHE / LOOP STREAM DETECTOR" ("hot loops bypass decode → thermal relief during sustained workloads") | UHP | Kept |
| "µOP CACHE / LOOP STREAM DETECTOR · DUAL-THREAD AWARE" | DP | Kept |
| "µOP CACHE / LOOP STREAM DETECTOR" ("hot loops bypass decode → power savings during sustained workloads") | UHE | Kept |
| "INST FETCH · TBM 5.0 thermal-aware" | UHP | Kept |
| "INST FETCH · TBM 5.0 · dual-thread" | DP | Kept |
| "INST FETCH · 06E resonant mesh clk" | UHE | Kept |
| "BRANCH PREDICTOR · indirect + cond. hybrid" | UHP | Kept |
| "BRANCH PRED · per-thread predictor" | DP | Kept |
| "BRANCH PREDICTOR · efficiency-tuned TAGE" | UHE | Kept |
| Multi-Vt ABB, "<0.2W gate-off idle power", "sub-nanosecond clock gating", per-cluster DVFS | UHE | Kept as the circuit base of the UHE L0 |
| "near-zero additional latency" | UHP | **Superseded:** 0.2 ns hit at 5 GHz (UHP, DP); full L0 at about 0.1 ns on V8 HyperBOOST; 0.5 ns on UHE (decided, Francis) |
| "12 MB Compute Tile shared L3" (L0 miss path) | UHP, DP | **Superseded:** 24 MB per compute tile (CACHES.md D3) |
| "0.35V minimum operating" (04A) | UHP, DP | **Superseded:** Vmin Ladder on the locked nodes |
| "L0 cache 24 KB / core shared" | SPE Venusmont | **Superseded:** no L0 (decision D1) |
| "96 KB instruction + 64 KB data", "128 KB instruction + 80 KB data" (SKU pages only) | UHP, DP | Kept as V1: 64 KB data L0 on UHP, 80 KB data L0 on DP. CPU and family pages are silent, so there is no conflict and the SKU figure carries (coordinator, Dec 18) |

## Where the L0 sits

The L0 is the instruction-side tier between L1 and the private L2 on the cores that have one. It feeds the decode front-end. Hot loops are served from the µOP cache and loop stream detector behind it, so the L0 keeps the front-end supplied while the µOP cache is cold or the working set slightly exceeds L1.

## Sizes (decided, Francis, Dec 16)

| Core | Node | L0 | Notes |
|---|---|---|---|
| Solar Eclipse (UHP) | Intel 04A | 96 KB instruction + 64 KB data, private | Between L1 (256 KB) and L2 (4 MB) |
| Sunset Cove (DP) | Intel 04A | 128 KB instruction + 80 KB data, private | Largest L0 in the lineup; serves two threads |
| Lunar Eclipse (UHE) | Intel 06E | 48 KB instruction buffer, private | V1 size kept |
| Venusmont (SPE) | Intel 04A | none | Decided: no L0 |
| Darkmont (LPE) | Intel 06E | none | No L0 in V1 or V2 |

## Precedent

The L0 is a larger instruction-side store than the decoded-op caches of shipping cores. Those caches hold decoded micro-ops, not instruction bytes: Golden Cove's decoded stream buffer is about 4K entries, and Zen 4's op cache holds 6.75K ops. The Eventide L0 holds raw instruction bytes in 48 to 128 KB, so it can feed the decoder for longer code paths before L2.

Based on:
- Golden Cove decoded stream buffer, about 4K entries (Chips and Cheese, "Popping the Hood on Golden Cove").
- Zen 4 op cache, 6.75K ops (Chips and Cheese, "AMD's Zen 4 Part 1: Frontend and Execution Engine").
- Ahead branch prediction (ISCA 2025), kept on Lunar Eclipse.

## Scalable L0: cluster-banked (REJECTED, Dec 18)

Each decode cluster gets its own L0 bank, so the L0 scales with the cluster count instead of being one monolithic array. The Solar Eclipse decodes as four clusters of two; the Sunset Cove decodes as four clusters of four, split across its two threads. A bank serves the cluster that decodes from it, and cross-bank fetches cover the rare group that straddles two clusters.

## Technologies (Eventide-specific)

Items 1–4, 6 and 7 are **REJECTED** (Dec 18). Item 5 is Francis's decision and stands.

1. **Cluster-banked L0.** The L0 is split into one bank per decode cluster. Fetch reads only the bank its cluster needs. Built on the approved 4×2 clustered decode (Solar Eclipse) and the 4×4 clustered decode (Sunset Cove). Cost: a tag copy per bank and a cross-bank read on straddled groups.
2. **Steer-line L0.** The micro-BTB (proposed for Solar Eclipse as zero-bubble taken-branch steering) stores each target's L0 line index with the branch. A taken branch lands on a warm line with no bubble on hot loops. Cost: micro-BTB area and a flush on a wrong target, costlier in cycles at 10 GHz.
3. **Lookahead-fed L0.** Ahead branch prediction (kept on Lunar Eclipse: +4.4% IPC geomean, about 1.5× energy per prediction, ISCA 2025) selects the next L0 lines before fetch needs them. Cost: prediction energy, paid on every prediction.
4. **HWTD burst warm-up.** Solar Eclipse already has HWTD warming the L0 ahead of V8 windows (kept). The same mechanism extends to the Sunset Cove per thread: HWTD warms each thread's L0 partition before its next window. Cost: prefetch energy wasted when HWTD picks the wrong thread.
5. **Clean-copy repair (decided, Francis, Dec 17).** The L0 holds only clean, read-only copies of lines that also live in L2. An upset in an L0 line is repaired by refetch, so the L0 uses detect-only parity in place of ECC. This is an approved exception to the 04A ECC and scrub plan for clean read-only L0 lines. Cost: a parity bit per line, and a refetch on each detected upset.
6. **Hot-array voltage tier (06E).** On Lunar Eclipse the L0 is a hot array on the 06E assist cell, so it is the first array in the core to step down the Vmin Ladder (0.20, 0.25, 0.30 V per island). Island Sense Mesh sets the step. Cost: none beyond the approved ladder.
7. **Bank sleep under HWTD.** Individual L0 banks can sleep when their cluster is idle, under HWTD control. Body-bias wake is in the microsecond range, so bank sleep fits long idle stretches, not the gaps between V8 bursts. Cost: wake latency and lost state unless the bank keeps its contents on retention.

## Interlocks with the locked nodes

- **04A (UHP, DP):** the L0 sits on the 04A SRAM. The 04A SRAM cell size is not yet stated, so the L0 area on 04A is open.
- **06E (UHE):** the L0 is a small hot array. It uses the 06E assist cell (about 0.013 to 0.014 µm² per bit) and runs with logic at 0.2 V as a per-island target, set by the Vmin Ladder, not as a cell promise. Cell-array arithmetic only: 48 KB is about 393,000 bits, so about 0.005 mm² of bit cells before periphery, tags and ECC.
- **HWTD:** every L0 feature is gated by HWTD. Nothing in the L0 is envelope gated. The per-thread L0 hit rate is a telemetry counter (proposed on Sunset Cove) and feeds HWTD directly.

## Open items for the coordinator

- Hit latency of the 96 KB and 128 KB L0 at 10 GHz, in cycles. V1 says "near-zero additional latency"; the number is not stated.
- Cell and periphery area for the 04A L0 (the 04A SRAM cell size stays open, so no area figure is stated).
- Hit latency and bank count per core follow from the decode widths: Solar Eclipse 8 (4×2 clusters), Sunset Cove V1 10 → V2 16 (4×4 clusters, decided).
- Whether clean-copy repair replaces ECC on the L0 (item 5) or sits beside it.

## Sources

- V1: Intel/Eventide/CPU/SolarEclipse, SunsetCove, LunarEclipse, Venusmont, Darkmont; Intel/Eventide hub.
- V2: CACHES.md; FRANCIS-DECISIONS.md (CPU caches entry); cpu/architecture/solar-eclipse/v2-notes.md (I2, I3); sunset-cove/v2-notes.md (decode clusters, per-thread reservation); lunar-eclipse/v2-notes.md (ahead prediction); nodes/06E/DEC16.md; nodes/06E/LOW-VOLTAGE-0.2V.md (SRAM cells).
