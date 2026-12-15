# 02 · Hardware Thread Director, AFFINITY™ and the Low Power Island

Overnight research dossier, product research only. **G** = grounded, **S** = NewGen speculation.

## V1 baseline (Technology/ThreadDirector + hub, main @ e240fba)

- "Intelligence That Never Waits." Dedicated silicon "woven into the FOveros 2.0 photonic fabric", "<100ns" decision latency, "5-Class Scheduling", "LPNPU + GNA Co-Pilots", "AFFINITY™ 0.5W → 2,000W", "4,000×" envelope, "372 CPU Cores Orchestrated" (UHP 32, DP 24, SPE 288+, UHE 16, LPE 16 on the X9 page).
- Latency table: packet steering <1 ns, core wake/sleep 1–10 ns, V/F scale 10–100 ns (PMIC pre-programmed), Druid↔2D Kanvas path swap 100–500 ns, full tile power-gate <1 µs ("dark photonic links leak nothing"), OS tick ~1,000,000 ns. Comparison table: HWTD <100 ns vs OS "~10–50 µs" (context switch), "500× faster".
- Pipeline: 01 classification → 02 LPNPU/GNA prediction → 03 thermal/power/AFFINITY check → 04 core selection + pre-stage V/f/cache → 05 observe, learn, migrate.
- Four prediction channels: GPU (frame classification), CPU (hint & history), Network (flow analysis, Killer S1 in-fabric steering), Power (budget awareness, wake vetoes "politely, in hardware").
- Sixth dispatch class MESH/BVH: stage 1 top-tree rebuild DP→UHE fallback; stage 2 leaf refit SPE→LPE fallback; nodes stream into Kache "sub-8ns".
- XeAPO: per-title GPU tuning (Kachelraster bin size, VRS 3.0, SBP/KPA residency, occupancy) via the LPNPU co-pilot.
- AFFINITY: three contexts (battery 0.5–45 W, adapter 15–175 W, dock up to 2,000 W), profiles Supersaver / Casual(Efficiency) / Balanced / Performance / **Performance+ (175–300 W, dock)** / Unleashed; "Not A Throttle. A Philosophy."; True Tile Power-Cut; Refresh On Demand (0 Hz); tickless OS; smoothness-first arbitration. Day-in-the-life: 0.8 W → 6 W → 120 W → 1,850 W.
- Measured-impact claims: +48% PPW, 97% retention, 34% less throttling.
- Node: TD page says Intel 04A (hub card says 14A-E scheduler logic); the floorplan thread uses 04A.

**Already decided (FRANCIS-DECISIONS.md, read only):** HWTD = scalable director cores (Atom 1, X9 ~8, one root, spares). Coordinator-mistakes file: never paste OS-scheduler latency onto the HWTD; Performance+ is a V1 mode, keep it.

## Industry and research scan

| Item | Relevance | Numbers | Link |
|---|---|---|---|
| Intel DLB (Sapphire Rapids) | Real Intel hardware queue manager / load balancer, 8 priority levels | "400M load-balancing decisions per second" (Intel ArchDay21) | [deck](https://www.hc33.hotchips.org/assets/program/conference/day1/HC2021.C1.4%20Intel%20Arijit.pdf) |
| nanoPU (OSDI 2021) | Hardware thread scheduler with sub-ns decisions, NIC writes straight to register file | 69 ns wire-to-wire RPC, ~5× lower tail, +20% load | [OSDI](https://www.usenix.org/conference/osdi21/presentation/ibanez) |
| Carbon / ADM / UINTR | Hardware task queues, direct core-to-core messages, user interrupts | ADM up to +70% over Carbon | see 01 dossier |
| Phase tracking & prediction (Sherwood et al., ISCA 2003) | Hardware phase IDs from basic-block vectors predict next phase | tiny tables | classic |
| Microring photonics (arXiv 2609.36690, 2026) | What "dark link" costs when lit | ring heater 3.4–6.9 mW static, laser ~14 mW per lane | [arXiv](https://arxiv.org/pdf/2609.36690) |

## Speculation loops

### Loop 1 · Budget check: can director cores really decide in <100 ns for 372+ cores?
- Decisions needed: each of ~372 cores reconsidered every ~10 µs quantum → ~37 M decisions/s; plus wake/sleep and V/f events, call it ≤100 M/s at peak.
- Real silicon already does 400 M/s (DLB). X9's ~8 director cores at 2–3 GHz have 200–300 cycles per 100 ns, ~47 cores each. **Feasible with margin (G).**
- What has to be true: the fast path cannot wait on the LPNPU. An NPU inference is µs–ms; a 100 ns decision must be table lookups and a few MACs.

**Invention T1 · Two-Speed Foresight (S, grounded parts).** Split prediction into a **fast path inside the director cores** (per-thread phase signatures + a small perceptron, ~tens of ns, like Intel's real Thread Director hardware classifier and Sherwood phase tables) and a **slow path on the LPNPU** that retrains those perceptron weights every few ms from telemetry. The LPNPU never sits in the 100 ns loop; it continuously re-tunes it. Keeps V1's "LPNPU co-pilot" wording intact and explains how it meets <100 ns.

**Invention T2 · Dispatch Ledger (G/S).** Hardware run-queues for every core class held in director-core SRAM with priority-encoder trees (O(1) pick), DLB-style. 372 cores × 8 queued threads × 64 B descriptor ≈ 190 KB SRAM; trivially small on 04A. Venusmont's Hardware Task Rings (01 dossier C1) feed the same ledger, so user-level tasks and OS threads share one hardware scheduler.

**Invention T3 · Context Vault (S).** Parked thread contexts (≈3 KB each with APX + ZMM) live in a director-adjacent SRAM so a migration is a ~10 ns copy, not a memory round trip. 1,024 parked contexts = 3 MB. Enables V8 Redline hand-offs (01 dossier A2) and makes "migrate and remember the lesson" (V1 step 05) cheap.

### Loop 2 · Thermal foresight: model, don't just sense
**Invention T4 · Thermal Twin (S, grounded parts).** A compact RC thermal model of the whole package (64×64 grid, HotSpot-class) runs on a director core and forecasts hotspot temperature 1–10 ms ahead from the dispatch plan, not just from sensors.
- Compute: 4,096 nodes × ~5 FMA × 10 kHz ≈ 2×10⁸ FLOP/s, a few % of one vector-capable director core.
- Why it matters: the V8 thermal sim (01 dossier) shows peak temperature depends on the firing schedule at sub-ms scale; a model lets the HWTD choose the schedule before heat arrives (model-predictive control, precedent: MPC thermal management literature, Apple CLPC-style closed loops).
- Supports V1's "97% retention" and "34% throttling reduction" claims with a concrete mechanism.

### Loop 3 · AFFINITY: measure smoothness directly
**Invention A1 · Jank Ledger (S).** The Display Engine and 2D Kanvas report every missed frame deadline and every input-to-photon latency sample to the HWTD in hardware. AFFINITY profiles then optimize the thing V1 says they optimize ("how the machine feels") as a measured control variable: watts are spent only when jank or input latency crosses a per-profile budget. Low cost: a timestamp FIFO per display pipe.

**Invention A2 · Lane Dimmer (S, grounded numbers).** V1: "dark fiber-optic links leak nothing." True when dark. When lit, real microring links carry static cost: ~3.4–6.9 mW heater per ring and ~14 mW laser per lane (arXiv 2609.36690). So AFFINITY needs **per-wavelength lighting**, not just per-tile on/off: the fabric lights only the lanes the active profile needs (Supersaver might need 1–2 lanes ≈ 40–60 mW, 8–12% of a 0.5 W budget). Must come true: fast ring re-lock on wake (µs-class), helped by athermal ring cladding and self-heating locking. Cross-ref FOveros dossier (20).

**Invention A3 · Ember Link (S, uses V1's own copper fallback).** In Supersaver, LP Island ↔ Kache / Display / Klangkerne traffic rides the V1 "copper used for low-latency control paths" link instead of photonics, so the **whole photonic fabric can be dark**. Copper at ~0.3 pJ/bit carrying ~1 GB/s of always-on traffic ≈ 2.4 mW versus ≥40 mW to keep a photonic lane lit. Saves ~10% of the 0.5 W Supersaver floor.

### Loop 4 · LP Island (tile-level, beyond the two cores)
V1 facts: 06E, UHE + LPE, 8 MB shared L3, "Compute Tile fully powered off" for all typical work; floorplan thread: LP Island touches Kache, LPNPU touches LP Island.

**Invention L1 · Island-local always-on SRAM (S).** A 2–4 MB retention SRAM slice of the 8 MB L3 stays powered in Supersaver (rest power-gated), holding the kernel's hot set and the GNA/LPNPU wake buffers so a tickless wake never touches Kache or ZAM. Retention SRAM at 06E-class leakage (V1: <0.3 nA/µm) is single-digit mW for MBs.

**Invention L2 · Island Mailbox (S).** Direct hardware mailboxes from Klangkerne, GNA, LPNPU, Killer S1 and the Display Engine into LPE cores (UINTR-style), so an audio buffer refill or a notification wakes exactly one Darkmont core without an interrupt controller round trip. Ties into Ember Link.

## Verdicts (proposals, Francis decides)

| # | Item | Type | Strength |
|---|---|---|---|
| T1 | Two-Speed Foresight | S (G parts) | Strong: reconciles <100 ns with LPNPU co-pilot |
| T2 | Dispatch Ledger | G/S | Strong (DLB precedent) |
| T3 | Context Vault | S | Strong, enables V8 Redline |
| T4 | Thermal Twin | S (G parts) | Strong |
| A1 | Jank Ledger | S | Strong, matches V1 philosophy |
| A2 | Lane Dimmer | S, real numbers | Strong, needed for the 0.5 W floor |
| A3 | Ember Link | S | Strong |
| L1 | Island retention SRAM | S | Medium |
| L2 | Island Mailbox | S | Medium |
