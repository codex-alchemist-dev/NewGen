# Sonoral (Intel SoRT microarchitecture): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Sonoral™ is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide."
- "Five blocks. One deadline."
- "Seven resolvers. Zero shaders."
- Badges: "SoRT · Sound Ray Tracing", "AcoustX Conformant", "Intel 04A · 7.2 mm²", "96M ray-steps/s Traversal Engine, per cluster", "2.67 ms Audio-block deadline", "1–4 clusters Feature-uniform · quantity-scaled", "118 mW Benchmark scene, audio workload"
- Benchmark table: CPU software 1,840 mW / 62 ms / −4.1% fps; GPU compute 1,120 mW / 41 ms / −7.8% fps; GPU RTU-shared 640 mW / 18 ms / −11.2% fps; SoRT 118 mW / 6.4 ms / 0.0%.

## Kept decisions
- 4 SoRT dies in the X9 package (see klangkerne.md and OPEN-QUESTIONS Q3).

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| S1 | 96M ray-steps/s per cluster, 210 mW peak | KEEP (S) | |
| S2 | "Cluster ×1 / ×2 / ×4" for Core 500 / Laptop / Xeon 500 | CHANGED | With 4 dies, use "one cluster per die" (Q3) |
| S3 | Ray budget 6,144 / 12,288 / 24,576 paths per block | KEEP | Ratio check: 6,144 × 2 = 12,288, × 4 = 24,576, correct |
| S4 | "Max concurrent sources 64 / 128 / 256" | KEEP | |
| S5 | "a 9 ns bLLC round-trip would cost ~22 potential ray-steps per fetch" | FLAG | Arithmetic error. 96M steps/s = 0.096 steps/ns. 9 ns is ~0.9 steps, not 22. Fix |
| S6 | "bLLC round-trip from SoRT 9 ns" | PROPOSED (awaiting Francis) | ZAM page says Kache Kore ~8 ns. Pick one, 8 ns |
| S7 | "Motion-to-ear 6.4 ms" | PROPOSED (awaiting Francis) | Klangkerne says 6.5 ms. Pick 6.4 |
| S8 | Material LUT "8 KB · 1-cycle · 0.4 ns" | KEEP (S) | 1 cycle at ~2.5 GHz = 0.4 ns |
| S9 | Acoustic BLAS "14–60 MB/scene vs 400 MB–1.2 GB graphics BLAS" | KEEP (S) | Ratio of 2.1M to 8.4k triangles is 250, so the BLAS size gap is plausible |
| S10 | "Bake ~4 s per reverb zone for the Tiefton FEM solve on a Core 500 dev machine" | KEEP (S) | |
| S11 | Benchmark "Counterargument, kept on record" on dual-GPU | KEEP | Good honest note, keep it |
| S12 | "Druid GPU's RTU4" | KEEP | Druid is Xe4E on 06E |
| S13 | "SoRT: 2,048-tap staging buffer", "8-frame history" | KEEP (S) | |

## Surpass list
1. Fixed-function acoustic ray tracing at 118 mW versus 1,840 mW CPU (S, same number on both pages).
2. Feature-uniform tiers: same UTD and binaural math on every tier, scaled by ray count (S as a design; determinism is a real property of fixed silicon).
3. The 0.0% frame cost claim (S): no shared hardware with render. Compare the time-sliced RTU4 case (−11.2% fps), which is the GPU alternative.
4. Lineage: B&O for the tuning side and Intel's silicon teams for SoRT. Sony for nothing here (keep Sony off audio pages).

## Open items
- S5, S6, S7 must be fixed before a page is built.

## V1 verbatim additions (audit item 4)
- HRTF row: "HRTF set 720 directions × 2 ears × 256-tap FIR @ 24-bit ≈ 1.1 MB/profile · ZAM load <0.2 ms".
- "With a generic 720-direction HRTF set, front/back confusion remains the realism ceiling."
- Spherical spreading: "Spherical spreading (1/r) plus ISO 9613 per-band atmospheric absorption, held in ROM."
- Material LUT: "6-bit material index into the local 8 KB LUT: 8 absorption bands × 16-bit, single-cycle."
- Tiefton crossover (Klangkerne page): "the crossover to geometric ray tracing sits at 180 Hz".
- Traversal Engine: "96M ray-steps/s @ 210 mW peak".
