# Reach-down study: bringing the narrow-reach V1 technologies to more families

Overnight research (not V2). Every route below is **PROPOSED**. Nothing is decided; Francis decides. Each route is labelled G (grounded: real precedent, or arithmetic on V1 numbers) or S (speculative: what must come true is stated).

**Scope:** the 29 items in [FAMILY-TECH-MAP](FAMILY-TECH-MAP.md) that reach at most two families. 26 of them sit on two tiles: Elementalist (17 items, plus the Kache Prune Array and the two multi-tile items) and Venusmont SPE (5). The other two are the 2,000 W envelope and dual Killer S1.

**Guiding rule already in V1:** the Elementalist page sets the precedent this study follows: *"Every tier runs the same SBP behavior — same two-stage split, same profile-aware routing — with less parallel throughput lower down the stack, never a different or absent feature."* ("Tier-Scalability · Feature-Uniform, Quantity-Scaled"). Francis's Eventide principle, "scalability through cores", points the same way: scale the count, not the feature list.

**Also already in V1 (so not a route):** the Elementalist ladder already reaches down by quantity on Core Ultra HX (E580, E770, E980, E1080, one tile each), and the Display tile already carries VRV2 codec transport. Fine power gating is on the LP cores too ("<1ns clock-gate and power-gate transitions", Lunar Eclipse and Darkmont).

## Summary

| # | Route (working label) | Items it brings down | New reach | Cost | G/S |
|---|---|---|---|---|---|
| R1 | **Kache Ray Mesh:** rays travel over FOveros 2.0 between any GPU and the Kache Prune Array | Photonic Ray Mesh (in single-GPU form), Kache Prune Array | Core 500, Core i500 (16 with Druid), all Core Ultra | ~0 area (the prune ALUs already live in Kache bitlines); RTU4 request path | G/S |
| R2 | **Island Prune Slice:** a small prune array in the LP Island L3 for parts without Kache | Kache Prune Array (as "Prune Array") | Atom, Atom Ultra | prune ALUs in 8 MB L3 bitlines, ≪1 mm² | S |
| R3 | **Druid feature backport** (feature-uniform, quantity-scaled) | VRS 3.0, Sampler Feedback Streaming, Kachelraster binning, Free Motion Vectors, XMX sparse skip, per-title tuning, Smart Memory Tiling, Persistent Hierarchy Residency | all 6 families (Druid is on 103 of 107) | per-feature, below | G (mostly) |
| R4 | **RTU4 resolver lite:** the fixed RT resolvers in reduced form on RTU4 | SH Probe, Silhouette, GI-Proxy Decimated BLAS, Stereo BVH | all Druid SKUs | a few % of Druid's RT block | S |
| R5 | **XeAVX at Druid width:** same ISA, narrower vectors | XeAVX-2048, Native FP64 (emulated) | all Druid SKUs | ISA decode + narrow vector path | S |
| R6 | **Small Elementalist rung (E3xx/E4xx)** below the E580 | Xe5 core, plus everything above at full strength | Core Ultra H/U/V, Core 500 H | a ~¼-E1080 tile at 04A | S |
| R7 | **Heterogeneous unification:** E-tile + Druid as one logical device | Multi-tile GPU unification | the 4 Core Ultra HX with one E-tile | driver plus work split | S |
| R8 | **Family SPE cluster:** one 9-SPE cluster (= one UHP core's area) | Venusmont, 9-SPE cluster, AVX-512/VNNI2 on an E-core, SPE gating | Core i500 (on its Compute Tile), Core 500 (on LP Island at 06E) | ~1 UHP area (04A) or ~2× that (06E) | G/S |
| R9 | **Docked envelope per family** | 0.5 W – 2,000 W envelope (as a per-family docked range) | Core Ultra HK/HX, Atom Ultra docks | thermal-gate pad (Francis rule limits where it ships) | S, **Francis only** |
| R10 | **Dual S1 made physical on X-line** | Eight simultaneous bands | all 6 Xeon 500 (text already says 2×) | a second 14A-E Killer tile + antennas | G |

Items left as tier markers (no route proposed): "288+ simultaneous hardware threads" is a Xeon headline by definition. "Raster compounding" is a framing term; it follows wherever R3 and R6 land.

## Routes in detail

### R1 Kache Ray Mesh (G/S)
- **Idea:** V1's Photonic Ray Mesh forwards rays between E1080 tiles. Point the same mesh at Kache instead: any GPU (Druid RTU4 or a single E-tile) sends ray packets over FOveros 2.0 to the Prune Array, which V1 says sits "directly in Kache Kore's SRAM bitlines". Rays that miss are discarded before they cost the GPU anything.
- **Numbers:** a ray packet is ~48 B (origin, direction, t-range, ID). At 1 Gray/s that is 48 GB/s ≈ 0.38 Tbps, under 0.1% of V1's 448 Tbps. One packet hop is 0.63 ns (inner ring), small against a BVH node fetch. (G, arithmetic)
- **Reach:** every SKU with Kache plus a GPU: Core 500 (12), Core i500 with Druid (16), Core Ultra (20), Xeon (6) = 54 SKUs instead of 10.
- **Must come true:** RTU4 can issue prune requests and accept miss/keep bits back. The Prune Array exists at the 0.5–1 GB Kache sizes, not just at 4 GB (V1 does not say). (S)
- **Extends:** V1 Photonic Ray Mesh + Kache Kore Prune Array. Tile-tech D1'–D4 (Druid) does not cover this.

### R2 Island Prune Slice (S)
- **Idea:** Atom parts have no Kache. Put a prune slice into the LP Island's 8 MB shared L3 bitlines, the same circuit at smaller scale, for Druid's RTU4.
- **Cost:** compute-in-SRAM periphery typically adds a few % to an array's area; on 8 MB that is ≪1 mm². (S, scaled from CIM periphery overheads)
- **Must come true:** the L3 can host bitline ALUs without slowing CPU hits. It can be gated off when the GPU is idle.

### R3 Druid feature backport (mostly G)
V1 says "Xe4E is not a cut-down Xe5", so these are proposals to *add* to Druid, not to shrink Xe5.

| Feature | Why it fits Druid | Cost | G/S |
|---|---|---|---|
| VRS 3.0 | Intel integrated graphics have had VRS since Gen11 (Tier 1; [Intel guide](https://www.intel.com/content/www/us/en/developer/articles/guide/getting-started-with-variable-rate-shading-on-intel-processor-graphics.html)); it saves shading work, which suits an efficiency GPU | small control logic | G |
| Sampler Feedback Streaming | same efficiency logic; I did not confirm SFS support on a shipping Intel iGPU tonight | small | S |
| Kachelraster tile binning | Tile-based binning is the standard power saver on mobile GPUs (PowerVR, Apple, Adreno). It suits Druid at least as well as Xe5 | binning buffer in L2 / LP L3 | G |
| Free Motion Vectors | produced by the rasterizer; feeds XeSS on the HNPU or LPNPU | small | G |
| XMX sparse-activation skip | zero-skipping in XMX4E | small | G |
| Per-title GPU tuning (XeAPO) | driver profiles, no silicon | zero | G |
| Smart Memory Tiling | page placement in the memory controller; applies wherever ZAM or LPDDR exists | MC firmware | G |
| Persistent Hierarchy Residency | keeps the BVH top levels resident across frames; needs Kache, so it reaches Kache SKUs only (54) | ~0 | G/S |

### R4 RTU4 resolver lite (S)
SH Probe, Silhouette and GI-Proxy resolvers are fixed-function closed-form terms. A reduced form on RTU4 (fewer probes, a lower-order SH, a bake-flagged silhouette term only) brings the *look* down at lower cost. Stereo BVH helps CRT-VR-class headsets on Druid laptops. **Must come true:** each resolver fits in a few % of RTU4 area, and games ship the bake flags anyway, because they do for Elementalist.

### R5 XeAVX at Druid width (S)
Same XeAVX ISA, run on a narrower path (e.g. 512-bit) over more cycles, so code written for Elementalist runs on Druid unchanged ("quantity-scaled"). FP64 can be emulated with FP32 pairs (double-float arithmetic), at roughly ≥10× lower rate. That is useful for correctness, not speed. **Must come true:** XeAVX decode fits in Xe4E. V1 states only "Xe4E backwards" compatibility on Xe5 (Xe5 runs Xe4E code), so this adds the other direction.

### R6 Small Elementalist rung (S)
V1's ladder stops at E580, on Core Ultra HX only. A smaller rung, at about a quarter of an E1080 (~75 mm² against the V2 305 mm² 2-tier E1080), would bring the Xe5 core and every Elementalist feature at full strength to Core Ultra H/U/V and Core 500 H. **Cost:** silicon area and price; it also competes with Druid on those SKUs. **Must come true:** a market reason for an Xe5 tile in 15–45 W parts. This is Francis's product call.

### R7 Heterogeneous unification (S)
On the 4 Core Ultra HX SKUs with one E-tile, treat E-tile + Druid as one logical device. Druid takes UI, post-process and secondary views while the E-tile renders. **Precedent:** DirectX 12 explicit multi-adapter already allowed a mixed iGPU + dGPU setup, though few games used it. That is why V1's "invisible to the OS and to games" is the hard part. **Must come true:** the driver splits the work automatically, and the photonic hop (sub-ns) makes the split cheap.

### R8 Family SPE cluster (G/S)
V1 says "nine SPE cores fit in the same die area as a single UHP Solar Eclipse core." So one 9-SPE cluster costs about one UHP core's area.
- **Core i500 (G):** add one cluster to its existing Compute Tile. That brings V1's SBP Stage 2 onto real SPEs there (today it falls back to LPE, and i500 has no LPE: sibling flag TD-2).
- **Core 500 (S):** a 9-SPE cluster on the LP Island at 06E. This is a cross-node port: 06E is an IPC/efficiency node (Francis), so expect a larger area and lower clocks than 04A. **Must come true:** Venusmont closes timing on 06E.
- **AVX-512 + VNNI2 on Atom's Darkmont:** already proposed by tile-tech D1 (ISA-uniform UHE). Not re-proposed here.

### R9 Docked envelope per family (S, Francis only)
The 0.5–2,000 W span is a Xeon HKX headline. A per-family version could give Core Ultra HK/HX a 0.5–300 W span (V1 already has 300 W Unleashed on HK), and Atom Ultra a docked handheld mode. **But** Francis ruled that the thermal-gate dock pad ships only on top-end laptops and on every V8-HyperBOOST-capable unit. Atom Ultra has no V8, so this is listed for his call only.

### R10 Dual S1 made physical on the X-line (G)
The Xeon 500 pages already print "2× X1 chips (8 bands total)", but the die map draws one tile. The sibling folder (DM-11) notes the model keeps this text-only on purpose. The route is to draw and budget the second 14A-E Killer S1 tile on the X-line. **Cost:** a second tile plus antennas. It matches what the page already claims.

## What this does to the counts (if all routes were taken)
The Elementalist-only items would go from 10 SKUs to 103 Druid SKUs in reduced form (R3–R5), or to 54 Kache SKUs for the ray-pruning items (R1). SPE would go from 26 SKUs to 58 (R8). These are proposals only.
