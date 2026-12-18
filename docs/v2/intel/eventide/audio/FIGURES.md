# Sonoral™ and AcoustX V2: figure sheet (latest value per item)

**Status: every figure is Proposed.** Francis decides. **Complete report: [REPORT.md](REPORT.md).** One row per item, newest round wins. Estimates unless marked measured. Detail and reasoning live in the round files: [sonoral.md](sonoral.md), [sonoral-round-2.md](sonoral-round-2.md) … [sonoral-round-5.md](sonoral-round-5.md); round 8 = consistency audit against SoRT round 4 ([sort/round-4.md](sort/round-4.md)), model section R8; round 9 = per-tier power + X28 Zone Streaming ([round-9.md](round-9.md)); round 10 = AcoustX v1.3 draft header ([acoustx-round-10.md](acoustx-round-10.md), [acx_v13.h](acoustx-v13/acx_v13.h)); round 11 = CTS 1.3 test-vector plan ([acoustx-round-11.md](acoustx-round-11.md)); summary: [sonoral-v2-summary.md](sonoral-v2-summary.md); round 16 = fixed CTS bake + X30 ([acoustx-round-16.md](acoustx-round-16.md)); round 15 = T7/T8 bake cost measured + SoRT Horizon Tail answers ([sonoral-round-15.md](sonoral-round-15.md)); round 14 = read-back: every round file carries a "Superseded figures" note; round 13 = Horizon Tail end to end + X29 ([sonoral-round-13.md](sonoral-round-13.md)); round 12 = Horizon Tail on SoRT ([sonoral-round-12.md](sonoral-round-12.md)) + figures moved to SoRT round 5 (five scenes, [sort/round-5.md](sort/round-5.md)); [acoustx.md](acoustx.md) … [acoustx-round-5.md](acoustx-round-5.md). Model: [`tools/sonoral_model.py`](tools/sonoral_model.py); bake timings: [`tools/bake_bench.py`](tools/bake_bench.py).

R4 route (S5 treelet cache) and Atom A are **favoured by Francis, proposed**.

## Sonoral: throughput and power

| Item | V1 | V2 (latest) | Round |
|---|---|---|---|
| Ray-paths per block per die, Core 500 | 6,144 | **743,000** (~121×, worst of five scenes, SoRT round 5 with T7 SAH tree + T8 foliage volumes, both bake-time only); 80× (492k) without T8, 59× without T7; ~134× lane cap | 12 |
| Atom package (2 dies) | 12,288 | **393,000** (~32× per die, worst of five, T7 + T8 + wavefront); 11× without T8 | 12 |
| Xeon / X9 (4 dies) | 24,576 | **2.97 M** | 12 |
| Ray-paths behind every IR (8-frame history), Core 500 / X9 | 49,152 / 196,608 | **5.9 M / 23.8 M** | 12 |
| Sources (SoRT S6), Core 500 / 2-die / X9 | 64 / 128 / 256 | **1,024 / 2,048 / 4,096**; clustering to 256 voices adds 18–34% ray energy (SoRT round 5, measured) | 2, 12 |
| Whole-SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Core 500); 10.9 mW (Atom); 5.8 / 27 mW without T8 | 12 |
| Energy per ray-path | 51 nJ | **~1.6 nJ** (scaled to 121×) | 12 |
| SoRT peak per die | 210 mW TE | **346 mW** (TE + DU + BDU + IRA) | SoRT r2 |
| Whole audio chain, reference scene | — | **≈46 mW** (SoRT + Klangkerne); Klangkerne joint table 42–48 mW, 49–55 with S7 late paths (+6.8) | 3, 8 |
| Per-tier SoRT power, 6,144 / 24,576 / 100k paths | — | **4.7 / 13.8 / 49.8 mW** (Kache tiers, 121×); Atom 10.9 / 41.4 / 167 mW | 12 |
| X9 inter-die IR merge, 16 listeners | — | **2.95 GB/s, 1.2 mW** | 4 |
| Dispatch imbalance (static hash) | — | **0.8–3.1%** (2σ) | 4 |
| Ray coherence sorting | — | **always on for Atom; HWTD's choice elsewhere** | 5 |

## Sonoral: latency

| Item | V1 | V2 (latest) | Round |
|---|---|---|---|
| Full-RT motion-to-ear, default block | 6.4 ms (Klangkerne 6.5) | **6.4 ms** (unchanged default) | 2 |
| Short block (64 samples, opt-in) | — | **5.1 ms** | 2 |
| Race + 64-sample pickup | — | **4.4 ms worst / 3.7 ms mean** | 2 |
| Deterministic Race (Tier-Invariant) | — | **4.4 ms** to ~197k paths (K = 1); 5.7 ms at 303k (K = 2) | 4–12 |
| Head turn to ear, wired, 8 kHz IMU (Klangkerne R6) | 6.4 ms | **≈1.3 ms physical, ≈0 perceived** | 3 |
| Head turn, Wi-Fi headset | — | **4–6 ms** physical | 3 |
| Head turn, wired, Stream profile (per-sample Hallraum, Klangkerne R8) | — | **≈0.36 ms** physical (≈0.53 ms with 8-tap look-ahead); Klangkerne analog out only | 8 |
| Blocking stage | — | **Hallraum output, 0.95 ms** in the default and low-latency profiles; removed in the Stream profile | 3, 8 |

## Sonoral: precision and reach

| Item | V1 | V2 (latest) | Round |
|---|---|---|---|
| Delay-tap resolution | "high-precision path length" | **1/64 sample = 0.11 mm** | 2 |
| Doppler resolution | — | **4.2 cm/s per block (0.2 cents)** | 2 |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)**, halls to ~29,000 m³ | 2 |
| UTD evaluations per die | 2.4 M/s | **256 M/s**, up to 3rd order | 2 |
| HOA order | not stated | **7th (64 channels)**, +3.3% path energy | 2 |
| Material LUT | "8 KB" (V1 arithmetic) | **1 KB** (2 KB with transmission) | 1 |
| Resolvers | 7 | **7** (transmission folded into material fetch) | 1 |
| Band centres | 8 octave bands | **125 Hz – 16 kHz (ISO)** | 3 |
| Listener slots per die | 1 (V1 samples) | **4** (8 open, Q7) | 2 |

## .ablx V2 (round 7, [ablx-v2.md](ablx-v2.md))

| Item | V1 | V2 | Round |
|---|---|---|---|
| Bytes per proxy triangle | ~76 B (implied) | **~33 B** | 7 |
| V1's 14–60 MB scene | 14–60 MB | **6.1–26 MB** (2.3× smaller) | 7 |
| Rooms held in S5 (4 MB) / Atom store (1 MB) | — | **15 / 3.8** rooms of 8,400 triangles | 7 |
| Refill all of S5 from ZAM | — | **≤0.76 ms** (under one block) | 7 |
| New fields | — | transmission (8 × 8-bit), thin-partition bit, zones and portals, surface palette | 7 |

## Bake (measured on this container, one 2.1 GHz Xeon core)

| Stage | Measured |
|---|---|
| QEM decimation 2.1 M → 8,400 triangles (250:1) | **5.1 s** |
| Diffraction-edge flagging | **7.7 ms** |
| 48-mode low-frequency solve, 100 m³ room | **0.37 s** (V1 Tiefton FEM: ~4 s per zone) |
| 50k-triangle re-bake region on 8 CPU cores (estimate) | **~15 ms ≈ 6 blocks** |
| T7 SAH acoustic BLAS build (SoRT builder, one core) | **~0.2 M tris/s; 64 ms per room; 0.9–20.6 s per whole scene** (2.1–2.3× median split) |
| T8 foliage volumes | **halves forest triangles (1.92 → 0.95 M); SAH build 10.0 → 4.7 s** |

## AcoustX v1.3 draft

| Item | V1 (v1.2) | v1.3 draft | Round |
|---|---|---|---|
| compat.h power vs software | −94% | **−99.7%** | 2, 4 |
| listener.h over compat | +9% | **≈+4%** | 2 |
| compat features | traversal, distance, air, Doppler, materials | **+ wall transmission** | 4 |
| Material slots | 48 presets | **48 + 16 title slots = 64** | 2 |
| Codec bridge | Atmos, DTS:X | **+ MPEG-H (Sony 360 Reality Audio)**, up to 128 objects per stream clustered to each target | 2–4 |
| Target limits | — | Atmos 128 (PC) / 16 elements (home); DTS:X 32; MPEG-H L5 128 core ch.; 360RA 10/16/24 (verified) | 3–4 |
| Tier-Invariant mode | "behaves identically" | **bit-exact IR on every tier**; +23 µW; max 303k paths (Atom lowest) | 2–12 |
| Determinism boundary | — | IR readback + Klangkerne mix on the on-tile clock; not across async clocks | 3 |
| IR swap in invariant mode | — | **K partitions after commit**, K from the scene record only; overrun keeps old IR to next K boundary and logs a CTS failure; Q1.15 crossfade (Klangkerne PR 591) | 4–6 |
| Conformance (CTS 1.3) | badge only | **13 families** (7 + late pose, Zone Streaming/Horizon Tail, occlusion, codec bridge, zone hints, vendor bake); golden scenes ship pre-baked (fixed SAH builder, seed, SHA-256); 10 M-block zero-miss soak (7.4 h); ~34 device-hours per implementation | 2, 11, 16 |
| CTS golden data (acx-ref) | — | **87 s per 10⁸-path scene; 4.8 h for 200 scenes** | 4 |
| Loader | acx.dll | **Working Group loader + vendor drivers** | 4 |
| HRTF profiles | device default | **SOFA (AES69) import, opaque handle**; 98 KB HOA decoder per profile | 3 |
| Occlusion records | callbacks | **20 B per source per block** | 5 |
| Zone hints | parametric hints | **traced RT60 per band, 32 B per zone per block** | 5 |
| Zone Streaming (X28) | whole scene in bLLC | **neighbourhood resident (15 rooms S5 / 3.8 Atom), 50 µs per room refill, Horizon Tail for rays leaving the set; ≤22 µW** | 9 |
| Horizon Tail (rounds 12, 15) | — | **portal = reserved "portal material" LUT entry + 64-bit zone-residency mask (no new bit per primitive); 12–13 pJ per hit (SoRT r6); ≤1.2 mW at 25% leak (17 pJ bound); 40 B record per zone to Klangkerne** | 12, 15 |
| Horizon Tail end to end (round 13, with Klangkerne round 14) | — | **~1–2 mW typical (8–16 far zones), ≤3.5 mW Klangkerne + ≤1.2 mW SoRT worst case; 300 ms far-zone lines in ZAM (1.8 MB for 64); X29 source→zone id** | 13 |

## Open for Francis

C8 (118 mW vs a full-rate TE), SOFA import open to all titles or first-party only, the 128-object cap, listener slots 4 or 8 (Q7: Klangkerne says it doesn't limit this; about 2.6 mW per extra listener on Klangkerne), plus the V1 conflicts in sonoral.md §6b.
