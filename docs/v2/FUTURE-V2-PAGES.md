# Future V2 pages — notes from threads
Kept by the coordinator. Every note a thread sends about a future V2 page goes here, grouped by page. Dropped ideas are removed.

## Lunar Eclipse V2 (LNEC V2) — Intel/Eventide/CPU/LunarEclipse
- Decode: 3×3 clustered decode, 9-wide (Dom-tron, Dec 15; revised from 4×3). Efficiency comes first, then IPC and snappiness. Snappiness comes from latency features (value/address prediction, memory renaming, ahead prediction, µop cache), not from width. Rewrite V1's claim that "wider decode costs super-linear power": Skymont ships 3×3 at E-core power.
- Kept: load address + load value prediction, domain-isolated (per-domain predictor state, flushed on switch, against SLAP/FLOP-style leaks; Apple M2/M3 precedent).
- Kept: ahead branch prediction (ISCA 2025, +4.4% IPC geomean, ~1.5× energy per prediction).
- Kept: memory renaming (AMD since Zen 2).
- Identity: LNEC = elite power efficiency. Its efficiency edge over DP now lives in the back end (ROB, ports, SMT), not in decode width.

## Sunset Cove (DP core) V2
- Decode: 4×4 clustered decode, 16-wide, with clusters split across its 2 SMT threads (8-wide per thread) (Dom-tron, Dec 15; chosen while LNEC was 4×3, and kept). Identity: raw IPC.
- V1 for reference: 10-wide, 720-entry ROB, 20 ports, 2-thread SMT.

## Solar Eclipse (UHP) V2
- Decode: keeps 8-wide total, restructured as 4×2 clustered decode (Dom-tron, Dec 15). Rationale: short timing paths suit its 10 GHz burst, and it gets four taken-branch steers per clock. Speculative, and it leans on the branch predictor. Identity: frequency king.

## Venusmont (SPE) V2
- Stays monolithic 4-wide (density first).

## Arctic Wolf (LPE core; formerly Darkmont)
- Unchanged (rebinned Panther Lake E-core).

## CPU decode ladder (final, Dec 15)
- SPE 4, Solar Eclipse 8 (4×2), LNEC 9 (3×3), DP 16 (4×4). DP stops at 16: a 5th cluster buys little, and 4 taken-branch predictions per clock already exceeds Zen 5 (2) and Skymont (3).

## Druid V2 (GPU)
- Shares the Xe5 compile and IPC work from Elementalist V2: Thread Director shader-compile class on Arctic Wolf (LPE) cores, and one ISA shared with Elementalist. See the notes doc https://claude.ai/artifact/JAorWjUo6R6KrQ1BhoUSHA

## Arctic Wolf (LPE core)
- Dom-tron has a private "compile-friendly Arctic Wolf additions" idea, still to be discussed with the coordinator.
- Arctic Wolf is the Eventide LPE core, rebuilt on 06E (Francis, Dec 16). Keep the V1 Darkmont rebin identity; the Skymont 9-wide figure is Skymont's, not sourced for this core.

## Related logs
- Ceraluminesium V2: /mnt/project-files/ceraluminesium/CERALUMINESIUM-V2-DECISIONS.md
- Elementalist V2: https://claude.ai/artifact/JAorWjUo6R6KrQ1BhoUSHA

## Intel Graphics Driver V2 (own page under Intel, NOT under Eventide)
- Long-running thread: "Design the Intel graphics driver V2". Eventide, Elementalist and Druid will reference it heavily, and the coordinator relays relevant progress between them. Details wait until the page actually starts (Dom-tron).
- Pillars (Dom-tron, Dec 15): a platform-agnostic core driver with per-platform optimization and packaging; open source under strong copyleft, so it can be shared ethically with Mesa; truly novel, forward-facing tech; leads the industry with many firsts (a "CUDA moment", but open).
- Framing caution: open GPU drivers already exist (Mesa, the AMD and Intel Linux stacks, the IGC compiler). The accurate "first" is likely one open copyleft core shipped across Windows and Linux by a major vendor.

## SKU pages (Eventide, Dec 16)
- DSA (Data Streaming Accelerator) is on every SKU (Francis, card, Dec 16 20:26 PH). SKU pages must list DSA on all SKUs, not only the X-series Xeon. Source: Venusmont 4 V2 notes, P6 (docs/v2/intel/eventide/cpu/architecture/venusmont-4/v2-notes.md).

## CPU graphs: shape notes (Francis, Dec 16 20:48 PH, from the Sunset Cove thread)

Shape only. No numbers. Coordinator physics note: the SPE line stays near-linear, because it adds dense cores at efficient voltage, while the other lines bend over. So SPE pulls away at the top end; it is not literally exponential.

- **Single-thread performance and perf per watt:** UHE is the dark horse. UHP is the top performer.
- **Multi-thread perf per watt:** UHE dominates the low end. DP (SMT) is the strongest across the middle, even with SPE running. SPE takes over at the top end of the watt range.

## ISA baseline and SKU pages (Francis, Dec 16 20:53 PH, via Sunset Cove thread)
- Every Eventide core gets APX plus AVX10.2 with full 512-bit vectors (the Nova Lake ISA baseline). Decided for both Sunset Cove builds; applies to every Eventide core.
- The X9-599HKX SKU page line "AVX-512 (UHP/DP only)" must change to reflect 512-bit on every core. The V1 conflict is superseded by this V2 decision.
- Precedent cited: Intel's Nov 2025 confirmation of AVX10.2 and APX for Nova Lake.
