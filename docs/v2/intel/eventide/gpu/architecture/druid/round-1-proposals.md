# Druid V2 round 1: proposals (awaiting coordinator check, then Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


Status of every item: **Proposed, awaiting Francis.** D7 withdrawn; D8 is V1 behaviour; D10 and GPU Blink added Dec 17. Nothing here is decided.
Each item names the V1 line it builds on (v1-framing.md), its precedent, its cost, and what must come true. Items run from the most grounded to the boldest.

Druid's V1 identity stays the frame: "Efficiency, redefined." and "the maximum useful work per milliwatt." Every item below is aimed at energy per useful frame or per useful inference, not at peak throughput, which stays Elementalist's job.

---

## D1. Deep 06E L2 (signature-cell cache)
- **What.** Give each Druid part a large L2 built from the approved 06E signature cell (0.010 µm²/bit on the 0.45 V dynamic rail). Starting point for D390: 16 MB.
- **V1 check.** V1 gives no Druid cache sizes. New.
- **Why.** On a low-power GPU, DRAM traffic is a large share of energy per frame. A bigger on-die cache keeps the working set on the tile.
- **Precedent.** Panther Lake Arc B390 doubled L2 to 16 MB (Intel: 17–36% less fabric traffic vs 8 MB). Adreno X2 carries 21 MB of on-chip GPU memory.
- **Cost.** 16 MB = 134 Mbit × 0.010 µm² ≈ 1.3 mm² of cells, roughly 2.5–3 mm² with periphery (my estimate; CACTI cannot model 06E). Rail parks at 0.45 V and scales with load (approved).
- **Must come true.** The 06E signature cell closes its pending layout.

## D2. Lane-group gating with a gating-aware issue
- **What.** V1 gates per EU. V2 adds gating inside the EU: SIMD lane groups that a divergent or narrow wave leaves idle sleep for that wave, and the issue logic clusters same-type instructions (FP, INT, transcendental) so idle units stay idle long enough to pay back the gating.
- **V1 check.** V1: "Every shader, every matrix unit, every ray tracing core is individually power-gated" and per-EU 1-cycle sleep. Lane-group gating and gating-aware issue are not in V1.
- **Precedent.** Warped Gates (MICRO 2013): gating-aware scheduling saved 31.6% of integer-unit and 46.5% of FP-unit static energy at under 1% performance and area.
- **Cost.** Sleep transistors at lane-group grain and a small scheduler change. No performance cost if the break-even window is enforced.
- **Must come true.** 06E Inversa sleep/wake energy is low enough for windows of tens of cycles.

## D3. Frame-deadline clocking
- **What.** V1's ladder follows ALU utilization. V2 clocks to the frame deadline: the display tile already knows the next flip (flip metering, kept in Elementalist V2), HWTD predicts the frame's work and sets each Xe4E core's voltage and clock so the frame lands just before its deadline, using the approved ~1 MHz / ~1–2 mV micro steps. Idle time after an early frame becomes lower voltage instead of sleep.
- **V1 check.** V1: "32-step frequency ladder based on real-time ALU utilization feedback". Deadline control is new; the micro steps are an approved node feature that replaces the 32-step granularity (see open-questions.md Q7).
- **Precedent.** AMD Radeon Chill (frame-rate-targeted clocks), display-linked GPU clocks in phones, deadline-driven DVFS in GPU research.
- **Cost.** HWTD logic only. Sensors and regulators already exist.
- **Must come true.** Per-frame work prediction good enough that misses are rare; a guard band covers the rest so frame pacing never suffers.

## D4. On-chip binning mode with tile elimination
- **What.** Druid gains a binned (tile-based) render mode: geometry is binned, each screen tile is shaded entirely in on-chip tile memory, and only finished tiles are written out. Tiles whose CRC matches the previous frame are not written at all. Immediate mode stays for heavy geometry; the driver or hardware picks per render pass.
- **V1 check.** Not in V1 Druid. Elementalist V2 kept a bin buffer for blending and OIT, so the concept is in the family; Druid's version targets bandwidth and energy.
- **Precedent.** Intel Gen11 position-only tile-based rendering (PTBR); Arm Mali tile-based rendering and Transaction Elimination; Apple TBDR.
- **Cost.** Tile memory (sized with D1) and binning logic.
- **Must come true.** Mode selection does not cost frame time on geometry-heavy games.

## D5. One BVH for both GPUs (RTU4 reads the RTU5 format)
- **What.** RTU4 moves from BVH2 to the BVH8 + oriented-box compressed format that RTU5 uses, so a scene's acceleration structure is built once and traversed by either GPU. RTU4 keeps a small traverser that tests a wide node over several clocks, so its area stays low.
- **V1 check.** V1 RTU4 is "BVH2 (binary traversal)". Area-light importance sampling stays as RTU4's signature, untouched.
- **Precedent.** Compressed wide BVHs (Ylitie, Karras, Laine, HPG 2017): fewer node fetches and lower memory traffic for incoherent rays. Xe2/Xe3 already use wide BVH nodes.
- **Cost.** Wider node decode in RTU4.
- **Must come true.** D-series RT throughput holds at its power budget with multi-clock node tests. (The BVH format is a data format read by fixed-function RTU hardware, independent of the shader ISA.)

## D6. Many-light reservoir sampling in RTU4
- **What.** Extend V1's hardware area-light importance sampling to scenes with many lights: a small reservoir-resampling unit picks the lights worth a shadow ray per pixel and reuses picks across neighbours and frames.
- **V1 check.** V1 samples single area lights in hardware. Many-light resampling is new.
- **Precedent.** ReSTIR DI (Bitterli et al., SIGGRAPH 2020), shipped in software in AAA path-traced modes. No hardware unit is known.
- **Cost.** A small ALU block and a reservoir buffer per RTU4.
- **Must come true.** Fixed-function resampling matches the software algorithms games use, or exposes enough knobs.

## D7. XMX4E formats match XMX5
- **What.** XMX4E adds block-scaled FP4 and FP6 and ternary weights next to V1's INT4/INT8/FP8/BF16, so one quantized model runs on XMX4E and XMX5 without re-quantizing.
- **V1 check.** V1 formats are INT4, INT8, FP8, BF16. New formats only.
- **Precedent.** OCP Microscaling (MX) formats; NVFP4; ternary LUT GEMM (kept for XMX5).
- **Cost.** Format decode and scale logic in each XMX4E unit.
- **Must come true.** Francis decides whether Druid's AI headline also moves to FP4 dense (Elementalist's did).

## D8. ~~Druid as the GPU's efficiency cores~~ Not a proposal: existing V1 HWTD behaviour
- **Francis (Dec 17):** "That's been day 1 HWTD shit. Anything may do anything individually when the OS need be... Including the fact that you can have 4 seperate e1080s and a seperate druid all working on completely different shit. Same goes for everything else."
- Independent per-unit scheduling by HWTD, including splitting work across Druid and Elementalist, is a V1 given (ThreadDirector V1, "GPU/NPU Escalation"). It is recorded here as existing behaviour and is not a change to Druid's role. Never raise it as new.
---

## D9. Hush Frames
- **What.** The GPU counterpart of Arctic Wolf's Hush Loop. When an application resubmits the same command stream (UI animation loops, static HUD passes, menu screens), Druid replays it from a recorded front-end trace while the command processor and geometry front end are power-gated. Combined with D4's tile elimination, unchanged regions are neither re-shaded nor re-written.
- **V1 check.** Not in V1. V1 power states: "Standby · low-activity · full (no shutdown)"; Hush Frames sits inside the low-activity state. (Since resolved, Francis Dec 17: HWTD may power-cut Druid whenever there is no 3D; see v1-conflicts.md A10.)
- **Precedent.** Hush Loop (Arctic Wolf V2, kept as signature); DirectX 12 bundles (pre-recorded command lists); Arm Transaction Elimination.
- **Cost.** A small trace buffer and a change detector on bound resources.
- **Must come true.** Reliable detection that inputs (constants, textures, time) are unchanged; any change falls back to normal execution with no visible effect.

## D10. Wide-and-slow Druid (scalability through cores): FAVOURED BY FRANCIS, still proposed
- **Francis (card, Dec 17 20:55 UTC):** chose "Go wide: 20 cores". Recorded as favoured, not locked. It is a spec change to V1's 14 cores, 3,584 shaders and 2.4 GHz. Sizing round 2: ppw/README.md (×1.45 at 30% leakage with the 06E V/f model; 1.68 GHz at about 262 mV).
- **What.** D390 grows from 14 to 20 Xe4E cores (3,584 to 5,120 shaders) and runs about 0.7× the clock for the same throughput. Each smaller part scales the same way.
- **V1 check.** Changes V1 spec lines (14 cores, 3,584 shaders, 2.4 GHz). Druid's purpose is unchanged: more useful work per milliwatt. **Flag: V1 spec change.**
- **Why.** Power falls faster than clock (P ∝ f·V²). Near Vmin V is flat, so the gain is about 1.25×, not the ideal ~2×. This is the step that makes "RTX 5060M-class at 22 W" true (ppw/README.md).
- **Precedent.** Apple's wide, low-clock GPUs; Elementalist V2's "wide-and-slow" XMX5 (Francis card, Dec 16); Eventide's "scalability through cores".
- **Cost.** About +43% shader-array area on 06E.
- **Must come true.** 06E's V/f slope between about 1.7 and 2.4 GHz gives at least the assumed saving (unsized).

## GPU Blink (named by the coordinator, Dec 17)
- Lunar Eclipse's Blink (NV-flop instant-off) applied to Druid. HWTD power-cuts Druid whenever no 3D work is queued (see open-questions.md, Supersaver), and Blink keeps Druid's state across the cut so it resumes without a reload. It counts toward idle and low-activity energy, not the full-load headline. Area and NV-flop count on 06E are unsized.

---

## Considered, not proposed
- **Resonant clock mesh.** AMD Piledriver shipped resonant clocking, but resonance is tuned to a narrow frequency band and falls back to conventional mode off-band. That works against D3's continuous micro-step clocking.
- **SRAM compute-in-memory XMX4E.** Strong research precedent (digital CIM macros at ISSCC), but always-on AI belongs to the LPNPU in V1's four-engine split, and burst AI on XMX4E gains little from CIM.
- **Forecast-style threads or GPU V8 bursts on Druid.** Francis rejected forecast threads as an inferior V8. Whether Druid gets any V8 burst at all is Q8.


---

## Re-score against Francis's brief (Dec 17)
Criteria: performance per watt, and snappiness at low power (the Lunar Eclipse rule: no latency-adding efficiency tricks). Peak performance is not scored.

| Item | Perf/W | Low-power snappiness | Verdict |
|---|---|---|---|
| D1 Deep 06E L2 | Strong gain: less DRAM energy per frame | Gain: fewer misses, lower latency | Keep, top priority. Tied to D5. |
| D2 Lane-group gating | Small gain: +0–11 pts gateable lane-cycles over V1 (trace) | Neutral: 2-cycle wake; gating-aware issue cost <1% (Warped Gates) | Keep at 4-lane grain, switched on per queue by HWTD. |
| D3 Frame-deadline clocking | Strong gain | **Adds latency.** Finishing a frame just before its deadline instead of racing adds up to one frame of input-to-photon latency. This conflicts with the Lunar rule. | Keep only where latency does not matter: UI, video and capped non-interactive content. Off when a game runs in low-latency mode (HW XeLL on the display tile) or on any input-driven frame. Racing stays the default for interactive frames. |
| D4 Binned mode + tile elimination | Strong gain on UI and light 3D | Risk: the binning pass delays first pixels inside the frame | Keep with per-pass mode selection: immediate mode for latency-critical passes. |
| D5 One BVH (RTU4 reads BVH8) | Gain: 1.5–2.4× fewer bytes per descent | Gain: fewer fetches per ray | Keep (with D1). |
| D6 Reservoir light sampling | Gain: fewer shadow rays per quality level | Neutral | Keep. |
| D7 XMX4E FP4/FP6/ternary | Gain: about half the weight bytes per token vs 8-bit | Gain: faster local AI at the same power | Keep. |
| D8 | Existing V1 HWTD behaviour, not scored | — | Removed as a proposal |
| D9 Hush Frames | Gain: front end off on repeated streams | Neutral: replay is no slower | Keep. |

The only item the brief changes is D3: it now runs only where latency doesn't matter. All items remain proposed, awaiting Francis.


---

## V1 purpose check (Francis rule, Dec 17: "Never change the entire point of a tile.")
Druid's V1 point is an always-on (available, not always awake: HWTD power-cuts it when there is no 3D, Francis Dec 17), efficiency-first LP iGPU: "Efficiency, redefined.", "the maximum useful work per milliwatt", "handling sub-threshold GPU tasks without waking Elementalist tiles", XMX4E as GPU-coupled burst AI, and RTU4 "quality-per-watt over raw throughput".

| Item | Effect on V1's point | Flag |
|---|---|---|
| D1 L2 | Adds detail (V1 gives no cache size) and serves efficiency | None |
| D2 Lane-group gating | Finer version of V1's defining per-shader gating | None |
| D3 Deadline clocking | Changes what drives V1's ladder (frame deadline instead of ALU utilization) only for latency-tolerant frames; V1's utilization control stays for the rest | None (scoped) |
| D4 Binned mode | Adds an efficiency mode; immediate mode stays | None |
| D5 RTU4 reads BVH8 | Changes a V1 spec (BVH2), keeps RTU4's quality-per-watt role and area-light signature; RTU4 still does not chase RTU5 throughput | Minor: a V1 spec line changes |
| D6 Reservoir sampling | Extends V1's area-light sampling | None |
| D7 XMX4E formats | Adds formats; burst GPU-coupled AI role unchanged | None |
| D8 | Existing V1 HWTD behaviour (Francis, Dec 17) | None | Not a proposal |
| Q1 | Closed by Francis: Druid keeps its own Xe4E instruction set | None |
| Q8 no V8 on Druid | Keeps V1's efficiency point | None |
| Q9 reframe RTU4 "firsts" | Changes V1 wording only because it is factually false; RTU4's role is kept | Wording only |


---

## V1 re-read flags (Dec 17, after Francis: "Make sure V2 threads first thing to ever does is read V1 and surrounding V1")
Surrounding V1 pages read: see v1-framing.md §9. Proposals that contradict or overlap V1:

| Item | V1 line | Flag | Action |
|---|---|---|---|
| D7 XMX4E FP4/FP6/ternary | Elementalist V1: XMX5 "delivers 2× the per-clock throughput of XMX4E at equal precision, and adds native INT2 and FP4" | **Contradicts V1.** Sub-byte FP4 is a V1 XMX5 differentiator over XMX4E | **Withdrawn.** XMX4E keeps V1's INT4/INT8/FP8/BF16 |
| D8 | ThreadDirector V1 "GPU/NPU Escalation" | V1 behaviour (Francis: "day 1 HWTD") | Removed as a proposal; recorded as V1 |
| D8 coherence answer | ZAM V1: "single coherent address space" | **Contradicted V1** | Corrected to V1 (open-questions.md D8) |
| D3 Deadline clocking | ThreadDirector V1: "Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives." | **Overlaps V1.** Predictive pre-scaling of Druid is V1 | Narrowed to the new parts: the deadline target from the display tile, mid-frame checkpoints and the headroom-capped boost |
| D9 Hush Frames | ThreadDirector V1: "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark"; "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns" | **Overlaps V1** for 2D and static frames, which V1 already hands to 2DKR | Narrowed to repeated 3D command streams only |
| D4 Binned mode | Elementalist V1: Kachelraster Engine (64×64 bins, 2 MB bin buffer, ~40% less overdraw, ~35% less bandwidth) | Not a contradiction. Borrows V1 Elementalist tech | Reworded as "Kachelraster for Druid" plus tile elimination |
| D5 RTU4 reads BVH8 | Druid V1: "BVH2 (binary traversal)"; RTU4 "not intended to compete with RTU5" | Changes a V1 spec line; the role is kept | Kept as an improvement, flagged |
| D1, D2, D6 | — | No conflict found | — |
