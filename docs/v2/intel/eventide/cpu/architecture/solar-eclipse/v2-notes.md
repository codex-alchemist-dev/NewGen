# Solar Eclipse (UHP, Intel 04A) V2 notes

Running notes for the Solar Eclipse V2 thread. Kept and Proposed items only. Decided items and V1 content are not re-proposed here. Dropped ideas are deleted, not kept. No page plans.

## V1 framing (verbatim, from Intel/Eventide/CPU/SolarEclipse/index.html)

- Hero: "The fastest-clocking x86 core Intel has ever committed to silicon."
- Hero: "Designed from the ground up to push frequency ceilings that the laws of physics said were impossible"
- Badges: "8-Wide Decode Front-End", "V8 HyperBOOST · Exclusive", "No SMT — By Design"
- Section "The Case for Width and Speed": "The UHP Solar Eclipse fills that gap — deliberately, with architectural trade-offs made with open eyes."
- "Hyper-Threading is absent from the UHP core. This is not a cost cut — it is an architectural necessity."
- "The Solar Eclipse has one job. Everything about it is optimized for that job."
- V8 section: "10 GHz. All 8." · "Inspired by the iconic firing order of a V8 engine"
- Thread Director: "Class 1 — Frequency-Bound Dispatch"; "The Thread Director tile is dedicated silicon, not firmware."

## V1 values that disagree with other V1 pages or with decided items

These are listed so the coordinator can check them. Nothing here is a V2 decision.

- Max turbo: page says 6.0 GHz; SKU pages (i9 597T, Core i-500 series) say 5.2 GHz.
- V8 HyperBOOST clock: page says 10 GHz; SKU pages say 8.6 GHz.
- Voltage floor: page says 0.35 V minimum; Francis decided 0.25 V headline with a 0.25/0.30/0.35 Vmin ladder on 04A.
- Thermal conductivity: page says GaNSi peak 850 W/m·K and also "3× that of conventional silicon". Those two claims do not agree with each other (3× silicon is about 450 W/m·K at 150 W/m·K silicon). Needs a source.
- Cache: page says "four-tier cache hierarchy" and then lists five levels (L0, L1, L2, L3, bLLC).
- L3: page says 12 MB per tile, 48 MB total. Francis decided 24 MB per Compute Tile (X9 = 96 MB).

## Kept

- **8-wide decode as 4×2 clusters.** (Earlier note; still kept.) Shortest timing paths for the 10 GHz burst and four taken-branch steers per clock.
- **V8 HyperBOOST 10 GHz is a Solar Eclipse innovation.** 04A gives headroom only (Dirac-source cells, Frame-Time Lanes, clock mesh, heat channels). 10 GHz is not something 04A must deliver out of the box.
- **Cache sizes at V1 values (Francis, Dec 16).** L0 96 KB, L1 256 KB, L2 4 MB unchanged.

## Proposed (awaiting coordinator physics check)

Each item says what it costs. Items with a cost are flagged so the coordinator can decide.

P1. **Per-cluster critical-path monitors with adaptive clock stretch.** Replica critical paths in each 2-wide cluster report timing slack; the clock stretches for a few cycles when a droop is detected, instead of holding a full static guardband. Feeds HWTD. Sensing cost is shared HWTD telemetry (Francis, Dec 16). Precedent: adaptive clock stretching and droop monitors in server CPUs (IBM POWER line; patent literature). Cost: replica-path area, not yet sized. Flag: area check needed.

P2. **Staggered cluster wake inside a core.** The four clusters enable across a few cycles at burst start, not in one step, so the per-core current step (di/dt) is capped. Cost: a few cycles of ramp at burst start, so a small performance cost on short bursts. Flag: performance check needed.

P3. **Cluster-aligned clock domains on the 04A clock mesh, with skew-tolerant handoff.** Each 4×2 cluster sits on its own mesh tile, so clock skew stays inside one cluster. Cost: handoff latency between clusters, and possible IPC loss when a fetch group straddles clusters. Flag: IPC check needed.

P4. **Hotspot-aware thread placement inside the V8 firing order.** HWTD chooses which of the eight cores takes a thread, based on per-core thermal telemetry, so the hottest core in the sequence is not the one that is already warm. Uses the existing TBM 5.0 telemetry. Zero added hardware.

## Physics numbers for the coordinator (estimates unless marked)

- **Cycle time.** 10 GHz = 100 ps per cycle. Sequential overhead (clock-to-Q plus setup) leaves roughly 75–85 ps of logic.
- **Logic depth.** With FO4 at roughly 5–8 ps for a 04A-class node (estimate, to verify), a 100 ps cycle holds about 10–16 FO4 of logic. Hrishikesh et al. (ISCA 2002) found 6–8 FO4 to be the performance optimum, and Netburst ran at a similar depth. So 10 GHz means Netburst-class pipeline depth. Branch-mispredict penalty and L2 round-trip in cycles both grow. Source to verify: pages.hmc.edu FO4 notes; ISCA 2002 Hrishikesh et al.
- **In-core wire delay.** A 0.84 mm² core is about 0.92 mm on a side. Repeated global wires at advanced nodes are roughly 50–100 ps/mm (estimate, to verify). So a corner-to-corner wire takes about one full cycle with repeaters. Any cross-cluster path must be pipelined. P3 depends on this.
- **Droop.** ΔV = L·di/dt. Example: a 15 W core at 0.8 V draws about 19 A. A 19 A step in 1 ns through 10 pH of loop inductance gives about 0.19 V. In 100 ps it gives about 1.9 V. (Assumed values; the loop inductance needs a source.) The V8 sequence does not remove the step inside one core, so P1 and P2 and the on-package regulators (approved, 04A) carry the droop budget.
- **Hotspot.** 0.84 mm² at 10–25 W/mm² gives 8–21 W per core. The diamond carrier and heat channels (approved) are sized against this range.
- **Memory latency in cycles.** At 10 GHz, a 4 MB L2 hit at about 4–5 ns is about 40–50 cycles. A bLLC access at about 25–30 ns (V1's −70% vs DRAM, with DRAM assumed near 80–100 ns) is about 250–300 cycles. The V8 burst therefore depends on L0 and L2 hit rates.

## Open checks

- In-core wire delay per cluster, with the actual 04A metal stack (needs 04A ELECTRICAL.md numbers).
- Hotspot density over the 8-core firing sequence (needs the V8 power trace; overnight estimates only).
- di/dt droop with the approved on-package regulators included.
