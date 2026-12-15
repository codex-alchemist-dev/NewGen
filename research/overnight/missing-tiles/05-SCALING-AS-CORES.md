# The candidates as scalable "cores" (Francis's principle: scalability through cores)

Francis's Eventide principle (project memory, Dec 15): a hardware scheduler (HWTD) good enough that scheduling more cores is never the problem, then scale as many different kinds of cores as imaginable. So each candidate below is expressed as a replicable unit that the HWTD schedules, and a count per family. Counts are my proposal, not decided.

Families (V1): Atom 500 / Atom Ultra 500 (phones), Core 500 (no Compute tile), Core i500 (Compute, no LP Island/NPU), Core Ultra 500, Core Xeon 500 (X9: 4 Compute, 4 E1080).

| Candidate | Replicable unit ("core") | Atom | Core 500 | Core i500 | Core Ultra 500 | Xeon 500 (X9) | HWTD role |
|---|---|---|---|---|---|---|---|
| A4 power delivery | regulator slice (multiphase cell) per tile/cluster | small LP-only bank | LP bank | full | full | full + dock 48 V stage | pre-programs phase count + setpoint ahead of bursts and tile wakes (V1 "PMIC pre-programmed") |
| B1 memory tagging | tag-check lane in each core's LSU | all cores | all | all | all | all | tag-fault class routing (sync vs async per process) |
| C1 context engine | KV slice (allocator + quantiser + evictor) per Kache bank | 1 slim slice on LPDDR6X (no Kache on Atom) | 1 | 0 (no NPU per V1) | 2 | 4-8 | assigns KV pages to sessions; priority under AFFINITY |
| C2 PQC | NTT/Keccak core | 1 (PSM) | 1 | 1 | 1 + 1 bulk lane | 1 + 2-4 bulk lanes | queue for handshake bursts |
| A2 sensor hub | sensor micro-core + micro-NPU | 2 (dual, like Qualcomm) | 1 | 1 | 1 | 1 | wake vetoes; lowest power class |
| A1 home tile for QAT/DSA/IAA/DLB | engine instance (copy, compress, crypto, queue) | crypto + copy only | 1 copy+crypto | 1 | 1 complex | 2 complexes (one per ZAM pair) | ENQCMD shared work queues = HWTD-visible queues |
| A3 lifecycle monitor | margin/aging agent per core/cluster | per cluster | per cluster | per core | per core | per core (288+ SPE) | retire/re-bin aging cores; pick healthiest 8 UHP for V8 bursts |
| C3 photonic I/O | optical edge chiplet (L200-class) | 0 | 0 | 0 | 0-1 (dock SKUs) | 1-2 | treats a remote package's tiles as another core pool |
| A7 XR vision unit | CV/flow engine + vector DSP | 1 slim | 0-1 | 0 | 1 | 1-2 | kHz deadline class for pose |
| C8 CGRA | processing-element array tile | 0 | 0 | 0 | 0-1 | 1-4 | another schedulable core class (6th class) |

## Notes
- C1 on Core i500: V1 says Core i500 has "No NPU (AI disabled)", so C1 is zero there, but if the GPU's XMX5 runs LLMs on i500, one slice could ride on the GPU instead. Francis's call.
- The C3 row is the most "scalability through cores" item of all: with light leaving the package, the HWTD of one X9 could schedule onto a second X9's cores. V1 already has UPI 1S-8S; this is that idea at photonic bandwidth.
- A3 + V8 HyperBOOST: choosing the 8 healthiest UHP cores per burst is a direct use of the HWTD's existing V8 sequencer (1-4-6-3-8-5-7-2 firing order), not a new scheduler.
