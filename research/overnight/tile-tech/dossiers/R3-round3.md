# Round 3 speculation: "scalability through cores" pass on every tile

Theme: Francis's Eventide core principle. A hardware scheduler good enough that adding more "cores" is never the problem, then scale every block as cores. For each tile: which of my proposals become scalable cores, how the core count scales across SKUs, and what the HWTD/director core does with them. Each item is checked against V1 and decided items before it's listed.

## R3-1 · CPU: Hardware Task Rings as the scaling enabler (builds on dossier 01)
- Task-handoff overhead sets how small a task can usefully be. Assuming ≤10% overhead is acceptable:
  - OS dispatch at ~2–5 µs per hop needs tasks of ≥20–50 µs.
  - A hardware ring hop at ~50 ns (V1 HWTD decides in <100 ns) needs tasks of only ≥0.5 µs.
- That is a **40–100× finer grain**, so fine-grained work (physics islands, audio voices, ECS systems) can spread across all 5 core classes and every octet. More cores keep paying off instead of stalling on dispatch.
- **Verdict: PROPOSED.** This is the CPU-side half of "the scheduler is never the problem".

## R3-2 · HWTD: one Thermal Twin per director core
- C10 shows a full-package twin costs ~0.4 GFLOP/s. Splitting it per director core (one per compute tile, one per GPU, and the root core) gives each a local twin of its own tile.
- The root core couples boundary temperatures every ~100 µs.
- **Scaling:** Atom (1 director) runs one small twin; X9 (~8 directors) runs 8 twins plus the root.
- **Verdict: PROPOSED.** It follows the decided director-core hierarchy.

## R3-3 · ZAM: "stack cores" in the base die (refines Z2/Z3/Z5 and R2-ZAM-1)
- Each ZAM stack's base die gets a small controller core that owns that stack's:
  - temperature-driven refresh steering (C11),
  - decode engines,
  - tiering counters.
- **Scaling:** the decided capacity ladder (X9 8 stacks, X7/U9/I9 6, mid 4, C/low-U 2) gives 8/6/4/2 stack cores with no SKU-specific logic.
- The MC tile's two ZAM controllers become the schedulers that coordinate the stack cores, rather than doing every job themselves.
- **Verdict: PROPOSED.** It matches the decided "ZAM base-die logic kept".

## R3-4 · Klangkerne: one Wave Lane per SoRT cluster
- V1 rule: "feature-uniform · quantity-scaled", 1/2/4 clusters by tier. Put one Wave Lane in every cluster so every tier has live low-frequency wave acoustics. Only the window size scales (sims/audio_wave_lane.py):

  | Tier | Clusters | Window | Approx. power |
  |---|---|---|---|
  | Core 500 | ×1 | 20×20×5 m at 200 Hz | ~4 mW |
  | Laptop | ×2 | 30×30×10 m at 200 Hz | ~17 mW |
  | Xeon 500 | ×4 | 30×30×10 m at 250 Hz, or a 60×60×20 m hall at 200 Hz | ~41 mW, or ~135 mW for the hall |

- **Verdict: PROPOSED.** The same determinism argument V1 makes for rays.

## R3-5 · FOveros 2.0: ring banks as cores
- Each tile's photonic port is a bank with its own Wavelength Follow loop, its own Spare Colours and its own trim table. A tile adds bandwidth by adding banks, and every bank is identical.
- **Scaling:** Atom with no photonic zone has 0 banks and copper only. X9 has dozens.
- **Verdict: PROPOSED.** Bank count becomes a SKU knob, like core count.

## R3-6 · HNPU/LPNPU: GEMV lanes sized to bandwidth (refines R2-NPU-1)
- **Sizing rule:** lanes = weight bandwidth × weights per byte ÷ clock.
  - Weights from Kache at ~1 TB/s in INT4 (2 weights/byte) at 2 GHz → **1,024 MAC lanes**, about a 32×32 block (~1–2% of a 128×128 array's MACs).
  - LPNPU at ~0.2 TB/s → ~200 lanes.
- **Scaling:** GEMV lanes scale with the memory port, not with TOPS. Each NPU gets exactly as much decode compute as its bandwidth can feed.
- **Verdict: PROPOSED.**

## R3-7 · Display / 2DKR / XeSS: per-pipe cores
- **Puretone Mapper** (dossier 15): one per display pipe. V1 has 6 simultaneous displays, so 6 mappers on X9 and fewer on small SKUs.
- **Glass Unit** (R2-2DKR-1): one per composition plane.
- **Refresh-locked frame generation** (dossier 09): one generation context per display, each tied to that display's own refresh clock. This is what makes mixed-refresh multi-monitor setups work.
- **Verdict: PROPOSED.** The pipe count is already V1's scaling unit, so this adds no new SKU complexity.

## R3-8 · IPU / BionzXR / MFX: per-stream cores
- **IPU:** one ISP context core per sensor, with multi-camera genlock across them (dossier 13).
- **MFX AV2:** encoder cores scale per stream. V1's QuickSync MFX cores for Zoom/Netflix-class work stay as they are; AV2 film-grain synthesis is a per-decoder block.
- **BionzXR:** Francis's 8 full Sony-class cores stay the unit. This pass adds nothing new to BionzXR.

## R3-9 · PSM: a trusted-device core in every tile
- Build "every tile a trusted device" (dossier 18) as one small root-of-trust core per tile:
  - Caliptra-class, measuring and attesting its own tile over TDISP.
  - Pluton 2.1 + EGP (V1 dual root) stays the platform root that collects the measurements.
- **Scaling:** tile count drives RoT core count. Atom has few, X9 has ~40.
- **Verdict: PROPOSED.**
