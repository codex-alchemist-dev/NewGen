# Klangkerne (Intel 14A-E base + Intel 04A SoRT die, with Bang & Olufsen): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Ray traced. In silicon."
- "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top. Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen."
- Badges: "Intel × Bang & Olufsen", "SoRT — Sound Ray Tracing", "Foveros 2.0 · ASSI 2.0", "Dolby Atmos", "DTS:X", "B&O Beosonic", "Hallraum Output Stage", "Tiefton Modal Correction", "AcoustX Native", "No External Codec"
- "Klangkerne began as the codec that ended codecs."
- "Bang & Olufsen already ships Beosonic audio tuning in Ford vehicles — Mustang Mach-E and F-150 among others."
- Stats: "18 mm² Base die · Intel 14A-E", "7.2 mm² SoRT die · Intel 04A", "+38 µm Stack height", "412 mW Peak combined power", "31 mW Raw mode", "1.8 mW Idle leakage"
- "Not a real product · All specifications are fictional" (footer, internal only)

## Kept decisions that touch Klangkerne
- 4 SoRT dies (V1: one). See OPEN-QUESTIONS Q3.
- Klangkerne base tile and SoRT die stacking: no change to the 14A-E base.

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| A1 | 18 mm² base, 14A-E, 2.1 B transistors | KEEP (S) | |
| A2 | 7.2 mm² SoRT, 04A, hybrid bond 0.4 µm pitch, +38 µm | KEEP (S) | Hybrid bond pitch 0.4 µm is aggressive. Label S |
| A3 | 412 mW peak, 31 mW raw, 1.8 mW idle | KEEP (S) | Sum check: TE 210 mW + rest of Klangkerne fine |
| A4 | Motion-to-ear "6.5 ms" full RT, "2.9 ms" raw | PROPOSED (awaiting Francis) | Sonoral says 6.4 ms. Pick one (6.4) |
| A5 | "Ray budget (Core 500) 6,144 ray-paths per 128-sample block; 2.67 ms" | KEEP | 128 / 48 kHz = 2.67 ms, correct |
| A6 | Demo readout "ITD 312 µs at 45°" with Woodworth | PROPOSED (awaiting Francis) | Woodworth ITD = (a/c)(θ + sin θ). With the head radius in the AcoustX sample (0.0875 m) that is ~381 µs at 45°. The 312 µs needs a ~0.0715 m radius. Fix the demo or the number |
| A7 | "Dolby Atmos renderer under 10 ms vs software 50–150 ms" | PROPOSED (awaiting Francis) | Unsourced comparison. Mark S with the test |
| A8 | "Hallraum ... OPPO networking tile's BT/USB negotiation" | PROPOSED (awaiting Francis) | There is no OPPO networking tile in the tile set. Probably Killer S1. Fix (Q15) |
| A9 | "HRTF 720 directions × 2 ears × 256-tap @ 24-bit ≈ 1.1 MB per profile" | KEEP | 720×2×256×3 bytes = 1.106 MB, correct |
| A10 | "Dynamic range 125 dB (32-bit PCM)", "SNR >125 dB" | PROPOSED (awaiting Francis) | Above what current DAC silicon reaches. Mark S or drop to a measured figure |
| A11 | "THD+N <0.005%" | KEEP (S) | |
| A12 | "Headphone drive 200 mW @ 32 Ω" | KEEP (S) | |
| A13 | "Ford × B&O: Beosonic in Mustang Mach-E" | KEEP | Verified: B&O x Ford Mustang Mach-E is a published partnership (B&O corporate page). Mark the source |
| A14 | "Mustang Mach-E and F-150" | PROPOSED (awaiting Francis) | F-150 is not confirmed in the search. Remove until checked |
| A15 | "world's first fully vertically integrated audio stack on a consumer APU" | PROPOSED (awaiting Francis) | Priority claim. Replace with a checkable claim |
| A16 | "Tiefton crossover 180 Hz, 140–220 Hz blend, 24 dB/oct, 48 biquads, 0.9 mW" | KEEP (S) | Internally consistent |
| A17 | Acoustic bake: "2.1 million triangles in, 8,400 out, 250:1" | KEEP | 2,100,000 / 8,400 = 250 |
| A18 | ".ablx: 6-bit material index, 8 × 8-bit absorption, 8-bit scatter" | KEEP | Matches Sonoral and the AcoustX material table |
| A19 | "Sonica ... 0.1 dB granularity", "<1 ms DSP injection" | KEEP (S) | |
| A20 | "Atmos (up to 7.1.4)" | KEEP | |
| A21 | Dolby Vision 2 "significantly enhanced" in Alloy OS | PROPOSED (awaiting Francis) | Licence and certification claim. Verify with Dolby |

## Surpass list
1. Fixed-function acoustic ray tracing with zero frame cost (G as a design: software and GPU acoustic RT exist; S as hardware). Sonoral page numbers: 118 mW vs 1,840 mW CPU (−94%) and 0.0% frame cost.
2. Tiefton: FEM-baked room modes below 200 Hz, reproduced by a 48-biquad bank (S). Precedent: room-mode correction is G in studio gear.
3. Hallraum: per-device transducer profiles loaded from ZAM in under 0.2 ms (S). B&O lineage: Beosonic axes (warm, energetic, bright, relaxed) are B&O's tuning language (G, as shipped in Ford).
4. Lineage: B&O for acoustic tuning, Ford for in-car audio production (G, verified partnership).
5. Motion-to-ear 6.4 ms full RT (S), raw 2.9 ms (S).

## Physics notes for the coordinator
- The 412 mW peak is for the whole tile (base die plus one SoRT die). With 4 SoRT dies (kept), the SoRT share scales with the number of powered dies. Gate the unused dies, so Core 500 draws one SoRT die's share.

## V1 verbatim additions (audit item 4)
- "A standard library ships 48 material presets"; "288 bytes per zone."
- Hallraum table: "Full 1,024-tap FIR inversion + phase correction + individualized HRTF slot" (1.9 ms).
- Sonica: "Direct hardware-native PCM buffers (44.1kHz–384kHz/8–32-bit) with zero-copy ring-buffer management and jitter suppression."
- Spec rows: "Traversal Engine 96M ray-steps/s 210 mW peak"; "Diffraction Unit 2.4M UTD edge evaluations/s"; "Binaural Divergence Unit 512 paths/frame forked 1.08× ray overhead"; "the hybrid-bond handoff ... is 0.02 ms".
