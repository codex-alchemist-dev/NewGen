# Sonoral™ and AcoustX V2: summary (refreshed round 13)

> **REJECTED pitch (Francis, Dec 18 2026).** Francis rejected all V2 pitches because many assumed Atom SKUs use ZAM. V1 Atom 500 and Atom Ultra 500 have on-package LPDDR6X only (no ZAM, no Kache Kore); Core i500 has DDR6 (no ZAM) but does have Kache Kore. Francis also ruled that SoRT owns all sound-ray-tracing hardware (Sonoral = the open-source model, AcoustX = the Intel driver). Hardware sections were moved to [sort/](sort/README.md); current hardware figures: [sort/V2-REPORT.md](sort/V2-REPORT.md). Kept below for the record.

**Status: everything here is Proposed. Francis decides.** This page is a one-page index. Every figure is copied from [FIGURES.md](FIGURES.md), which holds the latest value per item, and the round files hold the reasoning. SoRT owns the silicon (sort/) and Klangkerne owns the tile and the late tail (tiles/klangkerne/).

## Identity (V1's words, kept)

- "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide."
- "AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine."
- "SoRT never arbitrates: its scheduling domain is the audio block, alone, always."
- AcoustX: "The open, royalty-free API for hardware acoustic ray tracing."

V2 keeps these lines and the page's point. It adds numbers and capabilities.

## Sonoral V2 in figures

> **Moved to SoRT (Dec 18).** The figure table was hardware (paths per die, mW, Atom). It now lives in [sort/V2-REPORT.md](sort/V2-REPORT.md); the old table is kept in [sort/pipeline-and-power.md](sort/pipeline-and-power.md).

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
