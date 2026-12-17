# Druid V2 open questions (to the coordinator)

Each has a recommendation. None is decided.

- **Q1. Which way does "one ISA" run?** Elementalist V2 kept "Xe5 is Xe4E backward compatible, so one binary serves both GPUs". Backward compatibility only lets Xe5 run Xe4E code. For one binary to serve both, either (a) every binary targets the Xe4E baseline and gives up Xe5-only features, or (b) Druid decodes the full Xe5 ISA, running wide features (XeAVX-2048, 32-wide waves, inline XMX) over several clocks on its narrower datapaths. **Recommend (b):** Druid implements the Xe5 ISA functionally at Druid widths. It keeps one compile path, enables D5 and D8, and costs decode area, not throughput. Whether the architecture name stays "Xe4E" after this is Francis's call.
- **Q2. Lineup.** Page: D390 / D380 / D310 (14 / 10 / 6 cores). Generator and SKU pages: D390 / D360 / D330 / D310 (14 / 12 / 10 / 7). Elementalist V2 already uses the four generator names on HK/HX. **Recommend** the generator's four as canon, with D380 retired, since D380 has no host.
- **Q3. Clock.** Page 2.4 GHz vs generator 1.69–1.87 GHz. **Recommend** keeping the page's 2.4 GHz for D390 (it is the page's identity number and the ladder text uses it) and deriving smaller parts from it, pending the coordinator's power check.
- **Q4. Power.** Page 3–22 W (D390) vs SKU pages "max ~3W active". **Recommend** the page's ranges; the SKU rows look like a generator default.
- **Q5. API row.** Page DirectX 13 vs SKU pages "DirectX 12 Ultimate (FL 12_1)". **Recommend** matching Elementalist's API row on every SKU page.
- **Q6. Where Druid lives.** Separate tile (page, floorplan) vs inside the LP Island (SKU pages), and Core i500 has no LP Island. **Recommend** a separate Druid tile on 06E, as the floorplan already models.
- **Q7. Clock steps.** V1's "32-step frequency ladder" vs the approved ~1 MHz node micro steps. **Recommend** the micro steps for Druid, with D3 as the controller.
- **Q8. Druid bursts.** Elementalist has GPU V8 HyperBOOST. **Recommend** no V8 on Druid: 06E is built for moderate clocks, and HWTD hands burst work to Elementalist where both exist. On Druid-only parts, normal turbo to the V1 peak.
- **Q9. False "firsts".** RTU4 "first time in Intel's lineup" and "none at this tier" are false (v1-conflicts.md B1–B3). **Recommend** reframing RTU4 around quality-per-watt and area-light sampling, which stay true.
- **Q10. PPW claim.** V1's +58% vs B390 looks understated against V1's own shader count and clock (v1-conflicts.md B5). Needs the coordinator's physics check before V2 sets a number.

---

# Round 1 challenges (Lumen, relayed by the coordinator, Dec 17)

Answers below give numbers where they could be derived and say **unsized** where they could not. Arithmetic marked "mine" is for the coordinator to check.

## D1. L2 area (coordinator's math, recorded)
- 16 MB = 134 Mbit × 0.010 µm²/bit = 1.34 mm² of cells. ×1.5 for periphery ≈ 2.0 mm². The ~3 mm² estimate holds with margin.
- The signature cell is SRAM on the 0.45 V dynamic rail, so it needs no refresh.

## D2. Idle-lane run length vs gating break-even
- **Break-even (Warped Gates, GTX 480 model):** 14 cycles (9 to 24 explored); 3-cycle wake; 5-cycle idle-detect window.
- **What their data says:** at the instruction-type level most idle periods are only a few cycles. With conventional gating, 83.4% of idle periods were shorter than the detect window and only 6.5% paid back. Gating-aware issue (GATES) raised that to 18.9%, and Blackout (a forced minimum sleep) to 45.7% (hotspot benchmark, their Fig. 3).
- **Lane groups are different from unit types.** A lane group left empty by a partially filled wave (triangle-edge quads, helper lanes, tail waves, divergent branches) stays empty for that wave's whole life, usually hundreds of cycles or more. But an XVE interleaves up to 16 resident waves, so a lane group can sleep only when every resident wave leaves it empty. Run length is then set by occupancy, not by the wave.
- **Game run-length distribution: unsized.** There are no public per-lane idle traces for games. To size it, run Accel-Sim/GPGPU-Sim on graphics-like traces with lane masks logged per cycle per XVE.
- **Policy until sized:** issue logic groups waves by lane mask where it can, plus Blackout's minimum sleep equal to break-even. On Inversa, break-even should be shorter than on GTX 480's 40 nm, but the 06E sleep-transistor energy is unsized.

## D3. How frame cost is predicted, and what happens on a miss
- **Prediction inputs, all known before the frame runs:** the frame's command stream is submitted before execution, so HWTD reads draw/dispatch counts, index counts, dispatch grid sizes and bound render-target sizes. Add the last N frames' measured cost per pass, per-pass counters, and the display tile's next flip time. A scene cut changes the command stream itself, so the predictor sees it at submission, not after the miss.
- **Checkpoints:** progress counters (passes or draws retired) are compared with the time budget at about 50% and 75% of the frame.
- **Miss policy (proposed): boost, never drop.** If a checkpoint shows the frame behind, HWTD steps straight to the part's V1 peak clock for the rest of the frame. The ~1 MHz glitch-free clock steps and per-island regulators make the jump in microseconds. Flip metering then presents on time. The cost is a short power spike inside the existing peak envelope.
- **Guard band:** the target finish is the deadline minus a margin that grows after any miss and shrinks after a run of on-time frames.
- **Unsized:** miss rate per title and the energy cost of the guard band. Precedent for the structure: Radeon Chill and per-frame DVFS research. Measured accuracy for this predictor does not exist yet.

## D5. Who builds the shared BVH8, and the bandwidth
- **Builder:** compute shaders, as on every shipping GPU, with no dedicated build unit. On packages with both GPUs, the GPU that owns the scene builds and refits, normally Elementalist. On Druid-only parts, Druid runs the same build kernel. That depends on Q1, since a shared ISA lets one kernel run on both. Refit is a compute pass every frame for animated geometry.
- **Compressed node size:** the CWBVH 8-wide node is 80 B (Ylitie et al. 2017). RTU5's oriented boxes add per-child rotation data; my planning figure is ~128 B per node (unsized until RTU5's node layout is written).
- **BVH2 vs BVH8 traffic (mine):** one BVH8 level replaces about 3 BVH2 levels (log₂8 = 3). Three BVH2 node fetches at ~64 B = 192 B, against one 80–128 B BVH8 fetch, is about 1.5–2.4× fewer bytes per descent.
- **RTU4 cache bandwidth at D390 (mine):** 56 RTU4 × 2.4 GHz, one 8-wide node per 4 clocks (multi-clock testing with 2 box testers) ≈ 33.6 G nodes/s × 128 B ≈ 4.3 TB/s from the RT/L1 caches. That is on-tile cache bandwidth, not DRAM; DRAM traffic depends on hit rate (unsized). The tile is on 06E; it is not part of the LP Island cores (see Q6).

## D7. FP4/FP6/ternary: area and who uses it
- **Area: unsized.** Structurally, FP4 (E2M1) and FP6 products fit inside V1's FP8 multiplier lanes. The block scale (one shared exponent per 32 values in the OCP MX formats) is applied once per block after the dot product. Ternary weights use the INT path, needing only sign and zero handling. My order-of-magnitude estimate is under 5% of XMX4E area; there is no published area breakdown to cite.
- **Who uses it at 3–22 W:**
  - Local LLMs (3–8B class) are bound by memory bandwidth when generating text, so 4-bit weights roughly halve bytes per token against INT8/FP8. The gain is bandwidth more than compute.
  - Image generation: FP4 diffusion models already ship for NVIDIA's FP4 hardware.
  - Ternary 1.58-bit models (Microsoft BitNet b1.58 2B4T, open weights).
  - The Xe-family upscaler and frame-gen models, if their next versions quantize to FP4.
  - The main gain is portability: one quantized file runs on XMX4E and XMX5.

## D8. Coherence and migration latency
- **Memory view:** both GPUs reach the same unified ZAM pool over FOveros 2.0, with one address space. Proposed coherence is GPU-style, not snooping: release/acquire at queue and fence boundaries. A queue that moves flushes its dirty L2 lines to ZAM first. That matches how GPUs already handle queues.
- **Migrate only at frame or command-buffer boundaries.** Then no in-flight wave state moves; only the queue pointer and pipeline state (kilobytes) move.
- **Latency (mine):** HWTD dispatch is under 100 ns (V1). The worst-case dirty flush of a full 16 MB Druid L2 at an assumed ~200 GB/s is about 80 µs; typical dirty data is far smaller. Against a 4–16 ms frame that is under 2% worst case. Druid's ZAM bandwidth is unsized; 200 GB/s is a placeholder.

## Q1. Cost of a full Xe5 decoder at Druid scale, and the fallback
- **Area/power: unsized.** Xe instructions are fixed width (128-bit, with 64-bit compacted forms), so decode is a small share of an XVE. The real cost is the sequencer that runs wide Xe5 operations (XeAVX-2048, 32-wide waves, inline XMX calls) over several clocks on Druid's narrower lanes. My estimate is a low single-digit percent of an Xe4E core; it needs an RTL-level estimate.
- **Fallback: binary translation at load time.** The compile tiers already run on Arctic Wolf (kept in Elementalist V2). Add a tier that translates an Xe5 binary to Xe4E once, caches the result keyed on ISA version, and reuses it. Precedent: NVIDIA PTX-to-SASS JIT, Apple Rosetta 2. Cost: zero silicon on Druid. Cons: translated code loses Xe5-only speedups, and D8 queue migration needs both binaries cached.
- **Recommendation:** decode in hardware if the estimate stays in low single digits; otherwise use translation.

## PPW: is V1's 2.2× real performance?
- **No, 2.2× is peak FP32** (3,584 × 2 × 2.4 GHz ≈ 17.2 TFLOPS vs B390's 1,536 × 2 × 2.5 GHz ≈ 7.7). Games scale less than peak FLOPs.
- **Treating +58% as game PPW, V1 conflicts with itself (mine, from Notebookcheck's B390 review):**
  - B390 at full power: Cyberpunk 2077 1080p Ultra 47.7 fps with the GPU drawing ~38–40 W.
  - RTX 5060 Laptop (100 W TGP system): 0.498 fps/W at 155.7 W measured at the wall, so ~77.5 fps.
  - V1 says D390 is "RTX 5060M-class raster at 22W peak". ~77.5 fps at 22 W against B390's 47.7 fps at ~39 W is about 2.9× B390's game PPW.
  - At only +58% game PPW, D390 at 22 W gives ≈ 47.7 × 1.58 × 22/39 ≈ 42.5 fps. That is below B390 and far below the 5060 laptop GPU.
- **So V1's "+58% PPW" and "RTX 5060M-class at 22 W" cannot both hold for games.** One must change. The choice between them goes to Francis via the coordinator. Caveats: the wall and GPU power figures are not like for like, and Cyberpunk is one title.

Sources added: Warped Gates paper (MICRO 2013, PDF at courses.e-ce.uth.gr); Notebookcheck, "Intel Panther Lake Arc B390 performance and efficiency analysis"; Ylitie, Karras, Laine, HPG 2017 (research.nvidia.com).

---

# Follow-ups (Lumen, Dec 17)

## D3 default guard band (proposed)
**Model (mine).** The target clock is chosen so the predicted work finishes at (1 − g)·T, where T is the frame budget. At the 50% checkpoint, if the frame turns out to be e larger than predicted, HWTD boosts to peak. With r = peak clock / target clock, the finish time is
(1 − g)·T·[0.5 + (e + 0.5)/r]. It meets T when g ≥ 1 − 1/(0.5 + (e + 0.5)/r).

**What the model shows.** The guard band only matters when the target clock is already near peak.

| r (peak / target) | g needed for e = 20% |
|---|---|
| ≥ 1.4 | 0 (the boost alone absorbs it) |
| 1.25 | 5.7% |
| 1.1 | 12% |
| 1.0 | cannot be absorbed: that frame was never going to make it at any clock |

**Proposed default:**
- g = max(3%, 1 − 1/(0.5 + (e₉₉ + 0.5)/r)), starting with e₉₉ = 20%.
- The 3% floor covers regulator settle, the checkpoint read and present overhead.
- e₉₉ adapts per title. After any miss, raise e₉₉ by 5 points. After 120 on-time frames in a row, lower it by 1 point, down to a 10% floor.
- A second checkpoint at 25% of the frame applies only when r < 1.25, since that is where a late detection costs most.
- e₉₉ = 20% (a p99 frame-to-frame cost jump) is an assumption; it is unsized until measured on game traces.

## D2 lane-mask trace: can it run here?
- **Yes, with proxies, starting now.** GPGPU-Sim builds in this container (toolbox README §4: CUDA 11.8 from conda, gcc-11). I'll add per-cycle active-mask logging per SIMD unit and record idle run lengths per 4-lane and 8-lane group, counting idle only when every resident warp leaves the group empty.
- **Workloads:** GPGPU-Sim runs CUDA, not graphics. I'll write proxy kernels shaped like shading work: a pixel-shader-like kernel with partial quads at triangle edges, a divergent BVH-traversal kernel, a post-process kernel and a tail-wave reduction.
- **Not covered:** real game traces. Emerald (OpenGL in GPGPU-Sim, ISCA 2019) and Vulkan-Sim would be needed for those; both are GitHub-only and may not be on Software Heritage. I'll try them after the proxies.
- **Time:** about 2–3 hours for the build and proxy runs. Results go into this file.

---

# Questions for Francis' report

1. **D390 efficiency claim (V1 conflicts with itself).** V1 says "+58% PPW vs B390" and "RTX 5060M-class raster at 22W peak". Using Notebookcheck's B390 review: B390 gives ~47.7 fps in Cyberpunk 2077 at 1080p Ultra with the GPU near 39 W, and an RTX 5060 Laptop gives ~77.5 fps. 5060-class at 22 W is about 2.9× B390's game PPW; +58% gives only ~42.5 fps at 22 W, below B390. One of the two must change: raise the PPW claim to match the 5060 target, or lower the raster target to fit +58%.
   - **Why it matters more for Druid (Francis's brief, Dec 17):** Druid is Eventide's power-efficient GPU, so performance per watt is its headline metric. This conflict sits on the number that defines the product.

---

# Loop 2 (Lumen, Dec 17). All items stay proposed.

## Q1 revisited: two ISAs plus one IR, or full Xe5 decode
Lumen's point holds: shaders ship as DXIL or SPIR-V, and D8 migrates only at command-buffer edges, so no wave ever moves mid-dispatch. Full Xe5 decode in Druid only pays if waves must move mid-dispatch, which D8 does not need. Both options are written up for Francis below (see "Questions for Francis' report", item 2).

**Note on the locked item.** Elementalist V2 (locked Dec 17) kept "one ISA for Druid and Elementalist" (shader-compile.md item 4). Option A changes that wording, so it needs Francis's explicit go-ahead. Option B keeps it.

## D2 revisited: lane-group gating vs V1's whole-XVE gating
- **Lumen is right that Warped Gates measured unit types, not lane groups.** My D2 cited it for the gating-aware issue, not for lane-group run lengths.
- **Partial quads do not empty lanes.** Helper lanes in a 2×2 quad still execute (they feed derivatives), so triangle edges do not leave lanes idle. Empty lanes come only from unfilled tail waves, small dispatches and branch divergence. With up to 16 waves resident per XVE, a lane group is empty across all of them only rarely.
- **Whole-XVE gating is already V1** (EU = XVE: "Each EU … deep sleep state within a single clock cycle"). So D2's increment over V1 is the lane-group part plus the gating-aware issue.
- **Expectation:** most of the saving is in V1's whole-XVE gating. Lane-group gating likely adds little in raster.
- **Measurement:** the lane-mask trace in progress will log both side by side, as idle runs per whole XVE and per 4/8-lane group, on the same proxies. If lane groups add under ~2% static energy over whole-XVE gating, I'll recommend dropping the lane-group part and keeping only the gating-aware issue.

## D2 result: lane-mask trace (proxies, Dec 17)
Setup, caveats and raw output are in `lane-trace/`. Each traced unit is a 32-lane GPGPU-Sim sub-core, not an XVE. Gating model: a 5-cycle detect window and a 14-cycle break-even (Warped Gates). The table gives the share of lane-cycles that can be gated.

| Proxy | Whole unit (V1-style) | 4-lane groups | 8-lane groups | 4-lane gain over V1 |
|---|---|---|---|---|
| pixel (small-draw tails, 1/8 divergent material) | 55.6% | 66.7% | 61.8% | +11.1 pts |
| bvh (8–47 visits per ray) | 42.9% | 47.0% | 44.6% | +4.2 pts |
| post (full-screen, packed) | 19.6% | 19.6% | 19.6% | 0 |
| reduce (shrinking set) | 33.4% | 34.6% | 34.5% | +1.2 pts |

**Reading.**
- Whole-unit gating, which is V1's, captures most of the opportunity everywhere.
- Lane groups add nothing on packed full-screen work, and stay under the 2-point bar on reductions.
- They clear it on divergent traversal (+4.2) and on small-draw tails (+11.1). The pixel figure depends on my assumed draw-size mix (60% of draws under 128 px).
- 4-lane groups beat 8-lane groups in every case.

**Recommendation (still proposed).**
- Keep lane-group gating at 4-lane grain, but only for RTU4-heavy and small-draw-heavy work.
- Have HWTD turn it on per queue from the active-mask counters, so packed work pays no overhead.
- The real-game draw-size distribution decides the final call. It needs Emerald or Vulkan-Sim, or a capture from real titles; unsized.
- Gateable lane-cycles scale static energy only.

## D3 revisited: the boost spike, Sprint Reservoir, CPU-bound frames
- **Boost to the needed clock, not to peak (policy change).** At a checkpoint the remaining work and time are both known, so HWTD sets the needed clock f = remaining work ÷ remaining time × (1 + g), and boosts to min(needed, headroom reach). A proportional boost costs much less energy than a jump to peak.
- **Spike size (corrected, Lumen + coordinator, Dec 17):** the spike is bounded by the envelope's remaining headroom for the rest of one frame (≤ 8 ms at 60 fps); see the corrected policy below. That fits inside the V1 adaptive envelope (D390 3–22 W). Die and package thermal time constants are far longer than one frame, so heat is not the limit. The limits are regulator current, which HWTD already budgets per island in ~10 mA steps, and battery peak current.
- **Boost cap (coordinator correction, Dec 17).** The boost is capped at the envelope's remaining headroom: the part's current power limit (HWTD/AFFINITY) minus present draw. "+10 W stays inside 3–22 W" holds only if Druid starts below about 12 W. If there is no headroom, the frame is taken as late (flip metering presents it on the next slot or VRR stretches it), and the guard band adapts upward (e₉₉ +5 points).
- **Sprint Reservoir style buffering:** not needed for one-frame spikes, since the package's own heat capacity absorbs them. It would matter only for repeated misses over seconds, which the adaptive guard band prevents. No PCM for Druid (agreed by the coordinator, Dec 17; still proposed to Francis).
- **CPU-bound frames:** if the CPU submits late, the GPU's window shrinks. HWTD schedules the CPU cores too, so it sees which side is late and raises the clock of the late side. A late submit raises the CPU core's clock rather than over-clocking Druid to recover. Only HWTD can do this, because it owns both.


## D3 default policy, corrected (Lumen, checked and accepted by the coordinator, Dec 17)
- **Boost reach comes from envelope headroom, not peak clock.** Because P ∝ f³, r = (P_cap / P_now)^(1/3), computed live by HWTD from the current power cap and present draw.
- **Example (superseded by the next section's static-power correction):** from 12 W under the D390's 22 W cap, r = (22/12)^(1/3) ≈ 1.22. At e = 20%, g ≥ 1 − 1/(0.5 + 0.7/1.22) ≈ 6.9%.
- **Default:** g = max(3%, 1 − 1/(0.5 + (e₉₉ + 0.5)/r)), with r computed live from headroom (V/f-curve model, next section) and also capped by the part's V1 peak clock. e₉₉ starts at 20% and adapts as above. The second checkpoint at 25% applies when r < 1.25.
- **No headroom (r ≈ 1):** the frame is taken as late and the guard band adapts.
- This supersedes the r column in the first guard-band table, which assumed r was set by peak clock.


## D3 policy, second correction (Lumen, checked and accepted by the coordinator, Dec 17)
- **Boost = min(needed clock, headroom reach).** Any shortfall goes to the late-frame path, and the guard band adapts.
- **r is modelled from the part's real V/f curve, not a fixed cube.** Only dynamic power scales with clock; leakage does not.
  - Example: at 12 W with ~25% static (3 W), the dynamic part is ~9 W, so on the cube law r ≈ ((22 − 3)/9)^(1/3) ≈ 1.28.
  - Near Vmin, V is flat and P ∝ f. There r can reach ~1.8 (coordinator's working figure). The bound with V fully flat is (22 − 3)/9 ≈ 2.1.
- HWTD reads the V/f point and the static share live from the Island Sense Mesh and regulator telemetry.
- The guard-band formula is unchanged; only r's source changes. The static share and V/f curve for Druid on 06E are unsized.

## D5 revisited: refit cost and node traffic without the 16 MB L2
**Refit of ~1M dynamic triangles per frame at D390 (mine):**
- Leaves at 4 triangles each give 250k leaves and about 36k BVH8 internal nodes.
- Traffic:
  - Read positions and indices: about 18 MB (0.5M vertices × 12 B plus 1M × 12 B of indices).
  - Write leaf blocks with vertex positions in the leaves (as RTU5 does): about 36 MB.
  - Read and write internal nodes: about 9 MB (36k × 128 B, both ways).
  - Total: about 63 MB per refit.
- At a placeholder 200 GB/s of Druid memory bandwidth that is about 0.32 ms, about 2% of a 16.7 ms frame. Compute is negligible (about 30 FLOPs per triangle, about 30 MFLOP).

**Node traffic without the L2 (mine, placeholders flagged):**
- The BVH is about 4.6 MB of internal nodes plus about 36 MB of leaves.
- V1's RTU4 effects (AO, soft shadows, one-bounce reflections) at 1080p need about 2 rays per pixel, about 4M rays per frame, about 250M rays/s at 60 fps.
- Assumptions: about 20 node visits per ray, half of them missing the RT/L1 caches, at 128 B each, giving about 1.3 KB of memory traffic per ray. 250M rays/s then needs about 320 GB/s, above the 200 GB/s placeholder.
- With the 16 MB L2, all internal nodes (4.6 MB) plus part of the leaves stay on the tile, so the miss traffic drops well below the placeholder.
- **Conclusion:** node traffic does not fit without D1's L2 at V1's RT effect targets. D1 and D5 belong together. Unsized: Druid's real memory bandwidth and the RT/L1 hit rate.

## D7, D8
Accepted by Lumen; unchanged.

2. **One ISA, or two ISAs plus one IR (Q1).** Shaders ship as DXIL or SPIR-V, and Druid and Elementalist would swap work only at command-buffer edges (D8), never mid-wave.
   - **Option A, two ISAs plus one shared IR.**
     - How: Druid keeps its own ISA, and the compile tiers on Arctic Wolf compile each shader once per GPU from the same IR.
     - Gain: zero extra silicon on Druid, and each GPU gets code tuned to its own widths.
     - Costs: on packages with both GPUs every shader is compiled twice, with two cache entries and a precompiled-shader database twice the size. Waves can never move mid-dispatch.
     - Changes the locked Elementalist V2 item "one ISA for Druid and Elementalist", so it needs Francis's go-ahead.
   - **Option B, full Xe5 decode in Druid.**
     - How: Druid runs every Xe5 instruction, with wide operations sequenced over several clocks.
     - Gain: one binary and one cache, and the locked Elementalist wording stands. Waves could someday move mid-dispatch.
     - Cost: decode and sequencer area and power, unsized (estimated low single-digit percent of an Xe4E core). Druid runs Xe5-only features slower than Elementalist does.
   - **Recommendation:** Option A, unless Francis wants mid-dispatch migration later. D8 works with either. Option A also keeps V1's identity line "Xe4E is not a cut-down Xe5"; option B blurs it (Francis rule: never change the point of a tile).
