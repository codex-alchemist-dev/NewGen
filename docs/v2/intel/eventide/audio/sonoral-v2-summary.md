# Sonoral™ and AcoustX V2: summary (refreshed round 13)

**Status: everything here is Proposed. Francis decides.** This page is a one-page index. Every figure is copied from [FIGURES.md](FIGURES.md), which holds the latest value per item, and the round files hold the reasoning. SoRT owns the silicon (sort/) and Klangkerne owns the tile and the late tail (tiles/klangkerne/).

## Identity (V1's words, kept)

- "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide."
- "AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine."
- "SoRT never arbitrates: its scheduling domain is the audio block, alone, always."
- AcoustX: "The open, royalty-free API for hardware acoustic ray tracing."

V2 keeps these lines and the page's point. It adds numbers and capabilities.

## Sonoral V2 in figures (worst of five scenes; SoRT T7 + T8, both bake-time)

| | V1 | V2 |
|---|---|---|
| Ray-paths per block, Core 500 die | 6,144 | **743,000 (~121×)** |
| Atom package / Xeon X9 | 12,288 / 24,576 | **393,000 / 2.97 M** |
| Sources per die | 64 | **1,024** (clustered to 256 voices) |
| SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Atom 10.9) |
| Energy per ray-path | 51 nJ | **~1.6 nJ** |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)** |
| Delay-tap resolution | — | **1/64 sample (0.11 mm)** |
| UTD evaluations per die | 2.4 M/s | **256 M/s, 3rd order** |
| HOA order | — | **7th** |
| Full-RT motion-to-ear | 6.4 ms | **6.4 ms default; 4.4 ms Race** |
| Head turn to ear, wired | 6.4 ms | **≈1.3 ms (≈0 perceived); ≈0.36 ms Stream profile** |
| Bit-exact on every tier | "behaves identically" | **Tier-Invariant: up to 303k paths, +23 µW** |
| Scene size (.ablx) | 14–60 MB | **6.1–26 MB** |

## AcoustX v1.3 (draft header: [acx_v13.h](acoustx-v13/acx_v13.h))

- 29 items (X1–X29), with one binary and one header pair as before, and every V1 call unchanged.
- Main additions:
  - latency mode (Race)
  - late pose with prediction
  - Tier-Invariant mode
  - 16 custom material slots
  - MPEG-H bridge (Sony 360 Reality Audio)
  - SOFA HRTF import
  - one loader for many vendors
  - traced reverb-zone hints
  - batched occlusion
  - **Zone Streaming with Horizon Tail**
  - source-to-zone routing
- Capability bits mark the spec level of the implementation, never the tier (V1: "Feature-uniform · quantity-scaled").
- Conformance (CTS 1.3) has 12 families, including a 10-million-block soak with zero misses. A full run is about 34 device-hours per implementation ([acoustx-round-11.md](acoustx-round-11.md)).

## The round-9 to round-13 idea: Horizon Tail

The SoRT store holds the listener's neighbourhood: 15 rooms, or 3.8 on Atom. A ray that leaves that neighbourhood through a portal is not lost. It hands its energy to the far zone's measured reverb, which Klangkerne plays back delayed and band-shaped, fed by that zone's own sources. The IR stays complete at any scene size. On Atom this tail carries 10–18% of the path energy, and on S5 tiers under 7%. End-to-end cost is about 1–2 mW in a typical scene.

## Open for Francis

C8 (118 mW vs a full-rate TE), SOFA import openness, the 128-object cap, listener slots 4 or 8, and the V1 conflicts in [sonoral.md](sonoral.md) §6b. Those are: 6.4 vs 6.5 ms, "five blocks", Atom BLAS home, phone tier naming, "zero watts" vs 1.8 mW, and Sonica naming.
