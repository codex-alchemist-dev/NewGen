# Round 13: test, debug and manufacturing (all proposed)

This is research only, not V2. Francis decides every item. The numbers come from `dft_model.py` / `.out`. **A** marks my assumption; **G** marks a public or V1 figure.

## V1 baseline (verbatim)

- **Hub page:** "Tiles built on 14A-E … Mature High-yield baseline … >98% Tile yield rate". It also describes "Wider design rules for higher yield".
- **Darkmont:** "The −80mV undervolt certification is not a user-applied overclock — it is a factory-validated bin. Every Darkmont core in every Eventide APU is tested and certified".
- **Hub page:** "Turbo Boost Max 5.0 … Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data."
- **Thread Director:** it "receives telemetry from every tile".
- **PSM CSME:** "remaining active even during suspend, hibernate, or standby. Enables wake-on-LAN, remote diagnostics, and always-available out-of-band channels."
- **Xeon only:** "Intel® Run Sure Technology … machine-check recovery, memory mirroring, and rank-sparing".
- **Tiles on package** (SKU pages): Atom A3 13, Atom Ultra P9 14, Core Ultra HX 18, X9-599HKX 24.

**Zero V1 hits** (all page text + 107 SKUs): self-test / BIST / In-Field Scan, silicon lifecycle / margin agents, DFT / JTAG / scan / IEEE 1838, debug / trace, RMA / failure analysis, known-good-die, burn-in.

**Already proposed in this research:**
- **A3 Silicon Lifecycle Monitor** (round 1, rank 7): margin, aging, droop and leakage monitors in every tile; In-Field Scan on idle cores; a signed health log.
- **R6** (round 6): FOveros CRC, retry and lane sparing.

This round turns A3 into concrete parts and adds the manufacturing and debug side.

## Reference points (checked live)

- **Intel In-Field Scan** ([kernel docs](https://docs.kernel.org/6.15/arch/x86/ifs.html)): "a hardware feature to run circuit level tests on a CPU core". It covers Scan at Field (SAF) and SBAF, which reuses the manufacturing screening suite. During SAF "ALL THREADS ON THE CORE ARE EFFECTIVELY OFFLINE", for up to 200 ms.
- **IEEE 1838-2019** ([IEEE SA](https://standards.ieee.org/ieee/1838/5073)): a "die-centric standard" for dies in a multi-die stack. It defines die-level features that form a stack-level test architecture for "(1) intra-die circuitry and (2) inter-die interconnects", both pre- and post-stacking. Its keywords include primary and secondary test access ports and a flexible parallel port. Its focus is TSVs, but it doesn't preclude other interconnects.
- **proteanTecs on-chip agents** for margin and SDC monitoring at hyperscale ([Arm community blog](https://developer.arm.com/community/arm-community-blogs/b/servers-and-cloud-computing-blog/posts/proteantecs-monitoring-for-arm-solutions); [OCP SDC paper](https://www.opencompute.org/documents/6533-emea25-paper/)). I confirmed these titles exist but did not read the documents in full tonight.

## Coverage and proposals

| Item | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| **In-field self-test** | None named. V1's "factory-validated bin" and TBM 5.0 profiling imply test infrastructure but don't name it | **Gap** (= A3, made concrete) | **MF1. HWTD-scheduled In-Field Scan + array BIST on idle cores, GPU tiles and NPUs.** The HWTD already knows which cores are idle. At IFS's 200 ms per core, sweeping all 372 X9 cores costs 74 core-seconds a day, which is 0.09 % of one core-day; Atom costs 4 s. Add known-answer tests for XMX5, HNPU and LPNPU, because silent data corruption in AI math is the current hyperscale concern. Failures go into A3's signed health log, and the HWTD retires or re-bins that core (A3's push). Every family. |
| **Silicon lifecycle / margin agents** | TBM 5.0 "continuous per-core voltage-frequency profiling" | **Partial.** V1 names the profiling but not the sensors under it | **= A3** (unchanged): margin, aging and droop agents in every tile, ~0.2-0.5 % area. This is the sensor layer TBM 5.0 and V8 HyperBOOST already rely on. |
| **DFT / JTAG over FOveros** | None | **Gap** | **MF2. Photonic stack test access, an IEEE 1838 analogue for FOveros 2.0.** 1838 assumes electrical TSVs, but FOveros tile-to-tile links are optical. Each tile therefore gets (a) a 1838-style die wrapper with a small electrical primary test port through the package for pre-bond/KGD test, and (b) built-in optical loopback plus per-lane eye-margin monitors for post-assembly test. 448 Tbps is ~4,000 lanes at 112 Gbps (A); a 1 ms margin sweep per lane takes ~62 ms with 64 parallel monitors. In the field, the same monitors feed R6's lane sparing. Every family. |
| **Known-good-die economics** | ">98% Tile yield rate" (14A-E) | **Implied, not stated** | **MF3. KGD test as a named stage.** At V1's 98 % per tile with no die-level screening, compound package yield is 76.9 % (Atom, 13 tiles), 69.5 % (Core Ultra HX, 18) and 61.6 % (X9, 24). With 99 % KGD test coverage it becomes 99.7 / 99.6 / 99.5 %. Bond yield is the next limit: at 99.9 % per hybrid-bond interface (A), ~30 interfaces give 97 % on X9, so spare lanes (R6) and spare cores matter at assembly as well as in the field. This needs MF2's pre-bond test port. |
| **Debug / trace** | None | **Gap** | **DBG1. Cross-tile trace hub with a global FOveros timestamp** (Intel Trace Hub precedent). Debugging a hardware-coherent, 24-tile photonic fabric needs time-aligned traces from every tile. 8 GB/s of trace is 0.014 % of FOveros bandwidth, and a 64 MB Kache ring holds an 8 ms window (A). Locked by the PSM in production and unlocked by signed debug tokens. Every family. |
| **RMA telemetry** | CSME "remote diagnostics … out-of-band" | **Partial** | **MF4. Signed "black box" for RMA.** The last N MCA records, health-log deltas, thermal-path R (TH2) and brownout events go into C7 MRAM, so they survive power loss. The PSM signs the record and it is readable through V1's out-of-band CSME channel, so a failed unit can be triaged without booting the OS. Every family; Xeon/vPro fleets most. |

## Short read

- **V1 implies test but never names it** ("factory-validated bin", ">98% tile yield", TBM 5.0 profiling). MF1-MF4 + DBG1 name the infrastructure those claims rest on, so this round adds rather than corrects.
- **The headline number is MF3.** A 24-tile X9 at 98 % per tile ships ~62 % good packages without known-good-die test, and ~99.5 % with it. That makes the KGD test port (MF2a) non-optional for an Eventide-scale tile count.
- **MF2 is the most NewGen-specific item.** FOveros 2.0's optical links need an optical version of IEEE 1838: loopback plus eye-margin monitors that double as R6's field lane-sparing sensors.
- **Area:** A3 agents ~0.2-0.5 % per tile; MF2 monitors and wrappers are small per lane; DBG1 and MF4 are logic in the PSM, HWTD and C7. No new tile.


**Update (round 76):** V1's X9 has 376 physical cores, not 372. MF1 becomes ~75 core-seconds a day; no verdict changes.
