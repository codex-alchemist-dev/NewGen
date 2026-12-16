# Round 69: DBG1 trace depth

This is research only, and everything here is proposed. The script is `trace_depth.py` and its output is in `.out`.

The 64 MB Kache ring holds only ~8 ms of a full-system trace at 8 GB/s, under one 120 Hz frame. That is too short to catch a frame-time bug.

## Anchors
- Intel PT is already packetised and compressed: "typically … less than 1 byte per instruction", and "be prepared to have at least 100 MB/s of encoded data" (easyperf).
- I found no published ratio for further compressing PT (a Georgia Tech gzip experiment reports savings only in figures). Extra compression is taken as 1.5-3× (A), and shown at 2×.

## Depth by option (75 % of the buffer before the trigger, 25 % after)
| Store | Full system, 8 GB/s | 8 cores × 100 MB/s | 1 core |
|---|---|---|---|
| X9 Kache ring, 64 MB | 7.8 ms (0.7 frame) | **78 ms (7 frames)** | 0.6 s (56 frames) |
| X9 ZAM spill, 16 GB (0.8 % of 2 TB) | 2 s, 82 mW, 0.019 % of ZAM bandwidth | 20 s, 8 mW | 160 s |
| Atom LPDDR6X carve-out, 256 MB | capped (A) | 0.31 s (28 frames), 34 mW | 2.5 s |
| Atom SRAM, 4 MB (A) | n/a | 5 ms | 39 ms (3.5 frames) |

Extra 2× compression doubles every figure.

## Answer
- **(a) Selective, trigger-based capture matters most.** Tracing the 8 cores on the frame's critical path, instead of all 372, gives 7-14 frames before the trigger in the existing 64 MB ring. Round 61's rule is unchanged: the ring exists only while a trace is armed, from K2's quota.
- **(b) Compression helps only modestly**, because PT-class packets are already compressed. It adds 1.5-3× (A).
- **(c) Spilling to ZAM** is the long-capture mode on X9 and Core 500, which both have ZAM. It gives seconds to minutes of trace for 1-82 mW, at ≤0.02 % of X9's ZAM bandwidth. Core 500's capture is shorter in proportion to its smaller ZAM carve-out.
- **Atom has no Kache or ZAM.** It uses an LPDDR6X carve-out (256 MB, allocated only while armed) and trace is capped at ~1 GB/s (A). At 8 GB/s, trace would take 5-8 % of LPDDR6X bandwidth (A: ~100-150 GB/s). Atom's on-die SRAM holds only a few frames, even for one core.

## Pairing with the Jank Ledger (tile-tech A1')
The Jank Ledger already records frame-deadline misses, so it is the natural trigger. When it logs a miss, DBG1 freezes the ring, keeping the 75 % before the trigger and 25 % after. The developer then gets the trace of the ~7 frames leading up to the jank, plus the ledger entry that names the frame.

Trade-off: the trigger fires only on frames the ledger flags. Jank too subtle for the ledger is not captured unless a manual trigger is used.

## Proposed defaults
| Family | Default capture | Long capture |
|---|---|---|
| X9 | Selective 8-core trace, 64 MB Kache ring, Jank Ledger trigger | ZAM spill, opt-in |
| Core 500 | Same as X9 | ZAM spill, shorter |
| Core i500 / Core Ultra | Kache ring | DDR6 spill, opt-in (A) |
| Atom | 256 MB LPDDR6X carve-out at ≤1 GB/s, Jank Ledger trigger, only while armed | — |

## Sources
- easyperf, "Intel Processor Trace" (2019): https://easyperf.net/blog/2019/08/23/Intel-Processor-Trace
- Georgia Tech ISTC-ARSA, "Intel PT Data at Rest: A Compression Experiment": https://istc-arsa.iisp.gatech.edu/intel-pt-data-at-rest-a-compression-experiment.html (no numeric ratio in the text)

> **Update (round 84):** X9 has 376 cores (round 76), not 372; the 8-core selective capture is unchanged.

> **Update (round 105):** PT runs at "hundreds of MB/s per core" (perf manual). At 300 MB/s the 64 MB ring holds ~2.4 frames before the trigger. Use a rate-sized ring (64-192 MB, only while armed) or ZAM spill to keep ~7 frames. See round105/110.
