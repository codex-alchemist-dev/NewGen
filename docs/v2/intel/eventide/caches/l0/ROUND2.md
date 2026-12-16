# Eventide L0 cache, round 2

Deeper set of L0 technologies, matching the depth of the Kache Kore set. Each item: what it does, benefit, cost, precedent, and V1 status. V1 is checked first; anything V1 already has is marked and not re-proposed. Proposals for the coordinator to turn into decisions. Product voice.

## Summary

| # | Technology | V1 status | Core | Verdict |
|---|---|---|---|---|
| Q1 | Hybrid byte and µOP lines | Extends V1 µOP cache | UHP, DP | Proposal |
| Q2 | Trace capture across taken branches | New | UHP, DP | Proposal |
| Q3 | Way prediction | New | UHE, DP | Proposal (energy) |
| Q4 | Compressed L0 storage | New | UHE | Proposal, needs decode latency check |
| Q5 | Per-thread L0 partitions, SMT2 and SMT4 | SMT2 kept (reservation); SMT4 not in V1 | DP | Kept for SMT2; SMT4 open |
| Q6 | Profile-hint L0 prefetch | Extends AFFINITY profiles and kept I3 | All with L0 | Proposal |
| Q7 | Near-threshold bitlines for the L0 | Extends 06E assist cell | UHE | Proposal |
| Q8 | Domain tags and flush on switch | New | All with L0 | Proposal |
| Q9 | Self-test under HWTD | New | All with L0 | Proposal |
| Q10 | Spare rows on L0 arrays | New | All with L0 | Open: conflicts with the no-area-cost rule |
| Q11 | 04A cell option for L0 | Open | UHP, DP | Open (cell size unstated) |
| — | Steer-line L0 (zero-bubble taken branches) | Kept (Solar I2, Lunar P4) | — | Not re-proposed |
| — | Clean-copy repair | Decided Dec 17 | — | Not re-proposed |

## V1 status checks

- µOP cache and loop stream detector: V1 on Solar Eclipse, Sunset Cove and Lunar Eclipse. "Once the processor identifies a hot loop, it begins serving the decoded µOPs from the µOP cache."
- AFFINITY profiles: "Monitor instruction mix, branch behavior, and memory access profiles for every runnable" (V1 HWTD page).
- Sunset Cove: "128 KB L0 feeds both threads simultaneously." Per-thread minimum reservation on every shared structure, including L0 ports, is a decided ruling.
- Venusmont: "Venusmont is deeply aware of its domain." This is a power domain, not a security domain.
- SMT: V1 Sunset Cove is 2 threads. Searched every SKU and family page for SMT4 or four threads: no match. The SMT4 build on Core i500 that the coordinator mentions is not in V1 pages. Needs a source.

## Q1. Hybrid byte and µOP lines (extends V1 µOP cache)

- **What it does.** Each L0 line keeps the raw instruction bytes and a pointer to any pre-decoded µOPs for the same bytes. A hot line is served decoded; a cold line is decoded on the fly and filled.
- **Benefit.** The decode stage is skipped on hot code without a second, separate µOP store. Hot loops and cold code share one array.
- **Cost.** Line size grows with the µOP pointers. Decoder and µOP cache must agree on invalidation.
- **Precedent.** Pentium 4 trace cache stored decoded µOPs in the fetch path (Rotenberg, Bennett and Smith, MICRO 1996). Zen 4 op cache, 6.75K ops (Chips and Cheese). Golden Cove decoded stream buffer, about 4K entries.

## Q2. Trace capture across taken branches (new)

- **What it does.** The L0 stores a trace of up to a fixed number of basic blocks in the order they executed, following taken branches. Fetch reads one trace line instead of several steering steps.
- **Benefit.** One fetch covers several taken branches. Pairs with the four taken-branch steers per clock on Solar Eclipse.
- **Cost.** Traces duplicate code that appears in several paths. Partial hits and trace-fill logic add area. A trace that leaves its path flushes.
- **Precedent.** Rotenberg, Bennett and Smith, "Trace Cache: A Low Latency Approach to High Bandwidth Instruction Fetching," MICRO 1996.

## Q3. Way prediction (new)

- **What it does.** The L0 predicts which way holds the line and reads only that way.
- **Benefit.** Each L0 access reads one way instead of all. Energy per access falls, most on the 48 KB UHE L0.
- **Cost.** A wrong prediction costs a cycle. At 10 GHz that cycle matters, so the proposal targets UHE and DP, not UHP.
- **Precedent.** Inoue et al., way-predicting set-associative cache with speculative way selection (ISLPED 1999; IEICE E83-C).

## Q4. Compressed L0 storage (new)

- **What it does.** The L0 stores compressed lines and expands them on fetch, so the same bytes fit in fewer bits.
- **Benefit.** More instructions per KB on the 48 KB UHE L0.
- **Cost.** Decompression sits on the fetch path. At UHP clocks it is too slow; the proposal is UHE only. Compressed lines need a size tag.
- **Precedent.** Base-Delta-Immediate compression, Pekhimenko et al., PACT 2012, for data caches. The instruction-side version is an extension of that work, not a shipped product.

## Q5. Per-thread L0 partitions, SMT2 and SMT4 (SMT2 kept, SMT4 open)

- **SMT2 (kept).** The Sunset Cove ruling reserves a per-thread minimum in every shared structure, including L0 ports. No new proposal here.
- **SMT4 (open).** If the Core i500 SMT4 build is confirmed, the L0 needs four partitions. Cost: each partition is smaller, so thread-private hit rate falls as thread count rises. Needs a source before a decision.
- **Security tie-in.** Partitions are also the isolation boundary in Q8.

## Q6. Profile-hint L0 prefetch (extends AFFINITY profiles and kept I3)

- **What it does.** A title or workload profile, already monitored under AFFINITY, names the code regions that will run next. HWTD prefetches those L0 lines ahead of the thread reaching them. Round 1 kept HWTD warming for V8 windows (I3); this extends the same hint path to every profile.
- **Benefit.** Cold-start L0 misses fall on repeated workloads such as a game level reloaded or a codec restarted.
- **Cost.** Prefetch energy wasted when the profile is wrong. Profile storage per title.
- **Precedent.** Software prefetch hints (Intel PREFETCH instructions, long-standing). AFFINITY profile system already in V1.

## Q7. Near-threshold bitlines for the UHE L0 (extends 06E assist cell)

- **What it does.** The UHE L0 bitlines swing a smaller voltage and use low-swing sense amplifiers, so each read moves less charge. This is added to the 06E assist cell, not a replacement for it.
- **Benefit.** Lower read energy on the hot L0 at 0.2 V. Pairs with the per-island Vmin Ladder.
- **Cost.** Sense amplifiers are slower and need more margin. Low swing adds noise sensitivity, which the parity-plus-refetch repair (decided) covers.
- **Precedent.** Intel's wide-range IA-32 processor, 280 mV to 1.2 V in 32 nm (Jain et al., ISSCC 2012). Near-threshold logic and SRAM are the reference point.

## Q8. Domain tags and flush on switch (new)

- **What it does.** Each L0 line carries a domain tag (process or VM). A switch flushes or partitions the L0 by domain, so one domain's fetch history cannot be read by another.
- **Benefit.** Closes instruction-side timing channels across domains. Works with the TME-MK memory protection V1 already has.
- **Cost.** A flush forces refetch after each switch. Partitioning cuts effective L0 size per domain.
- **Precedent.** DAWG, "Defense Against Cache Timing Attacks in Speculative Execution Processors" (Kiriansky et al., MICRO 2018), which partitions cache ways by domain.

## Q9. Self-test under HWTD (new)

- **What it does.** When a cluster is idle, HWTD runs a short array march test on its L0 bank and reports upset and fault counts.
- **Benefit.** Finds stuck bits before they reach a running thread. Uses the upset counters already approved as HWTD telemetry.
- **Cost.** Test time during idle; zero cost while busy. Test patterns need a small controller.
- **Precedent.** Built-in self-test on large SRAM arrays is standard in production. Not cited to a specific paper.

## Q10. Spare rows on L0 arrays (open, conflicts with the rule)

- **What it does.** Each L0 bank carries a few spare rows that replace failed rows found by Q9.
- **Benefit.** Repairs a fault in place instead of disabling the bank.
- **Cost.** Spare rows cost area on the L0. Francis's reliability rule says nothing that costs meaningful area; spare rows are a direct area cost, so this needs his decision.
- **Precedent.** Row and column redundancy on large SRAM arrays, standard in production.

## Q11. 04A cell option for the L0 (open)

- The 04A SRAM cell size is not stated. The UHP and DP L0 (96 KB and 128 KB) sit on it. Options: the standard 04A hot-tier cell, or an assist-cell variant like 06E. Area and access time cannot be set until the cell size is set. Needs the coordinator's 04A cell decision first.

## Not re-proposed

- **Steer-line L0 (zero-bubble taken branches).** Kept: Solar Eclipse I2 (micro-BTB) and Lunar Eclipse P4 (two-level BTB).
- **Clean-copy repair (parity plus refetch).** Decided Dec 17. Approved exception to the 04A ECC and scrub plan for clean L0 lines.
- **Per-thread reservation.** Decided in the Sunset Cove ruling.

## Open items for the coordinator

- Source for the SMT4 build on Core i500 (Q5). Not found in V1.
- 04A cell size (Q11), needed before any L0 area or timing figure.
- Whether Q10 spare rows are allowed under the rule that nothing costs meaningful area.
- Latency of way prediction at 10 GHz (Q3) and decompression at 10 GHz (Q4). Not sized.

## Sources

- Rotenberg, Bennett, Smith, "Trace Cache: A Low Latency Approach to High Bandwidth Instruction Fetching," MICRO 1996.
- Inoue et al., way-predicting set-associative cache, ISLPED 1999 (IEICE E83-C).
- Pekhimenko et al., "Base-Delta-Immediate Compression," PACT 2012.
- Kiriansky et al., "DAWG: A Defense Against Cache Timing Attacks in Speculative Execution Processors," MICRO 2018.
- Jain et al., "A 280mV-to-1.2V Wide-Operating-Range IA-32 Processor in 32nm CMOS," ISSCC 2012.
- V1: Intel/Eventide CPU pages (Solar Eclipse, Sunset Cove, Lunar Eclipse, Venusmont, Darkmont), HWTD page, SKU and family pages.
- V2: cpu/architecture/solar-eclipse/v2-notes.md (I2, I3), sunset-cove/v2-notes.md (per-thread reservation), lunar-eclipse/v2-notes.md (P4); nodes/06E/DEC16.md, LOW-VOLTAGE-0.2V.md.
