# Intel 06E: technology roster

The efficiency node of Eventide. Built from the ground up for efficiency and IPC: its devices, wires and cells are tuned for the lowest delay at its operating clock, so each cycle carries more logic and the pipeline stays short. Based on the Intel A-series generational lineage, redrawn around efficiency.

## Transistor and device

**Inversa.** A gate-all-around nanosheet transistor with a ferroelectric HfZrO layer in the gate stack. The polarization gives the gate a negative-capacitance boost, so the transistor switches more steeply than a standard MOSFET and reaches full swing at low supply voltage. Based on negative-capacitance research (Salahuddin and Datta) and HZO ferroelectrics in production FeRAM and FeFET. See INVERSA.md.

**RibbonFET 2.** Four stacked nanosheets, fully surrounded by the gate. Based on Intel's RibbonFET 2 for 14A.

**Multi-Vt set.** A ladder of threshold-voltage pairs on one node, from ultra-low-leakage to low-threshold for timing-critical paths. Based on Intel 18A-P's five-plus Vt pairs and 22FFL's three device families.

**Ultra-low-leakage family.** High-threshold, long-gate devices for standby, with long gate lengths where timing closure permits (V1 Druid). Standby leakage (Ioff) in pA/µm at a stated supply voltage and temperature. Based on 22FFL's ultra-low-leakage family.

## Power delivery

**PowerDirect.** Backside power delivered to each transistor's source and drain. Based on Intel 14A PowerDirect and PowerVia on 18A.

**Power islands.** Each always-on island has its own backside power network and gate, so it sleeps independently of the rest of the die. Based on PowerDirect.

**Cluster power gating.** Clockgate and power gate in under 1 ns, with sub-microwatt idle per cluster. Based on V1 Darkmont and the 06E leakage floor.

**On-die regulator per island.** A regulator sized to each always-on island, held at its efficiency voltage. Based on Intel's on-die regulation (Fivr).

## Body bias and clocking

**Adaptive body bias (ABB).** Forward body bias on the always-on islands raises the threshold at light load, and reverse bias lowers it for bursts. Based on FD-SOI body biasing (22FDX).

**Self-referenced Vt ladder.** A critical-path replica sets each path's body bias, so the threshold tracks the actual process corner. Per-cluster body bias raises the threshold in light phases and lowers it for turbo. Based on FD-SOI body bias (22FDX) and V1 Lunar Eclipse.

**06E-DVFS.** Voltage and frequency scaled per cluster, finer than the LP Island domain. V1 Lunar Eclipse.

**Resonant clock mesh.** LC-resonant clock distribution tuned for the Lunar Eclipse core's moderate clock range, with −30% clock network power against a conventional mesh at equal frequency (V1 Lunar Eclipse). The mesh recovers clock energy each cycle, and a cluster drops out of the mesh when it is gated. V1 Lunar Eclipse.

**Adiabatic clock lane.** A clock lane that returns its charge to the resonant mesh instead of dumping it to ground, so each transition is partly recovered. Based on adiabatic logic research (2LAL, PFAL).

**Resonant reset tree.** Reset is distributed on the resonant clock mesh, so it adds no separate power. Charge-recovering clocking for slow always-on blocks. Based on adiabatic logic research (2LAL, PFAL).

## SRAM and memory

**Signature cell.** A 6T-footprint bitcell drawn for one shared low supply voltage, without assist circuits. Bitcell 0.010 µm². Based on 3 nm nanosheet SRAM operating at a 0.45 V cell supply with assists (0.026 µm² high-density cell, IEEE 2025).

**Efficiency cells.** The low-power standard-cell library of 06E. Based on 22FFL's low-power families.

**Cold-state registers.** Registers that keep state across sleep in a ferroelectric polarization state, with no standby power. Based on FeRAM in production microcontrollers. Sequential logic state in the same blocks is held by the retention flip-flops below.

**Retention flip-flops.** Ferroelectric flip-flops in the core and the LP Island keep their state through sleep with zero standby power. A core resumes in microseconds from the state it retained, and its standby power sits near zero. Built on the same HZO stack as Inversa. Register arrays keep their state through the cold-state registers above; this row covers the sequential logic state.

**Private L1 and L2.** Lunar Eclipse's 128 KB private L1 and 3 MB private L2, on 06E. V1 Lunar Eclipse.

**Wide structures at low power.** The large reorder buffer, register file and predictor tables cost little power at low leakage and low supply voltage.

**Ferro-gated read port.** The read port of the signature cell is gated by an Inversa, which lowers the bit-line swing a sense decision needs.

**Charge-shared bit line.** Bit lines are precharged from charge recovered from the previous read.

**Pulse-latched cold registers.** Cold-state registers hold their value in the ferroelectric polarization, which is bistable, so holding costs no current.

## Lithography and interconnect

**High-NA EUV.** Lithography at parity with 14A. Based on Intel 14A.

**Shared upper metal pitch.** The upper metal matches 04A, so the efficiency die and the compute die bond together. Based on 18A-P design-rule compatibility.

**Efficiency metal stack.** A lower metal stack with reduced capacitance for efficiency logic, with the upper pitch fixed for bonding.

## Core and IPC

**Thread Director cores.** Eight director cores on 06E. They run the Hardware Thread Director's classification and dispatch in dedicated silicon, not in software. Decided by Francis (card, Dec 15, relayed by the coordinator).

**Arctic Wolf (LPE, V1 Darkmont).** The efficiency core on the LP Island: 16 cores in 4-core clusters, 128 KB L1 and 1 MB L2 per cluster, and an 8 MB shared L3. Factory-validated −80 mV undervolt bin. V1 Darkmont.

**Single-cycle wakeup and select.** Wakeup and select close in one cycle across the 9-wide window, because the efficiency clock leaves room for the full loop in one cycle.

**Shallow front end.** Fetch, decode and rename run in fewer stages, so a branch mispredict costs fewer cycles. Based on the 06E core pipeline.

**Subthreshold predictor tables.** Branch predictor tables run in subthreshold, where slow reads stay off the critical path and cost little energy. A shorter fetch-to-rename pipeline, so a branch mispredict costs fewer cycles.

**AVX-512 exclusion.** No 512-bit vector unit on the UHE core, keeping idle power low. V1 Lunar Eclipse.

**Thread Director Class 0.** UHE cores are the first dispatch target for every thread. V1 Lunar Eclipse.

## Accelerators and graphics

**IPU 8.2.** The image processing unit on 06E. 256 MB of SRAM for frame buffers, and 1 GB of eSRAM for LUT storage and AI models. Decided by Francis (card, Dec 15, relayed by the coordinator).

**QuickSync BionzXR.** Eight high-performance cores on 06E for encode and AI upscaling. Streaming decode stays on the efficiency MFX cores, and a copper link carries entropy tables to the IPU 8.2 L3. V1 BionzXR.

**LPNPU.** An always-on 88 TOPS neural engine with an on-chip co-pilot model for thread placement. V1 LPNPU and Solar Eclipse.

**Druid RTU4.** Ray-tracing hardware on the efficiency GPU. V1 Druid.

**Xe4E.** The efficiency GPU on 06E, standby draw under 50 mW for the full die. V1 Druid.

## Analog, decoupling and packaging

**Analog host.** Always-on analog stays on the non-leading node. Based on the rule that analog area does not scale.

**Omni MIM decoupling.** High-density MIM capacitance for the always-on regulator and PLL. Based on Omni MIM on 18A, 397 fF/µm².

**Cross-node Foveros base.** 06E serves as the SRAM base die under another node's logic die. Based on V-Cache and Clearwater Forest on an Intel 3-T base die.
