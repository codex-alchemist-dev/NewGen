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

- **Kept: 3×3 clustered decode, 9-wide.** Matches Skymont's published efficiency point: three 3-wide clusters, 9-wide decode, 8-wide allocate, 16-wide retire (Intel, 2024). Gracemont's 2×3 is the 6-wide predecessor. Snappiness comes from the latency features below, not extra width.
  - Trade-off stated up front: 9-wide decode needs wider rename/allocate and a larger register file than V1's 6-wide. The power cost is the one V1 argued against. Clustering is the answer offered. Physics check pending (see Open questions).
- **Kept: load address and load value prediction, domain-isolated.** Predictor state is split per security domain and flushed on switches. Precedent: Apple M2+ (address), M3+ (value). Closes SLAP/FLOP-class leaks.
- **Kept: ahead branch prediction.** +4.4% IPC geomean at ~1.5× energy per prediction (ISCA 2025).
- **Kept: memory renaming.** Store-to-load forwarding at rename. Precedent: AMD since Zen 2.

## Proposed (awaiting coordinator)

Each addition lists its cost. None is zero-cost.

- **P1. Decode-cluster power gating.** Idle 3-wide clusters gate off, so light workloads run on one cluster. Gain: lower power at light load, the core's main working point. Cost: gate switches and their control, small area, to be sized.
- **P2. Cluster telemetry to HWTD.** Each decode cluster and rename group reports occupancy and temperature on the shared Island Sense sensors. Gain: HWTD sees the core at cluster granularity. Cost: sensor wiring only; sensing cost is shared HWTD telemetry under Francis's sensor rule.

## Already decided, applied to this core (no new hardware)

- L1 and L2 SRAM use the approved 06E ECC and scrub, with upset counters to HWTD telemetry.
- The core's voltage islands use the approved 06E per-island regulators and Vmin Ladder.
- Gate-off leakage stays a separate static term under the "every chip idles below 1 W" rule.

## Open questions

1. **Ladder inversion.** Kept LNEC is 9-wide (3×3). Kept Solar Eclipse is 8-wide (4×2). The efficiency core would out-decode the UHP core. The Elementalist ladder reads "SPE 4, Solar Eclipse 8, LNEC 9, DP 16". Intended?
2. **L1 size.** FRANCIS-DECISIONS sets L1 for UHP (256 KB) and DP (512 KB) but not LNEC. V1 says 128 KB. Which applies?
3. **Skymont figures.** The 9-wide decode and 8/16 allocate/retire are from search summaries, not yet read in the source article. To confirm before the figures go into any node.

## Sources

- Chips and Cheese, "Skymont: Intel's E-cores reach for the sky": https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky (to read in full).
- ISCA 2025 ahead branch prediction: +4.4% IPC geomean, ~1.5× energy per prediction (from the Elementalist V2 thread).
- Apple M2/M3 load address and value prediction; AMD Zen 2 memory renaming (from the Elementalist V2 thread).
