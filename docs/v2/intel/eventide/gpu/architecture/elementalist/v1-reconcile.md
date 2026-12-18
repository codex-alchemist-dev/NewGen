# V1 read-through and reconciliation (Francis rule, Dec 15)

Francis: read the V1 page and the surrounding V1 pages thoroughly; V1 outranks outside research. Read in full: Intel/Eventide/GPU/Elementalist (all six sections + cross-reference). Scanned for Elementalist/Xe5/XMX5/RTU5/E1080: Eventide hub, Druid, 2DKanvas, Tile/ZAM, Tile/Display.

## V1 facts the V2 notes had wrong or missing (fixed here)
1. **L2 is 12 MB per tile (48 MB x4)** on the V1 Elementalist page (bumped from 8 MB). The floorplan model assumed 64 MB "not stated on the page". It is stated. V2 never changed it, so L2 = 12 MB. Area effect: L2 on the base die shrinks from ~5.6 to ~1.1 mm2.
2. **Kachelraster 2 MB bin buffer per raster cluster is "shared with L2"** (V1). Because L2 moves to the base die (kept), the bin buffers stay on the logic die as their own SRAM: V2 blends, OIT k-buffer and Gaussian-splat sort run there at 8 px/clk/core. ~14 raster clusters x 2 MB = 28 MB, ~+3.7 mm2. E1080 logic die ~305 -> ~309 mm2. (Internal layout call, this thread.)
3. **L0d 16 KB per core (private) and L0i per 16-core cluster** (V1) stay on the logic die. They are what hides the +1-2 cycles of moving L1/SLM to the base die, which makes that kept move safer.
4. **XMX5 512 KB L1 AI SRAM per cluster** (V1) stays on the logic die beside XMX5 (~7 MB per tile). It is separate from the V2 ~256 KB/core accumulator SRAM.
5. **KPA (Kache Kore Prune Array) sits in the tile L3 and in Kache Kore bitlines** (V1). V2's L3 is the 512 MB stacked die, so the KPA pruning ALUs live in that L3 die.
6. **V1 RTU5 "never builds trees"**: V2 keeps this. BVH build/refit stays on SBP (CPU core classes) + PHR + KPA; V2's DGF decode, HSU and sorting do not build trees.
7. **V1 fixed resolvers** (free motion vectors, SH probe resolver, silhouette resolver, GI-proxy BLAS), **VRS 3.0 via LPNPU**, **Sampler Feedback Streaming**, **XeAPO**, **2DKR offload (1.04x)**: all carried into V2 unchanged. The V2 L3 shading cache should take its reuse policy from VRS 3.0/XeAPO (same LPNPU co-pilot).

## V1 text the page rewrite must correct
- Intro says "XMX5 matrix acceleration with native FP64". V1's own sections put native FP64 on XeAVX-2048 (1/2 FP32); XMX5 lists no FP64. V2: native FP64 = XeAVX-2048; XMX5 adds FP64 via Ozaki emulation.
- "512 shaders/core vs 256 in Xe2/Xe4E": Xe4E (Druid, 256/core) is right; Xe2 Battlemage is 128/core.
- RTU5 "BVH4 ... instead of the industry-standard two": V2 is BVH8 + OBB; Xe2 is already 6-wide.
- FOveros "3.2 TB/s bisection" vs hub 448 Tbps: V2 all-photonic ~1 Pbps, ~16 TB/s GPU bisection.
- ZAM "2 dual-channel controllers, 5-6 TB/s" and "2 TB ZAM + 2 TB DDR6": V2 8 ZAM stacks ~42 TB/s, 2 TB X9 ZAM (Francis: 256 GB/stack x 8, floorplan ruling) on-package; external DRAM (DDR, LPDDR, CAMM, LPCAMM) is standard OEM-fitted RAM on the third memory controller, not on-package and fully optional (required only on APUs with no ZAM); the third controller is one fixed unit on every SKU (unlike the optional second ZAM controller), so every SKU down to the cheapest supports up to 2 TB; the board and form factor set what is actually fitted (Francis, Dec 16). V1's "4 TB total" is not a package figure.
- L3 24 MB/tile -> V2 512 MB stacked. L1 192 KB -> V2 1 MB L1/SLM per core.
- Competitor table (RTX 5090, RX 9070 XT, Bolt Zeus, Adreno X2-90) needs the Rubin generation (RTX 6090 rumoured, R200) added.
- "Synchronized display output" by the FOveros tile controller: per V2 rule, output belongs to the Eventide display tile.

## Surrounding pages that will need edits when V2 lands (for the coordinator)
- **Druid page:** says RTU5 uses "multi-level BVH4 traversal" (now BVH8 + OBB); XMX5 role text is fine.
- **Eventide hub:** GPU lineup "RTU5 BVH4", "RT rays/clock +200%", E1080 card (800 GPix/s, 2,200 GT/s, 4 TMUs/core, ~16,958 TOPS/tile, "GPU boost clock 2.5 GHz"), FOveros text; per-SKU clocks now need the base/turbo/max/TVB/V8 columns.
- **ZAM tile page:** "two dual-channel controllers, 2-3 TB/s each" (coordinator owns the memory-controller spec).

## V1 content carried forward verbatim (audit batch 7, Dec 15)
These V1 Elementalist lines were missing from the V2 docs. They stand as written unless a later V2 note says otherwise.
- Xe5 core specs: "ROB depth 512 entries" (V2 adds OoO memory returns on top; the 512-entry ROB stays).
- Gen-on-gen vs Xe2 (Battlemage): "Shader IPC +120% · Shaders per core +100% · FP32 throughput/W +85%". The +85% perf/W is V1's figure. It has not been re-derived for the V2 efficiency route (whole-chip.md).
- XMX5 precision support: "... BF16 native · TF32 native · FP16 native · FP32 accumulate". TF32 stays native.
- "Framework DirectML, OneAPI, ONNX" (also relevant to the driver thread).
- FOveros 2.0 box: "GEN-ON-GEN vs EMIB (PRIOR GEN) · Tile-to-tile latency −65% · Bisection bandwidth +4× · Max tile count +2×". Any V2 latency-cut figure uses V1's −65%.
- Symbiotic BVH Pipeline (SBP): "SBP Stage 2 is therefore not SPE-exclusive: on tiers without SPE it falls back to idle LPE (Darkmont) cores."
- Multi-tile: "This is not SLI. This is not CrossFire. This is one GPU, built from four tiles, with single-GPU programming semantics." V2's per-frame load balancing (multi-tile.md) is internal work distribution under one device, never "SFR" in page wording.
- API: "DXR 1.2, Vulkan RT 1.4". The V2 API audit (DXR 2.0, Vulkan 1.4 / Roadmap 2026) supersedes these upward; they are not dropped.

## V1 framing (kept as V1, no rewrite; coordinator, Dec 16)
- "FOveros 2.0 — a second-generation photonic interconnect": fine as written (FOveros 2.0 is the second Foveros).
- "GEN-ON-GEN vs EMIB (PRIOR GEN)": kept as V1.
- FOveros spec box "Compatible tiles: Xe5 GPU only": kept as V1 (V2 fabric carries all tiles' data, FOveros P11).
