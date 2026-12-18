# Solar Eclipse (UHP, Intel 04A) V2 notes

Running notes for the Solar Eclipse V2 thread. Kept items only, plus declined items kept as a record. Decided items and V1 content are not re-proposed here. Dropped ideas are deleted, not kept. No page plans.

**Status, Dec 18 (Francis):** "imma reject ALL of your proposals for now." Francis's own decisions stand. Every item that was only a proposal or a coordinator ruling is marked REJECTED (for now) below. The full verbatim V1 record is in `V1-AUDIT.md` in this folder.

## V1 framing (verbatim, from Intel/Eventide/CPU/SolarEclipse/index.html)

- Hero: "The fastest-clocking x86 core Intel has ever committed to silicon."
- Hero: "Designed from the ground up to push frequency ceilings that the laws of physics said were impossible"
- Badges: "8-Wide Decode Front-End", "V8 HyperBOOST · Exclusive", "No SMT — By Design"
- Section "The Case for Width and Speed": "The UHP Solar Eclipse fills that gap — deliberately, with architectural trade-offs made with open eyes."
- "Hyper-Threading is absent from the UHP core. This is not a cost cut — it is an architectural necessity."
- "The Solar Eclipse has one job. Everything about it is optimized for that job."
- V8 section: "10 GHz. All 8." · "Inspired by the iconic firing order of a V8 engine"
- Thread Director: "Class 1 — Frequency-Bound Dispatch"; "The Thread Director tile is dedicated silicon, not firmware."

## V1 technologies carried into V2

Every V1 technology and fact stands in V2 unless a line below names its replacement. Quotes and page paths are in `V1-AUDIT.md`, section 6.

**Identity.** UHP, "Ultra High Performance · P-core Evolution". "The fastest-clocking x86 core Intel has ever committed to silicon." TD dispatch "Class 1 — Frequency-Bound" in the five-class taxonomy; the Thread Director routes "LATENCY" work, burst compute, game physics and the linker's critical path here.

**Node and physical.** Intel 04A, 0.4nm-class GAA. "GaNSi nanosheet, 4-stack" (the 04A thread must say whether CFET replaces it). PowerVia 2.0 backside PDN, which removes the IR drop and inductive noise that limit high-frequency designs. Physical core size "Large (thermal spread layout)", "built wide for heat dispersion", and co-designed with 04A's thermal spreading "from the very first layout pass". Nine Venusmont cores fit in one Solar Eclipse core's area.
- Voltage floor: V1 0.35 V is **superseded** by the 0.25 V headline with a 0.25/0.30/0.35 V Vmin ladder (Francis, Dec 16).
- GaNSi 850 W/m·K: V1 conflict, listed below.

**Clocks.** Base 2.4 GHz. Max turbo 6.0 GHz (TBM 5.0, single core). Turbo Boost Max 5.0: "Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data." Overclocking on HK and HKX SKUs: "per-tile granular multiplier unlock". The per-SKU turbo ladder and Francis's 6.0 GHz decision are under "V1 conflicts" below.

**V8 HyperBOOST 1.0.** Effective 10 GHz sustained burst, "10 GHz. All 8." Octets of 8 UHP cores fire in the Ford Mustang V8 offset order 1-4-6-3-8-5-7-2 ("offset thermal spread"), with each core in a FIRE, COOL or WIND state. Burst window 8–40 ms per cycle. HWTD's V8 HyperBOOST Sequencer pre-schedules the windows from TBM 5.0 data and modulates each core's window before any core nears its ceiling: "it does not react to throttle events, it prevents them." Ford's powertrain thermal engineering informed the burst scheduler's thermal model. Unleashed AFFINITY only, external PSU and cooler required, auto-disabled on battery. AFFINITY rows: Balanced "Boost on-demand only", V8 disabled; Performance "All active; max turbo", V8 "Off on battery; dock unlocks"; Unleashed "All active; V8 HyperBOOST"; Efficiency and Supersaver: Compute Tile shut down, with fallback to UHE Lunar Eclipse. Solar Eclipse is the only core with V8 HyperBOOST.

**Front end.** 8-wide decode. µOP cache and Loop Stream Detector: hot loops bypass decode, which saves decode power and gives "thermal relief during sustained workloads". Instruction fetch is "TBM 5.0 thermal-aware".
- Branch predictor: V1 "indirect + cond. hybrid" is **superseded** by a TAGE-class predictor (Francis card, Dec 17). Not yet named: what predicts indirect targets.

**Back end.** "a deliberately streamlined out-of-order engine rather than the ultra-deep ROB and extensive execution port array of the DP". Rename and allocate; ROB "OOO · thermally-limited"; scheduler "µOP dispatch queue"; integer ports "ALU · AGU · shift · branch"; FP and vector ports "AVX-512 · AMX · VNNI2"; load and store ports "L0 96KB → L2 4MB → bLLC"; retire tracks the V8 burst window. No SMT, "by architectural decision": "threads are power, not sharing."

**ISA.** AVX-512, AMX (AMX-Tile, AMX-INT8, AMX-BF16), VNNI2, TSX-NI, CET, ENQCMD, CLDEMOTE, AVX2, AES-NI and SHA-NI (crypto extensions on UHP and DP).
- **Added** (Francis, Dec 16): APX and AVX10.2 with full 512-bit vectors on every core. AVX10.2 includes the AVX-512 instructions. V1's "AVX-512 (UHP/DP only)" is **superseded** by 512-bit on every core.

**Caches.** L0 extra-LLC 96 KB per core, unique to UHP, a second-level instruction buffer that keeps the 8-wide decode fed at 6.0 GHz. L1 256 KB per core (I + D). L2 4 MB private. Kache Kore bLLC 4 GB, APU-shared, over FOveros 2.0, about 70% lower latency than DRAM. Misses go to ZAM or DDR6.
- L3: V1 12 MB per tile (48 MB total) is **superseded** by 24 MB per Compute Tile, X9 = 96 MB (Francis, Dec 16).
- The SKU pages' extra "64 KB data" L0 is a V1 conflict, listed below.

**Thread Director and LPNPU.** HWTD is dedicated silicon on 14A-E, with sub-100 ns arbitration and pre-distributed burst scheduling. The LPNPU co-pilot (88 TOPS, always on, Intel 06E) predicts a thread's dispatch class before it is runnable, so the target UHP core pre-stages its TBM 5.0 frequency target.

**V1 figures vs the Panther Lake P-core (Cougar Cove).** Peak clock +67%. Single-thread IPC +18%. ST burst (V8) +210%. Perf/mm² on 04A +62%. Active power −48%. V2 has not re-derived these figures.

**Use cases.** Competitive gaming, video export, build and compilation (UHP takes the critical path while Venusmont takes the parallel units), and real-time signal processing.

**Families.** UHP sits on every Compute Tile: Core i500 (UHP + DP only), Core U500 (Core Ultra), and Core X500 (up to 4 tiles, 32 UHP cores, "4×8-core tiles"). SKUs carry 2, 4, 6 or 8 UHP cores per tile. Atom carries no UHP cores.

## Kept

- **REJECTED (for now, Francis Dec 18): 8-wide decode as 4×2 clusters.** This was a coordinator ruling, not a Francis decision. V1's plain "8-wide" decode stands. Record of the proposal: shortest timing paths for the 10 GHz burst and four taken-branch steers per clock.
- **10 GHz V8 HyperBOOST is V1 content** (Solar Eclipse page, "10 GHz. All 8."). Not a V2 item. V2 work below (P1/P2, droop and wire items) is what makes the V1 10 GHz hold. 04A gives headroom (Dirac-source cells, Frame-Time Lanes, clock mesh, heat channels).
- **Cache sizes at V1 values (Francis, Dec 16).** L0 96 KB, L1 256 KB, L2 4 MB unchanged.
- **L0 read path gets Frame-Time Lanes (Francis, Dec 17).** About 6% area on those paths. The L0 read is on the V8 burst path. Source: caches/l0/ROUND3.md, H2.
- **Hot-trace store across taken branches, hot paths only (Francis, Dec 17).** Applies to UHP. Source: caches/l0/ROUND2.md, Q2.
- **Eclipse Syzygy: one shared internal state format for Lunar and Solar (Francis, Dec 16).** Both cores use the same format for decoded µops, predictor history, value-prediction confidence and hot L0 traces. A thread's state migrates with it on HWTD promotion or demotion, so a V8 burst starts warm. Francis framed it as a shared feature, not secret sauce. Mirrors the Lunar Eclipse notes; the Lunar entry is not yet on v2-docs, so this entry follows the coordinator's relay.
- **Umbra and Penumbra execution (Francis, Dec 16), the Eclipse family's signature technology, shared with Lunar Eclipse.** Two lane clusters, each with its own scheduler, both issuing every cycle.
  - **Umbra:** a few fast lanes on Frame-Time Lanes cells, running the V8 clock. Holds a small, hot register file and the single-cycle L0 path.
  - **Penumbra:** wide lanes at about half the clock, on their own regulator island. Holds a larger register file.
  - **Bypass:** a narrow umbra bypass network is what makes 8.6–10 GHz timing easier. A value that crosses between umbra and penumbra costs one extra cycle.
  - **Steering:** by slack, after Fields et al. (ISCA 2001). Dependent chains stay in one cluster where possible.
  - **Split:** HWTD sets the umbra and penumbra split live.
  - **Benefit (coordinator estimate, not measured):** penumbra keeps total width, about +10–20% IPC on parallel-rich code.
  - **Physics flags.** At 10 GHz one cycle is 100 ps, so the one-cycle cross-cluster penalty is a full cycle on the V8 path. Steering must keep most dependencies inside one cluster for this to pay. Penumbra at half clock is 5 GHz, which is the V8 burst's floor for that work.
  - **Overlap.** I1 (cross-cluster bypass with a two-entry buffer) is the same problem and is folded into this item. It is not kept separately.
- **ISA baseline on every Eventide core: APX and AVX10.2 with full 512-bit vectors (Francis, Dec 16).** Matches the Nova Lake baseline. Intel publicly confirmed AVX10.2 and APX for Nova Lake in November 2025 (Phoronix; TechPowerUp, 13 Nov 2025). 512-bit on every core follows Francis's decision. Intel's November 2025 confirmation is cited as precedent only: a Linux patch and HotHardware report 512-bit across cores, and a later compiler leak questioned it.
  - **Against V1.** V1 Solar Eclipse has neither APX nor AVX10. Its page lists AVX-512, AMX, VNNI2, TSX-NI, CET, ENQCMD and CLDEMOTE. Its SKU pages list AVX2, AVX-512 (UHP and DP only), AMX-Tile, AMX-INT8, AMX-BF16, AES-NI and SHA-NI.
  - **Change from V1.** V1 has AVX-512 on UHP and DP only. This baseline extends 512-bit vectors to every core, so the Venusmont and Darkmont pages are affected too.
  - **REJECTED (for now, Francis Dec 18): where 512-bit lives.** This was a coordinator ruling. Record of the proposal: Full-width 512-bit datapaths sit on the penumbra lanes. Steering sends vector ops there, since they are rarely on the critical path. Umbra stays scalar and integer, with its small hot register file.
- **Highlight: fine-grain steps for turbo headroom (decided at node level for 04A and 06E, Francis, Dec 16 and Dec 17).** The core's turbo comes from three finer grains on the 04A per-island regulators and PLL:
  - **Voltage steps of about 1–2 mV.** At the 0.25 V floor, that is about 0.4–0.8% of supply. Island ripple is held to 2 mV peak by interleaved phases and on-die decap, so the steps are not masked.
  - **Current budgets of about 10 mA per island,** allotted by HWTD. This is a power-budget grain, separate from the voltage grain.
  - **Clock steps of about 1 MHz** from a fractional-N digital PLL, glitch-free with zero stall cycles. Confirmed by Francis, Dec 17. The Lunar Lake 16.67 MHz step is the reference point.
  - **Framing.** Watts saved at these steps become clock under the power limit, so the gain appears as burst or sustained frequency inside the same envelope. HWTD packs the budget exactly.
  - **Open.** Ripple, regulator settling at 1–2 mV steps, PLL retune settling for 1 MHz steps, and the 10 mA budget's accuracy under ageing are not measured. The turbo gain is not quantified.
  - **Cost.** Regulator and PLL control logic only; nothing is added to the compute path. Area and power are not sized.
- **Dual-path fetch on low-confidence branches, HWTD-gated (Francis, Dec 17).** Decided for UHP and DP. It runs only when fetch slots are idle and stays off during bursts that have no idle slots. Source: caches/l0/ROUND3.md, H4.

## REJECTED (for now, Francis Dec 18): thermal buffer, Sprint Reservoir

This was a proposal (Francis: "not bad to add") and was never decided, so it falls under the Dec 18 rejection. The text below is kept as a record.

A phase-change heat buffer under each core absorbs burst heat during V8 10 GHz bursts, so the core can run longer at the burst clock before its junction reaches the cap.

- **Material (coordinator working spec, to be checked).** A low-melt metallic PCM in the In-Bi-Sn class, melting around 60–85 °C, which is below the 105 °C Tj cap. Latent heat about 28 J/g, with high thermal conductivity. Paraffin is rejected: too insulating for this heat flux.
- **Placement.** Sealed in micro-cavities inside the approved CVD diamond carrier under the backside power network (04A, Francis card Dec 16).
- **Energy (estimate).** A 0.84 mm² core footprint with 0.5 mm depth holds about 0.42 mm³ of PCM. At about 8 g/cm³ and 28 J/g, that is about 0.09 J per core, or about 0.11 J per mm² of footprint.
- **Extra burst time (estimate).** Buffer energy divided by the heat above what the core can shed. At 15 W in and 5 W out, about 10 ms. At 21 W in and 5 W out, about 6 ms. This gives the "several ms" of extra full-burst time per core. The 5 W shed figure is an assumption, not a measured value.
- **Physics checks, open.**
  - Charge-recovery time: the PCM must re-solidify inside the 8–40 ms burst cycle, or the buffer starts each burst partly charged. Not yet computed.
  - Containment: liquid indium-class metal wets diamond poorly and can attack some barrier layers. The cavity and liner need a materials check.
  - Electrical: the buffer sits under the backside power network, so the metal needs isolation from the rails. Not yet designed.
  - Conductivity: the buffer is only useful if heat reaches it faster than the core heats up. This needs the same thermal path check as the diamond carrier.

## Kept: timing and power (approved, Francis card Dec 17: "Yes, approve all")

**Status under review (Dec 18).** Francis approved these on a card, then rejected "ALL of your proposals for now". The coordinator rules which message governs; until then they are not to be built on.

Open physics checks stay written in each item. Approval does not close them.

These items are the V2 work that makes the V1 10 GHz burst hold on 04A (Francis, Dec 16: 10 GHz is V1).

Each item states its cost. Items with a cost are flagged so the coordinator can decide.

**P1. Per-cluster critical-path monitors with adaptive clock stretch.** Replica critical paths in each 2-wide cluster report timing slack. The clock stretches for a few cycles when a droop is detected, instead of holding a full static guardband. Feeds HWTD; sensing cost is shared HWTD telemetry (Francis, Dec 16). Precedent: adaptive clock stretching and droop monitors in server CPUs (IBM POWER line; patent literature). **Cost:** replica-path area, not yet sized. Area check needed.

**P2. Staggered cluster wake inside a core.** The four clusters enable across a few cycles at burst start, so the per-core current step (di/dt) is capped. This is the rate limiter for the on-die decap (see numbers). **Cost:** a few cycles of ramp at burst start, a small performance cost on short bursts. Performance check needed.

**P3. Cluster-aligned clock domains on the 04A clock mesh, with skew-tolerant handoff.** Each 4×2 cluster sits on its own mesh tile, so clock skew stays inside one cluster. **Cost, explicit:** every cross-cluster handoff adds latency, and any fetch group that straddles two clusters loses steering slots. Expected IPC loss is not yet quantified; IPC check needed before this is kept.

**P4. Hotspot-aware thread placement inside the V8 firing order.** HWTD chooses which of the eight cores takes a thread, based on per-core thermal telemetry, so the hottest core in the sequence is not the one that is already warm. Uses the existing TBM 5.0 telemetry. **Cost:** none in hardware; placement can lag a thermal change by one burst window.

## Kept: IPC (approved, Francis card Dec 17: "Yes, approve all"; each with its costs)

**Status under review (Dec 18).** Francis approved these on a card, then rejected "ALL of your proposals for now". The coordinator rules which message governs; until then they are not to be built on.

**I0. Long-latency load address and value prediction, UHP-specific.** Reuses the Lunar Eclipse design (domain-isolated predictor state, confidence gating, HWTD-gated). The UHP difference: the predictor covers only long-latency loads (L2 misses and beyond, roughly 40 cycles and up at 10 GHz). Those loads hide a multi-cycle lookup and verify, so neither sits on the 100 ps critical path. **Cost:** predictor table area; verify logic; and a flush on a wrong value, which costs more cycles at 10 GHz than at lower clocks. HWTD gating and power-gating rules are specified in the Lunar Eclipse notes.

**I4. Ahead branch prediction (reuse of the Lunar Eclipse kept item).** Predicts the next fetch block ahead of the fetch cycle. At 10 GHz the predictor latency is on the critical path: a multi-cycle predictor costs a fetch bubble per predicted taken branch, so the UHP version must answer in one cycle or hide its latency behind the micro-BTB steer (I2). Gain: +4.4% IPC geomean is the Lunar/ISCA 2025 figure, not re-measured for UHP. **Cost:** about 1.5× energy per prediction (ISCA 2025), and predictor area. **Physics check:** predictor lookup in cycles at 10 GHz, not yet run.

**I5. Memory renaming (reuse of the Lunar Eclipse kept item).** Store-to-load forwarding at rename. Store-to-load latency in cycles is highest at 10 GHz, so forwarding at rename removes the most cycles where they cost most. Precedent: AMD since Zen 2. **Cost:** rename-table entries, and recovery cost on a mis-rename. Rename must still handle 8 per cycle, which is the same trade-off the Lunar notes state. Not yet sized for UHP.

**I6. Ageing monitors to HWTD (inherited, no new cost).** The 04A node already carries ageing monitors on every island (nodes/04A/RELIABILITY.md), and Sunset Cove keeps the same pattern as R3. Solar Eclipse inherits both, so nothing new is proposed here. V1 has no ageing text on the Solar page. The "Arctic Wolf P3" reference could not be found in the V1 Intel tree, so it is not cited.

**I1. Cross-cluster bypass with a two-entry buffer (folded into Umbra and Penumbra, Kept above).** When an instruction in one 2-wide cluster depends on a result from another, a two-entry bypass lets the value skip the register file. This recovers most of the straddle loss that P3 creates. **Cost:** bypass wiring and two entries of area per cluster pair; one extra cycle on dependencies that miss the buffer.

**I2. Zero-bubble taken-branch steering via a micro-BTB.** A small micro-BTB, sized to the four taken-branch steers per clock, redirects fetch with no bubble on hot loops. **Cost:** micro-BTB area and lookup power on every fetch, plus a flush penalty on a wrong target that is larger in cycles at 10 GHz. Distinct from the Lunar Eclipse ahead-prediction item, which is kept for LNEC only.

**I3. µOP cache burst prefetch ahead of V8 windows.** HWTD tells the L0 which µOP-cache lines the next burst window will need, so the µOP cache is warm when the window opens. **Cost:** L0 bandwidth shared with normal fetch, and prefetch energy that is wasted if HWTD predicts the wrong thread.

## Kept: extremes round (approved, Francis card Dec 17: "Yes, approve all")

**Status under review (Dec 18).** Francis approved these on a card, then rejected "ALL of your proposals for now". The coordinator rules which message governs; until then they are not to be built on.

Approved on Francis's card (Dec 17, "Yes, approve all"; the card read: "All ~70 items move to Kept. Declined ones stay out."). X14 is declined and stays out. V1 was checked first: none of these appear on the Solar Eclipse page. Each item states its cost.

**X1. Razor-style speculative timing on umbra.** Shadow latches on critical endpoints catch late signals, and a late op replays. This removes most of the timing guard band on the V8 path. Precedent: Razor (Ernst et al., MICRO 2003). **Cost:** shadow latches, and a replay penalty on each timing miss. Not sized.

**X2. Runahead execution on long misses.** On a last-level miss, penumbra keeps executing speculatively to prefetch, so the 250 to 300 cycle bLLC wait is used. Precedent: Mutlu et al., HPCA 2003. **Cost:** pre-execution energy, and a flush on return. Overlaps I0 on the same loads, so the two must be combined or chosen between.

**X3. Store-set memory dependence prediction.** Loads wait only on the stores they are known to depend on. Precedent: Chrysos and Emer, ISCA 1998. **Cost:** two predictor tables, and lookup timing at 10 GHz (check needed).

**X4. TAGE-class direction predictor, replacing V1's "indirect + cond. hybrid" predictor (Francis card, Dec 17: "Replace with TAGE"; changes V1 wording).** Fewer mispredicts at 10 GHz. Precedent: the TAGE family. **Cost:** tagged table storage and lookup energy. Lookup must fit the fetch loop in cycles at 10 GHz (check needed).

**X5. Perceptron predictor on penumbra only.** Hard branches, which HWTD classifies, go to a perceptron predictor. Precedent: Jimenez and Lin, HPCA 2001. **Cost:** adder-tree power, paid only on penumbra.

**X6. Operand-width clock gating on umbra ALUs.** Upper bits of narrow operands are gated. Precedent: Brooks and Martonosi, HPCA 1999. **Cost:** width detection, which sits on the ALU path and needs a timing check.

**X7. Fine-grained cluster sleep under HWTD.** A 2-wide cluster sleeps between bursts of work, with HWTD choosing when. **Cost:** wake latency, measured in cycles at 10 GHz, so the wake must be hidden by steering.

**X8. Pointer authentication on indirect branches and returns.** V1 Solar has CET but no pointer signing. Precedent: ARM pointer authentication, ARMv8.3. **Cost:** per-domain key storage, and a MAC on the indirect-branch path (a few cycles; check needed).

**X9. Penumbra at its own low voltage.** Penumbra runs at half clock, so it can sit at the 0.25 V floor with the Vmin ladder. Energy per op falls with the square of voltage. **Cost:** a dedicated regulator island, which the 04A on-package regulators already provide.

**X10. Zero-operand skipping on penumbra vector lanes.** Multiplies with a zero operand are skipped. Precedent: LazyGPU zero-skipping in the Elementalist notes, applied to CPU lanes. **Cost:** zero-detect per lane.

**X11. Penumbra ROB at 256 entries, umbra ROB small.** V1 calls the back end "deliberately streamlined", so this keeps umbra small and gives penumbra depth. **Cost:** ROB area and wakeup power on penumbra. Overlaps the DP ROB, which is not in scope here.

**X12. Helper threads on idle penumbra lanes.** Penumbra runs slices of the umbra thread's future code to prefetch and resolve branches, with no SMT added. V1 says "No SMT, by design", so this gives multithreading benefit without a second hardware thread. Precedent: speculative slices (Zilles and Sohi, 2001). **Cost:** penumbra power, gated by HWTD.

**X13. Temporal streaming prefetch into the L2.** Repeated miss sequences are replayed from a history buffer. Precedent: Wenisch et al., ISCA 2005 (citation to verify). **Cost:** history-buffer storage and bandwidth to the bLLC.

**X14. Comb-referenced clock for the umbra PLL. DECLINED (Francis, Dec 17, card: "Leave FOveros alone").** The FOveros 2.0 comb stays out of the Solar Eclipse clock tree. Kept here only as a record of the declined option.

**X15. Adiabatic charge recovery on the penumbra clock tree only.** Precedent: adiabatic logic (Athas et al., 1994). **Cost:** large complexity, not shown at this scale. Inventive, unverified; included for completeness.

## L0 tie-ins and a physics flag

- **Single-cycle L0 at 5 GHz is not single-cycle at 10 GHz.** The round-4 target is an L0 hit of 0.2 ns, which is one cycle at 5 GHz. At the 10 GHz V8 burst the same 0.2 ns is two cycles. The V8 burst L0 path is therefore two cycles, not one, and the Frame-Time Lanes item (H2) has to fit that two-cycle budget. Coordinator to confirm.
- **Dual-path fetch (H4) is decided for UHP as well as DP.** Francis's card asked about both. It is HWTD-gated: it runs only on idle fetch slots, and stays off during bursts that have none. It is listed under Kept, not proposed.

## Physics numbers for the coordinator (estimates unless marked)

- **Cycle time.** 10 GHz = 100 ps per cycle. Clock-to-Q plus setup leaves roughly 80–90 ps of logic.
- **Logic depth.** Coordinator's correction applied: FO4 on 04A is about 2–4 ps. That gives 25–50 FO4 gross per 100 ps cycle, and about 20–45 FO4 of logic after flop overhead. That is shallow, not Netburst-class. The logic-depth argument from the 2002 study (optimum 6–8 FO4) therefore does not limit 10 GHz on 04A. The limits at 10 GHz are wires and memory, below.
- **In-core wire delay.** A 0.84 mm² core is about 0.92 mm on a side. Repeated global wires at advanced nodes are roughly 50–100 ps/mm (estimate, to verify). A corner-to-corner wire is therefore about one cycle, so cross-cluster paths must be pipelined (P3, I1).
- **Droop, on-die decap (assumed: 0.5 µF/mm², deep-trench range 0.3–1 µF/mm², coordinator estimate, to verify).** Under the 0.84 mm² core that is about 420 nF per core. A 19 A core step charges it as follows:
  - Step over 1 ns: about 19 nC, so about 45 mV (range 23–75 mV across the 0.3–1 µF/mm² span).
  - Step over 100 ps: about 1.9 nC, so at most about 5 mV.
  - P2 spread over 400 ps (linear ramp): about 3.8 nC, so about 9 mV.
  - So the decap term is small, and P2 mainly guards the 100 ps scale. The per-island regulators (approved) take over after the first nanoseconds.
  - The on-die decap sits below the package loop, so the package inductance L·di/dt term only matters past a few ns. Past that point the per-island regulators respond. Droop is therefore closed on the decap-plus-regulator path, and no on-die inductance figure is needed for the burst step.
- **Hotspot.** 0.84 mm² at 10–25 W/mm² gives 8–21 W per core. The diamond carrier and heat channels (approved) are sized against this range.
- **Memory latency in cycles.** At 10 GHz, a 4 MB L2 hit at about 4–5 ns is about 40–50 cycles. A bLLC access at about 25–30 ns (V1's −70% vs DRAM, with DRAM assumed near 80–100 ns) is about 250–300 cycles. The V8 burst depends on L0 and L2 hit rates, which is why I3 exists.

## Open checks

- In-core wire delay per cluster, with the actual 04A metal stack (needs 04A ELECTRICAL.md numbers).
- On-die decap density on 04A (assumed 0.5 µF/mm² above) and the on-die loop inductance, which sets the inductive droop term.
- Hotspot density over the 8-core firing sequence (overnight estimates only).
- IPC loss from P3 straddling, quantified, so P3 can be kept or dropped.

## V1 conflicts for Francis

These are V1 values that disagree with other V1 pages or with decided items. Nothing here is a V2 decision; Francis decides which value stands.

- **Max turbo by family (V1 SKU pages, checked Dec 16).** The page's "6.0 GHz Max Turbo" is single-core. The SKU pages list:
  - Core X500 HKX (V1 page text: "Core Xeon 500 HKX"), X7-579HKX and X9-599HKX: UHP max turbo 6.0 GHz, HyperBOOST 10 GHz. These already match the page.
  - Core i500, Core U500 and Core X500 HX and HK: UHP max turbo 5.9 GHz in V1, HyperBOOST 9.8 to 9.9 GHz. Francis's current decision (not locked) raises these to 6.0 GHz.
  - Core i500 F: 5.8 GHz. Core i500 T: 5.2 GHz, HyperBOOST 8.6 GHz.
  - Core X500 HKX stays at 6.0 GHz.
- **Voltage floor:** the page says 0.35 V minimum; Francis decided a 0.25 V headline with a 0.25/0.30/0.35 V Vmin ladder on 04A.
- **Thermal conductivity:** the page says GaNSi peak 850 W/m·K and also "3× that of conventional silicon". These do not agree (3× silicon is about 450 W/m·K, against about 150 W/m·K for silicon). Needs a source.
- **Cache wording:** the page says "four-tier cache hierarchy" and then lists five levels (L0, L1, L2, L3, bLLC).
- **L3 size:** the page says 12 MB per tile, 48 MB total. Francis decided 24 MB per Compute Tile (X9 = 96 MB).
- **Found in the Dec 18 V1 audit** (details and quotes in `V1-AUDIT.md`, section 8):
  - **V8 on SKUs with fewer than 8 UHP cores.** Every Compute Tile SKU says "All 8 UHP (Solar Eclipse) cores" fire, but I3, U3 and U5 have 2 or 4 UHP cores and I5 and U7 have 6, and their titles still claim 8.6–9.9 GHz HyperBOOST.
  - **Data L0.** SKU pages list "96 KB instruction + 64 KB data" for the UHP L0; the Solar Eclipse page has only the 96 KB instruction L0.
  - **AMX on UHP.** Solar Eclipse and the SKU pages put AMX on UHP; the Lunar Eclipse page says AMX tiles "are dedicated to the DP core".
  - **"Widest on chip".** The Solar Eclipse page calls its 8-wide decode "widest on chip" and "widest on compute tile", but the same page and Sunset Cove give DP 10-wide.
  - **GaNSi wording.** "gate material" on Solar Eclipse, "substrate" on Lunar Eclipse.
  - **LPNPU page row label** "Data Path (UHP Solar Eclipse)" sits under "DP Cores".
  - **Indirect prediction.** TAGE replaces V1's "indirect + cond. hybrid", but V2 names no indirect-target predictor.
