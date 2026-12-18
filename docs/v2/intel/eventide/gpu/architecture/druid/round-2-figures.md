# Druid V2 round 2: more technologies and hard figures (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> **Superseded figures.** Round 2 PPW lines (×1.06 regulators, D10 ×1.45 at 30% leakage, 3.40× chain) are replaced by round 3 (D14, 10% leakage, ×1.70) and round-5-figures.md §F (4.03× worst title). 3.40× survives only as the worst-title band and the ~3.4× conservative line.

Francis (Dec 17): "your progress is good. Just needs more tech and shit and figures. Lots of figures will be important when we make pages EVENTUALLY." Everything here is a pitch, built on Xe4E with Druid's own instruction set, and fitted to V1's efficiency purpose. "(mine)" marks arithmetic for the coordinator to check.

## 1. D390 V2 spec sheet (with D10 favoured by Francis)
| Item | V1 D390 | V2 D390 (proposed) | Basis |
|---|---|---|---|
| Xe4E cores | 14 | 20 | D10 (Francis favoured, card Dec 17) |
| Shaders | 3,584 | 5,120 | 256 per core (V1) |
| Clock at same throughput | 2.4 GHz | 1.68 GHz at ~262 mV | 06E alpha-power model (ppw/) |
| FP32 peak | 17.2 TFLOPS | 17.2 TFLOPS | 5,120 × 2 × 1.68 GHz (mine) |
| XMX4E units | 112 | 160 | 8 per core (V1 ratio) |
| XMX4E INT4 | ~553 TOPS | ~553 TOPS | 160 × 2,057 ops/clk × 1.68 GHz (mine) |
| RTU4 units | 56 | 80 | 4 per core (V1 ratio) |
| L2 | not stated | 16 MB, ~2.0 mm² | D1 (06E signature cell) |
| Game perf/W vs B390 | +58% | ~3.4× (worst title, with margin items) | ppw/README.md |
| Raster at 22 W | "RTX 5060M-class" | RTX 5060 Laptop-class +18% | ppw/README.md |
| TDP range | 3–22 W | 3–22 W (V1 kept) | V1 |

Smaller parts, scaled by the same 20/14 core ratio (proposal only; which lineup is canon (Q2) is on Francis's morning list and not decided): D360 12 → 17 cores, D330 10 → 14, D310 7 → 10.

Same peak FLOPs, TOPS and RT rate as V1, but at about 0.73× the voltage. The V2 gain is all efficiency, as Druid's purpose asks.

**Clock derivation (06E alpha-power model; coordinator-checked Dec 17).** f(V) = k·(V − Vt)^α / V, anchored at 2 GHz at 0.30 V, with Vt = 0.12 V and α = 1.3.
- 0.30 V: (0.18)^1.3 / 0.30 = 0.3587 → 2.00 GHz (the anchor)
- 0.262 V: (0.142)^1.3 / 0.262 = 0.3019 → 2.00 × 0.3019 / 0.3587 = **1.68 GHz** (V2 D390, 20 cores)
- 0.357 V: (0.237)^1.3 / 0.357 = 0.4311 → 2.00 × 0.4311 / 0.3587 = **2.40 GHz** (the V1 D390 clock, 14 cores)

So 20 cores at 1.68 GHz match V1's 14 cores at 2.4 GHz in throughput (20 × 1.68 = 33.6 = 14 × 2.4) at 262 instead of 357 mV.

**What 3.40× already includes.** The PPW figure in ppw/ is net of three separate costs, with no double count:
1. **Leakage on +43% area.** D10's gain is computed with an explicit leakage term on all 20 cores: leak = share × (20/14) × (V2/V1), at a 30% leakage share (Lumen used 20%). With that term, 20 cores give 1.45× at a 30% share and 1.56× at 20%. The Inversa library line then lowers the share to 20%.
2. **Voltage margin.** Counted only in the micro-voltage line (×1.12: the setpoint sits 1–2 mV over each island's measured Vmin instead of a ~6% fixed guard band).
3. **Conversion loss.** Counted only in the per-island regulator line (×1.06: >90% vs ~85% board regulation). That line carries no voltage margin.

## 2. Named-title estimates, D390 V2 at 22 W (mine)
Method: Notebookcheck's B390 fps at ~39 W GPU (1080p, same review as the PPW baseline) × the worst-title PPW gain 3.40 × 22/39. This assumes each title scales with GPU perf/W. That does **not** hold for CPU-bound titles, which are marked.

| Title (1080p) | B390 fps (~39 W) | D390 V2 fps at 22 W (est.) | Note |
|---|---|---|---|
| Cyberpunk 2077 Ultra | 47.7 | ~91 | headline title |
| Baldur's Gate 3 | 44.6 | ~86 | |
| Final Fantasy XV | 54.1 | ~104 | |
| Strange Brigade | 99.4 | ~191 | |
| GTA V | 45.1 | ~86 | likely CPU-bound; GPU estimate only |
| Dota 2 Reborn | 111.8 | ~214 | CPU-bound; GPU estimate only |
| X-Plane 11.11 | 41.2 | ~79 | CPU-bound; GPU estimate only |

## 3. Figures for round 1 items
| Item | Perf / energy | W | mm² | Latency | Source of figure |
|---|---|---|---|---|---|
| D1 16 MB L2 | ×1.08 game PPW | DRAM+fabric −30% traffic | ~2.0 | fewer DRAM misses | coordinator math; Intel Xe3 L2 data |
| D2 4-lane gating | +4 to +11 pts gateable lane-cycles over V1 (0 on packed work) | ×1.01 PPW | unsized | 2-cycle wake (V1) | lane-trace/ |
| D3 Deadline clocking | capped content only | boost ≤ envelope headroom, r ≈ 1.28 at 12 W | 0 (HWTD logic) | off for input-driven frames | open-questions.md |
| D4 Kachelraster + elimination | ×1.15 typical, ×1.03 worst title | | unsized | immediate mode for latency passes | Elementalist V1 Kachelraster |
| D5 RTU4 BVH8 | 1.5–2.4× fewer bytes per descent | | unsized | | CWBVH (HPG 2017) |
| D5 refit 1M tris | ~63 MB, ~0.32 ms at 200 GB/s | | | ~2% of 16.7 ms | open-questions.md |
| D9 Hush Frames | front end gated on repeated 3D streams | unsized | unsized | none | |
| D10 20 cores | ×1.45 (30% leakage) / ×1.56 (20%) | same 22 W cap | +43% shader array | | ppw/ |
| GPU Blink | idle/low-activity | unsized | unsized | resume without reload | coordinator item |

## 4. New technologies (round 2)

### D11. Variable-rate shading for Druid (borrowed from Elementalist V1)
- **What.** Druid gets Tier 2 VRS with a hardware rate-image generator driven by luminance and motion, as in Elementalist V1's "predictive variable-rate shading".
- **V1 check.** Not on the Druid page; it is an Elementalist V1 engine. Borrowing it fits Druid's purpose (less shading per frame).
- **Figures.** Gears 5 / Gears Tactics with Tier 2 VRS: 8–12% frame-time saving at Ultra and up to 20% at heavier settings (Microsoft DirectX blog). At a fixed frame rate that is roughly an 8–12% shading-energy cut, PPW about ×1.05–1.08 on supported titles (mine). Not in the headline, since it is title-dependent.
- **Cost.** The rate-image generator is small (unsized).

### D12. Cross-draw wave packing
- **What.** When consecutive draws share the same shader and state (common with bindless engines), Druid packs their pixels into the same waves, so small draws do not leave tail lanes empty.
- **V1 check.** Not in V1.
- **Figures (mine, from the D2 proxy's draw-size mix).**
  - Tail lanes waste 9.6% of lane-cycles at 32-wide waves, 5.1% at 16-wide and 2.4% at 8-wide.
  - Packing recovers most of that on small-draw-heavy scenes: up to ~9% shading throughput, so about ×1.04–1.08 PPW on those scenes.
  - It also removes most of what D2's lane gating was saving there. The two overlap, and D12 is the better use of the lanes: they do work instead of sleeping.
- **Precedent.** Driver-side draw merging and instancing; GPUs already pack quads from several triangles of one draw.
- **Cost.** A state-match check in the front end (unsized).

### D13. Neural texture decode on XMX4E (capacity mode)
- **What.** Textures stay neurally compressed in memory and XMX4E decodes them on sample. This is a capacity feature for LPDDR-only Atom phones (8–24 GB, V1), not a PPW feature.
- **V1 check.** Not in V1. Uses XMX4E inside its V1 role (GPU-coupled burst AI).
- **Figures.** NVIDIA RTX Neural Texture Compression, inference on sample: about 85% less texture memory than inference on load (BCn). Cost about 0.6–0.85 ms per frame at 1080p on RTX 5060 / 4060 Laptop-class GPUs (Tom's Hardware benchmark). On a 60 fps phone frame that is ~4–5% of the frame, so HWTD enables it only when memory is the limit.
- **Latency rule.** Druid is Lunar-class, so nothing may add latency. D13 is **off** on Lunar-class and input-critical paths: input-driven frames, low-latency mode and anything on the late-latch/flip path. It runs only where a frame has no input deadline and memory is the limit.
- **Cost.** Decode time per frame as above. No added silicon beyond XMX4E.

### Considered and not proposed
- **Frame generation and upscaling on XMX4E.** Already V1 ("Real-time image upscaling … frame generation"); figures only, not a proposal.
- **Mesh shading and early-Z.** Baseline API features, not Druid inventions.

Sources: Notebookcheck B390 analysis; Microsoft DirectX blog "Moving Gears to Tier 2 Variable Rate Shading" (devblogs.microsoft.com/directx/gears-vrs-tier2/); Tom's Hardware "Benchmarking Nvidia's RTX Neural Texture Compression"; lane-trace/ and ppw/ in this folder.
