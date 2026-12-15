# 01 · CPU cores (Solar Eclipse, Sunset Cove, Venusmont, Lunar Eclipse, Darkmont)

Overnight research dossier. Product research, not page content. Internal labels: **G** = grounded in shipped silicon or peer-reviewed results, **S** = NewGen speculation (what must come true is stated).

## V1 baseline (read from main @ e240fba, quoted where wording matters)

| Core | Class / TD class | V1 key specs |
|---|---|---|
| Solar Eclipse (UHP, 04A) | "Class 1 — Frequency-Bound" | 8-wide decode, "streamlined" OoO, no SMT "by design", 96 KB L0 "extra-LLC", 256 KB L1, 4 MB L2, 2.4 / 6.0 GHz (TBM 5.0), **V8 HyperBOOST "10 GHz effective"**, firing order 1-4-6-3-8-5-7-2, "8–40 ms / cycle window", Ford powertrain thermal collab, "External PSU + Cooler Required", Unleashed only. ISA: AVX-512, AMX, VNNI2, TSX-NI, CET, ENQCMD, CLDEMOTE. vs PTL: +67% clock, +18% IPC, +210% ST burst. |
| Sunset Cove (DP, 04A) | "Class 2 — IPC-Bound MT" | 10-wide, 720 ROB, 20 ports, **P-SMT 2T with disjoint port allocation** ("no inter-thread contention"), 128 KB L0, 256 KB L1, 6 MB L2, 2.1 / 5.2 GHz. vs PTL: +38% IPC, +92% MT, +44% perf/W. |
| Venusmont (SPE, 04A) | "Class 3 — Parallel Density" | "Nine cores fit where one used to stand", 4-wide, 24 KB L0, 128 KB cluster L1 + 2 MB L2 per 9-core cluster, 1.8 / 3.6 GHz, full-width AVX-512 + VNNI2, AMX struck, 288+ cores in X500, <1 ns per-core gating. |
| Lunar Eclipse (UHE, 06E) | "Class 0 — First Assignment" | 6-wide, 48 KB L0, 128 KB L1, 3 MB L2, 8 MB LP-Island L3, 1.6 / 4.8 GHz, 1.2–8 W, resonant clock mesh (−30% clock power), multi-Vt ABB, per-cluster DVFS. AVX-512/AMX/P-SMT struck ("06E efficiency tradeoff"). |
| Darkmont (LPE, 06E) | background | PTL E-core **rebin** (architecture unchanged), −80 mV certified bin, 0.18 W/core, 0.8 / 3.0 GHz, 1 MB L2 per 4-core cluster, 128 KB cluster L1, sub-µW idle/cluster. |

Shared: L3 "12 MB / tile · 48 MB total" on compute tile (floorplan thread since uses 24 MB, Francis rule), Kache Kore 4 GB L4 via FOveros 2.0.

**Already kept in V2 work (NOT re-proposed here):** LNEC 3×3 clustered decode 9-wide, domain-isolated load address + value prediction, ahead branch prediction, memory renaming; Solar Eclipse 8-wide as 4×2 clusters; Sunset Cove 4×4 clustered 16-wide split across SMT threads; Venusmont 4-wide and Darkmont unchanged; shader compiles as an HWTD job class on Darkmont.

## Industry and research scan (2023–2026)

| Item | What it is | Numbers | Link |
|---|---|---|---|
| Nova Lake ISA uniformity | Intel brings AVX-512 back to client on **both** Coyote Cove P and Arctic Wolf E cores because hybrid migration needs identical ISA; AVX10.2 + APX confirmed | — | [TPU Jul 2026](https://www.techpowerup.com/350572/intel-nova-lake-to-feature-avx-512-on-both-p-cores-and-e-cores?cp=2), [TPU Nov 2025](https://www.techpowerup.com/342881/intel-officially-confirms-avx10-2-and-apx-support-in-nova-lake) |
| Zen 6 | N2, 12-core CCD / 48 MB L3, Zen 6c 32-core / 128 MB, SMT kept | ~20% IPC (enterprise), 31% (AI) per AMD | [TPU Zen 6 deep dive](https://www.techpowerup.com/review/amd-zen-6-technical-deep-dive/single-page.html) |
| Constable (ETH + Intel, ISCA 2024) | Eliminates execution of "likely-stable" loads; tracks source-register writes and snoops | +5.1% avg (up to 31%), **+8.8% with 2-way SMT**, −3.4% core dynamic power, 12.4 KB/core | [arXiv 2406.18786](https://arxiv.org/html/2406.18786v1) |
| SHADOW (MICRO 2025) | Asymmetric SMT: OoO threads + in-order threads on one core; InO threads bypass rename/ROB via FIFOs | ~1.33× avg, up to 3.16×; ~1% area/power (McPAT) | [SHADOW](https://tyler-utah.github.io/files/markdown/shadow.md) |
| Superscalar Loop Processors (ETH, arXiv Nov 2026) | Build dataflow schedule on first loop iteration, then each FU cluster replays with no front-end | 4.4× on LA kernels (tiny core), 92–95% of ideal FPU use | [arXiv 2611.01904](https://arxiv.org/pdf/2611.01904) |
| LLBP / LLBP-X (MICRO 2024, HPCA 2026) | 2nd-level TAGE pattern store, context-prefetched | −12% MPKI, only ~1% IPC (515 KB) | [LLBP-X](https://dhschall.github.io/assets/pdf/LLBP_X_HPCA26.pdf) |
| Bullseye (CBP 2025) | Perceptron takeover of hard-to-predict branches | −1.4% MPKI | [arXiv 2506.06773](https://arxiv.org/pdf/2506.06773) |
| Intel resilient core (Bowman et al., ISSCC 2010 / JSSC 2011) | Timing-error detection + instruction replay removes voltage/frequency guardband | reported 41% throughput at equal energy or 22% energy at equal throughput (45 nm) | [record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........a0c382d60c28f537d7be93fbcf23dea8) |
| Carbon (Intel, ISCA 2007) / ADM (ASPLOS 2010) | Hardware task queues; asynchronous direct messages between cores | ADM beats Carbon by up to 70% when runtime tailors policy | [ADM](https://web.stanford.edu/~kozyraki/publication/2010-adm-asplos) |
| Inter-core prefetching (Kamruzzaman/Swanson/Tullsen, ASPLOS 2011) | Helper core pre-warms caches, then thread migrates into it | (reported ~30–60% speedups on memory-bound code) | known precedent, link to add |
| Claremont NTV IA-32 (Intel, ISSCC 2012) | Near-threshold x86 core at ~280 mV | ~4.7× energy efficiency vs nominal | known precedent |

Takeaway: branch prediction is saturating (LLBP-class gains ~1%), so V2 CPU gains should come from **thermal choreography, guardband removal, load elimination, asymmetric threading and hardware task dispatch** rather than bigger predictors.

## Speculation loops

### Loop 1 · V8 HyperBOOST at "redline": how far can firing choreography go? (Solar Eclipse)

Sim: `sims/v8_duty_thermal.py` (axisymmetric r-z finite volume, implicit). One 2.5 mm² UHP core over 100 µm die (k = 450 W/m·K, i.e. 3× Si per V1's GaNSi claim), 25 µm liquid-metal TIM, 2 mm Cu spreader, dock cold plate h = 2×10⁴ W/m²K. Output = how much higher burst power can be than continuous power for the same peak core temperature.

| Firing cycle (all 8 cores) | Duty 1/8 (one core lit) | Duty 3/8 (V1 diagram: 3 FIRE) |
|---|---|---|
| 40 ms | 1.43× | 1.21× |
| 8 ms | 1.93× | 1.38× |
| 2 ms | 2.95× | 1.63× |
| 1 ms | 3.89× | 1.83× |
| 0.2 ms | **6.15×** | 2.38× |

What 10 GHz needs: near the top of the V/f curve V rises roughly with f, so P ∝ f·V² ≈ f³ → (10/6)³ ≈ **4.6×** the 6 GHz per-core power. V1's 8–40 ms cycle gives 1.2–1.9× from choreography alone; the remainder comes from the dock cold plate, GaNSi spreading and the items below. The sim shows a clean extra lever: **the shorter the firing cycle, the more headroom**, because the die and TIM layers (µs–ms time constants) never reach steady state.

**Invention A1 · V8 Redline mode (S).** An additional Unleashed sub-mode that shortens the firing cycle to ~0.2–1 ms (25–125 µs per core slot). At 1/8 duty that is 3.9–6.2× burst headroom, which covers the 4.6× needed for 10 GHz on thermals alone. Keeps V1's firing order and the 8–40 ms "touring" cycle; Redline is the high-rpm band above it.
- Based on: activity migration for power density (Heo, Barr, Asanović, ISLPED 2003); computational sprinting (Raghavan et al., HPCA 2012).
- Must come true: thread hand-off cost < ~1 µs (see A2), or overhead eats the gain at 25 µs slots.

**Invention A2 · Hot-State Handoff (S, grounded parts).** Makes a single thread hop cores every slot at near-zero cost:
1. Architectural state is small: APX 32 GPRs (256 B) + 32 ZMM (2 KB) + masks/flags/control ≈ 2.5–3 KB. Over a 512-bit on-tile ring hop at 6 GHz that is ~50–60 cycles ≈ 10 ns.
2. The **next core in firing order is pre-warmed**: during each slot it receives the lit core's L0/L1 fill stream as shadow fills (inter-core prefetching, ASPLOS 2011), plus a copy of branch-predictor deltas.
3. Hand-off overhead target: ≤1% at 50 µs slots → ≤500 ns of lost work per hop, i.e. the pipeline refill (≈100 cycles) plus ~10 ns state copy fits with margin. L2 stays per-core; the shared 4 MB L2 working set is shadowed only for the hottest lines.
- Precedent: Intel already moves threads between core types under Thread Director; this is the same move done by the HWTD in hardware at µs cadence.

**Invention A3 · Razor Edge guardband reclaim (G/S).** Timing-error detection latches + replay on Solar Eclipse critical paths, feeding TBM 5.0 profiles. Intel's own 45 nm resilient core reported 41% throughput at equal energy; even a conservative 8–12% voltage guardband reclaim cuts burst power by ~(0.9)² ≈ 19%, which stacks with A1.
- Based on: Razor (Ernst et al., MICRO 2003); Bowman et al. (Intel, ISSCC 2010 / JSSC 2011).

### Loop 2 · Throughput without more width (Sunset Cove)

**Invention B1 · P-SMT Shadow Threads (S, grounded mechanism).** Keeps V1's two disjoint-port OoO threads and adds up to two lightweight **in-order shadow threads** that issue only into ports the OoO threads leave idle (FIFO issue, no rename, no ROB). The disjoint-port promise to the two main threads is untouched: shadow threads never take a port a main thread asked for that cycle.
- Based on: SHADOW, MICRO 2025 (~1.33× avg, up to 3.16×, ~1% area/power).
- Fits "scalability through cores": a DP core now exposes 2 + 2 hardware contexts; the HWTD gives shadow slots to memory-bound helper work (prefetch threads, GC, decompression).
- Check: 20 ports, typical OoO utilization ~40–60% of ports per cycle in SPEC-like code → ~8–12 idle port-slots per cycle available. An in-order thread issuing 1–2 µops/cycle uses a small fraction; contention risk is nil by construction.

**Invention B2 · Constable load elimination on all big cores (G).** 12.4 KB per core, +5.1% (+8.8% with SMT, which is exactly Sunset Cove's case) and −3.4% core dynamic power. Co-developed with Intel's Processor Architecture Research Lab in the real world, so it reads naturally as Intel lineage. Stacks with the already-kept load value prediction (paper reports +3.7% over EVES).

**Invention B3 · Continual Flow ROB (G, Intel lineage).** Miss-dependent µops drain into a slice buffer so the 720-entry window keeps flowing during Kache / ZAM misses (Continual Flow Pipelines, Srinivasan et al., Intel, ASPLOS 2004). Matters more on Eventide because L4/ZAM hops are photonic (fast but not L2-fast).

### Loop 3 · Make 288+ cores actually usable (Venusmont)

**Invention C1 · Hardware Task Rings (S, grounded parts).** Each 9-core cluster gets a hardware task queue, and clusters exchange tasks by direct core-to-core messages that never touch memory. The HWTD sees queue depths and steals across clusters and tiles.
- Based on: Carbon (Intel, ISCA 2007), ADM (ASPLOS 2010, up to 70% over Carbon), Intel UINTR (user interrupts, shipping since Sapphire Rapids).
- Why: at 288+ cores, software work-stealing costs (~100s of ns per steal through coherent memory) dominate fine-grained tasks (<10 µs). Direct messages cut a steal to tens of ns.
- Numbers: task of 2 µs, software steal ~300 ns → 13% overhead; hardware ring ~30 ns → 1.5%.

**Invention C2 · Loop Lock (S, grounded mechanism).** For regular vector loops, Venusmont records a dataflow schedule on the first iteration and replays it per execution cluster with the front-end clock-gated (Superscalar Loop Processors, ETH, Nov 2026). Front-end + rename is ~25–35% of a small core's dynamic power; gating it during long AVX-512 loops is a direct perf/W gain for SPE's target workloads (AI data prep, simulation).

### Loop 4 · First-assignment core that never has to bounce (Lunar Eclipse)

**Option D1 · ISA-uniform UHE (S, flagged trade-off).** V1 deliberately strikes AVX-512 on UHE ("06E efficiency tradeoff"). Real-world Intel has since moved the other way: Nova Lake puts AVX-512 on both core types because identical ISA is required for safe migration. Option: UHE **decodes and executes AVX-512 / AVX10.2 over its existing 256-bit datapath** (two passes, Zen 4 precedent). V1's power reasoning (no 512-bit datapath, no wide-datapath leakage) is kept; what changes is the strikethrough chip. **Francis decides; this touches a V1 spec line.** Alternative if he keeps the strike: the HWTD traps the first AVX-512 op and migrates in hardware (cost ~µs, no OS #UD).

**Invention D2 · Per-core voltage rails on the LP Island (G).** Per-core integrated LDOs (Apple and Intel FIVR precedent) on top of V1's per-cluster DVFS, so a foreground UHE core can turbo without lifting a sibling's voltage.

### Loop 5 · Darkmont (architecture fixed, circuits only)

**Invention E1 · Whisper NTV mode (G, Intel lineage).** A near-threshold operating point for always-on duty (timers, telemetry, sync polling): ~0.3–0.4 V, tens–hundreds of MHz. Intel's Claremont showed ~4.7× energy efficiency at near-threshold. Keeps V1's "PTL E-core rebin" (no microarchitecture change); adds a bin point below the −80 mV certified bin.

### All-core ISA addition

**APX (G).** 32 GPRs, 3-operand forms, conditional ops. Intel's own estimates when announcing APX were ~10% fewer loads and ~20% fewer stores. Real Intel ISA confirmed for Nova Lake; V1's ISA chip lists predate it. Pairs with A2 (state size stated above includes APX).

## Verdicts (proposals, Francis decides)

| # | Item | Core | Type | Strength |
|---|---|---|---|---|
| A1 | V8 Redline sub-ms firing | Solar Eclipse | S, sim-backed | Strong: sim shows 3.9–6.2× burst headroom, enough for 10 GHz |
| A2 | Hot-State Handoff | Solar Eclipse | S (G parts) | Strong enabler for A1 |
| A3 | Razor Edge | Solar Eclipse (option: all) | G | Strong |
| B1 | P-SMT Shadow Threads | Sunset Cove | S (G mechanism) | Strong, keeps disjoint-port promise |
| B2 | Constable | UHP, DP, UHE | G | Strong, Intel-lineage |
| B3 | Continual Flow ROB | Sunset Cove | G | Medium |
| C1 | Hardware Task Rings | Venusmont + HWTD | S (G parts) | Strong, "scalability through cores" |
| C2 | Loop Lock | Venusmont | S | Medium |
| D1 | ISA-uniform UHE | Lunar Eclipse | S, touches V1 strike | Ask Francis |
| D2 | Per-core rails | Lunar Eclipse | G | Medium |
| E1 | Whisper NTV | Darkmont | G | Medium |
| — | APX | all | G | Strong |

Rejected in-loop: bigger branch predictors (LLBP-class gives ~1% IPC for 515 KB, poor value); AMX on Venusmont (V1 deliberately strikes it).
