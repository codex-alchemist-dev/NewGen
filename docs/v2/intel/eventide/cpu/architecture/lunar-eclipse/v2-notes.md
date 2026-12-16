# Lunar Eclipse V2 notes (UHE, Intel 06E)

Scope: the Eventide release's efficiency core. Notes only: Kept and Proposed items, V1 framing, open questions. No page plan.
V1 source: `Intel/Eventide/CPU/LunarEclipse/index.html`, read in full on main.

## V1 framing (quoted verbatim)

- Heading: "Last-generation P-core performance. E-core power consumption."
- Tagline stats: "+68% PPW vs Panther Lake LP-E"; "≥ PTL P-Core ST Performance"; "4.8 GHz Max Turbo"; "1.2W – 8W TDP Range".
- Section: "The LP Island Is First Choice, Not Fallback".
- Pipeline heading: "6-Wide Balance: Speed Without Waste". Body: "A 6-wide front-end provides enough instruction dispatch bandwidth to sustain the 4.8 GHz turbo clock target without requiring the circuit complexity … of wider designs." and "The 6-wide UHE design sits at the bend in this power curve … while avoiding the steep power escalation that comes with the 8-wide and 10-wide designs."
- Power argument: "A wider decode pipeline requires proportionally wider rename/allocate logic, a larger physical register file, and a wider issue window — each of which adds active power draw that scales super-linearly with width."
- Absences, stated as deliberate: "AVX-512 is not present on the UHE core. This is an explicit 06E efficiency tradeoff"; "AMX (Advanced Matrix Extensions) and P-SMT are absent"; "SMT None".
- Spec rows: Pipeline decode width 6-wide; L2 3 MB / core; TD dispatch priority Class 0 — First Assignment; V8 HyperBOOST Not supported.
- Cache stack: L0 48 KB / core; L1 128 KB / core; L2 3 MB / core; LP Island shared L3 8 MB; Kache Kore L4 bLLC 4 GB.
- Performance chart title: "P-Core Performance at E-Core Power"; "~4.8W · Compute Tile still off".
- Architecture callouts: "Per-Cluster Granular DVFS", "Resonant Clock Mesh (−30% clock power)", "Multi-Vt Adaptive Body Biasing", "Sub-Nanosecond Power Gating (<1ns)", "CET Shadow Stack", "LPNPU Co-Pilot Ready".

What changes under V2: the 6-wide headline, the 6-wide power argument, and the "+68%" and "P-core at E-core power" framing are rewritten around the 9-wide decode. V2 must restate them in V1's identity wording, with the new numbers.

## Kept

- **Kept: 3×3 clustered decode, 9-wide.** Skymont's published point, read in the Chips and Cheese article: "three clusters capable of decoding a total of nine instructions per cycle", each cluster "a 3-wide decoder" plus its own micro-op queue. Rename is "limited to 8 instructions per cycle", and the core is "an eight-wide out-of-order core". Gracemont was 2×3 (6-wide). Lion Cove, the P-core, is 8-wide. Snappiness comes from the latency features below, not extra width.
  - Efficiency story (rewritten from V1's 6-wide argument): V1's power-curve logic holds per cluster. Each 3-wide cluster is small, independently gated, and only as active as the instruction stream needs. A monolithic 9-wide decoder would pay the super-linear cost V1 describes. Clusters spread it.
  - Trade-off stated up front: rename/allocate and the register file must still be sized for 8 per cycle. That cost is real and is the physics item for the coordinator.
- **Kept: load address and load value prediction, domain-isolated.** Predictor state is split per security domain and flushed on switches. Precedent: Apple M2+ (address), M3+ (value). Closes SLAP/FLOP-class leaks.
- **Kept: ahead branch prediction.** +4.4% IPC geomean at ~1.5× energy per prediction (ISCA 2025).
- **Kept: memory renaming.** Store-to-load forwarding at rename. Precedent: AMD since Zen 2.

## Proposed (awaiting coordinator)

Each item gives gain, area and power cost, and precedent. Area and power are not yet sized; the coordinator weighs them. Sizing tool: CACTI 7 in docs/v2/_toolbox.

- **P1. Decode-cluster power gating.** Idle 3-wide clusters gate off, so light work runs on one cluster. Gain: lower power at the core's main working point. Cost: gate switches and control, small area; power saved outweighs leakage of the gated cluster. Precedent: per-cluster gating in Skymont's cluster layout (cluster structure per the article; gating detail not stated there, to verify).
- **P2. Cluster telemetry to HWTD.** Each decode cluster and rename group reports occupancy and temperature on the shared Island Sense sensors. Gain: HWTD sees the core at cluster granularity. Cost: sensor wiring only; sensing cost is shared HWTD telemetry under Francis's sensor rule.
- **P3. Deeper reorder buffer, 416 entries.** V1 says "OOO · efficiency-sized" with no number. Gain: more memory latency hidden at 8-wide rename. Cost: ROB area and wakeup/retire power, to size with CACTI. Precedent: Skymont 416 entries, up from 256 on Crestmont.
- **P4. Two-level branch target buffer.** A 1024-entry first-level BTB with zero-bubble taken branches, backed by an up-to-8K last-level BTB. Gain: taken branches cost no front-end bubble, which is what the clustered front end needs to stay fed. Cost: BTB SRAM area, sized with CACTI. Precedent: Skymont (1024 zero-bubble; 8K last level, up from 6K on Crestmont).
- **P5. Hardware prefetch into L2.** Stride and stream prefetchers fill the 3 MB L2 ahead of demand. Gain: fewer L2 misses on streaming and array code, which the V1 "spreadsheet recalculation" case relies on. Cost: prefetch tables and the extra L2 traffic, small area and some power on wrong-path fetches. Precedent: standard in all current Intel and AMD cores; no specific core cited yet.

## Already decided, applied to this core (no new hardware)

- L1 and L2 SRAM use the approved 06E ECC and scrub, with upset counters to HWTD telemetry.
- The core's voltage islands use the approved 06E per-island regulators and Vmin Ladder.
- Gate-off leakage stays a separate static term under the "every chip idles below 1 W" rule.

## Rulings recorded (coordinator, Dec 16)

- The 9-wide (LNEC) above the 8-wide Solar Eclipse is intended: both widths were Francis's picks. The efficiency-versus-performance gap sits in back end and clocks, not the decoder.
- L1 stays at 128 KB unless a gain is shown worth the cost.
- Scope: the no-cost rule covers reliability and security add-ons only. Core design items are weighed on gain, area, power and precedent.

## Open questions

1. Skymont retire width is not stated in the article; 16-wide retire from the earlier search summary is unconfirmed.
2. Sizing of P1 to P5 with CACTI is not yet run.

## Sources

- Chips and Cheese, "Skymont: Intel's E-cores reach for the sky" (read in full, Dec 16): https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky. Decode, rename, ROB, BTB and cache figures above come from it.
- ISCA 2025 ahead branch prediction: +4.4% IPC geomean, ~1.5× energy per prediction (from the Elementalist V2 thread).
- Apple M2/M3 load address and value prediction; AMD Zen 2 memory renaming (from the Elementalist V2 thread).

## Bolder pass (Dec 16, second round)

Every item below was checked against V1 (page text above) and the v2-docs tree. Overlaps are named, not re-proposed. Gains are not yet simulated; they are stated as the reason for the item, and each needs a gem5 or equivalent run before a number is quoted.

Precedent facts are from the Chips and Cheese Skymont article, read in full on Dec 16:
- Integer schedulers 16 → 20 entries, four schedulers with two ports each.
- Seven AGUs: three load, four store. The data cache takes two stores per cycle.
- Store-to-load forwarding 2 cycles, against Crestmont's 3 to 7.
- L1 data latency 4 cycles (a regression from 3, not copied here).
- L2 TLB 3072 → 4096 entries; L1 DTLB 48 entries.
- Branch order buffer 96 entries, covering 23% of the 416-entry ROB.
- The article does not describe clock gating or clock stretching.

- **P7. Adaptive clock stretch on LNEC clusters (extension, not new).** Solar Eclipse V2 proposes per-cluster critical-path monitors with adaptive clock stretch (its P1). LNEC would use the same mechanism on its 3×3 clusters. Gain: droop margin comes off the voltage floor, so the 0.25 V headline has more room. Cost: one replica monitor per cluster, small area. Precedent: AMD Steamroller adaptive clocking (RealWorldTech, https://www.realworldtech.com/steamroller-clocking/, read at summary level only). Physics of stretch under 3×3: to verify with the Solar Eclipse droop numbers.
- **P8. Two-cycle store-to-load forwarding and two store ports to L1D.** V1 gives no forwarding latency for LNEC. Gain: store-heavy code and short dependency chains through memory; memory renaming (kept) already removes some of these, so the gain overlaps with it. Cost: forwarding network and store-queue CAM, small to moderate area. Precedent: Skymont 2-cycle forwarding and two stores per cycle.
- **P9. L2 TLB at 4096 entries behind a 48-entry L1 DTLB.** V1 names no TLB sizes. Gain: fewer page walks for working sets near the 3 MB L2. Cost: TLB SRAM. A 4096 × 8 B array is 32 KB, below CACTI 7's 16-way range at 22 nm, so it is unsized. Precedent: Skymont (3072 → 4096 entries, 48-entry L1 DTLB).
- **P10. 96-entry branch order buffer.** Sized against the 416-entry ROB in P3; covers about 23% of the ROB. Gain: how many speculative branches can be outstanding while the ROB runs deep. Cost: BOB storage, unsized. Precedent: Skymont (96 entries; the article notes it shrank relative to Crestmont, so the depth is a choice, not a default).

Items rejected in this pass, to keep the list honest:
- A third load port per thread: that is Sunset Cove's A4 and is a DP question. LNEC is single-thread (SMT None, V1).
- Wider L1 latency or a 3-cycle L1D: a V1-sized clock question for the 4.8 GHz target; not proposed here.
- Anything that changes L2 size: the kept decision is "L2 unchanged".

Open for the coordinator:
- Gains need a simulation. gem5 is in the toolbox. Say whether to run it before the merge.
- Skymont retire width is still not stated in the article.

## Addition to kept item: envelope-aware load prediction (proposed)

Kept item: load address and load value prediction, domain-isolated (unchanged). Proposed addition, marked proposed, awaiting coordinator:

- **P11. Envelope-aware confidence threshold, set by HWTD.** The predictor's confidence threshold follows the power envelope.
  - Docked: normal threshold.
  - Battery: strict threshold, about 99% or higher confidence. Fewer predictions issue, so fewer flushes.
  - Lowest envelopes, around 0.5 W (UHE runs down to this, per Francis): predictor off, its tables power-gated. HWTD re-enables it when it detects a memory-bound phase.
- **Gain:** on battery and at low envelopes, the flush cost of a wrong prediction is removed from the power budget. The predictor only spends energy where it is accurate.
- **Cost:** per-entry confidence counters (small area); threshold logic in HWTD (negligible); power-gate switches on the predictor tables (small area); a memory-bound detector that HWTD reads to re-enable prediction (uses the shared telemetry, no new sensor claimed here, to confirm).
- **Honest answer to "is the gain worth the loss":** the gain is not simulated, so I cannot state it. The loss is a wrong-prediction flush, and that is what the strict threshold and the 0.5 W gate remove. At battery and 0.5 W the gain shrinks and the loss is cut, so the envelope gate is the mechanism that makes the trade safe in both directions. The break-even confidence per envelope needs a simulation, not a document.
- **Precedent:** the threshold-on-confidence idea is the standard way value predictors avoid mispredict cost. Specific precedent for envelope-driven gating: not yet sourced. Marked as an open item, not as precedent.
- **Memory-bound detector (V2 addition to HWTD telemetry, not V1).** A per-core stall counter in the style of top-down memory-bound analysis, fed to HWTD. It fits the sensors-everywhere rule. The V1 page names no such counter.
