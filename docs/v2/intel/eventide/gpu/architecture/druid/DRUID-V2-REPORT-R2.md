# Arc Druid V2: report, revision 2 (Dec 18 2026, after the family audit)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> Replaces DRUID-V2-REPORT.md, which Francis rejected on Dec 18 because some figures assumed Atom uses ZAM. Every family assumption below is checked against the V1 SKU pages (round-18-family-audit.md).

**Status: every item is proposed.** Francis decides. Where a question was open and was not a node decision, this report takes the best default and marks it *default (proposed)*. Those defaults are listed for Francis in §9, and none of them stopped work. There is no page plan here. The visual version is the slide deck linked from README.md.

## 1. Identity (V1, unchanged)
Arc Druid is Eventide's power-efficient GPU: **Xe4E on Intel 06E, with its own Xe4E instruction set** (Francis, Dec 17). It is to Elementalist what Lunar Eclipse is to Solar Eclipse. Headline and tagline wording is Francis's to set; nothing here proposes it. V2 is judged on performance per watt and low-power snappiness, and **nothing in V2 adds latency**.

**HWTD power-cuts Druid whenever there is no 3D work** (Francis: "no 3d? Only the 2dkr actually needs to run"). V1's "always-on" means always available, not always awake.

## 2. Lineup and spec sheet
Default (proposed): the generator names, with D14 core counts in multiples of 4.

| | D390 | D360 | D330 | D310 |
|---|---|---|---|---|
| V1 cores (generator) | 14 | 12 | 10 | 7 |
| **V2 Xe4E cores / shaders** | **20 / 5,120** | 16 / 4,096 | 12 / 3,072 | 8 / 2,048 |
| Sustained clock at envelope top | 1.68 GHz @ 262 mV, 22 W | 1.55 GHz, 15 W | 1.60 GHz, 12 W | 1.60 GHz, 8 W |
| Boost (V1 figure) | 2.4 GHz on up to 8 cores within 22 W | same rule | same rule | same rule |
| Floor | 1.05 GHz @ 0.20 V (D16) | same | same | same |
| FP32 at sustained clock | 17.2 TF | 12.7 TF | 9.8 TF | 6.6 TF |
| XMX4E / INT4 TOPS | 160 / ~553 | 128 / ~408 | 96 / ~316 | 64 / ~211 |
| RTU4 (BVH8) | 80 | 64 | 48 | 32 |
| L2 (06E signature cell) | 16 MB | 12 MB | 8 MB | 6 MB |
| Power envelope | 3–22 W (V1); **≤ ~3 W on Atom** (V1 SKU pages) | 2–15 W (V1 D380 row); ≤ ~3 W on Atom | 1.5–12 W; ≤ ~2 W on Atom A5 | 1–8 W (V1); ≤ ~2 W on Atom A3 |
| Below the envelope | D16 floor-then-cut down to ~0.5 W; fully cut ~0.05 mW | same | same | same |
| Cyberpunk 2077 Ultra 1080p native at envelope top | 108 fps | 80 fps | 62 fps | 41 fps |
| API | DirectX 13, Vulkan 1.4, OpenCL 3.1 (V1 Druid page) | same | same | same |

Druid lives on its own **Druid tile on 06E**, as the X9 floorplan models it. Default (proposed).

## 2b. Families (V1 family pages first, SKU pages where the family page is silent; round-18-family-audit.md, round-19-family-pages.md)
| Family | Dies | Memory | Kache | NPU for the HNPU assist | Druid's working range |
|---|---|---|---|---|---|
| Atom 500 | D310 (A3), D330 (A5), D360 (A7, A9; proposed, see below) | **LPDDR6X, 58.8–62.4 GB/s, no ZAM** | **none** | **no HNPU** | package 1–2 W (A3/A5), 2–3 W (A7/A9); Druid ≤ ~3 W |
| Atom Ultra 500 | D330, D360, D390, D390 | **LPDDR6X, 58.8–62.4 GB/s, no ZAM** | **none** | **no HNPU** | package 3–7 W base, 5–12 W max; Druid ≤ ~3 W |
| Core 500 | D310–D390 | ZAM, 4,125 GB/s | 0.5–3 GB | low-power HNPU | package 3–9 W base, 5–15 W max |
| Core i500 | D310–D390 (none on F) | **DDR6, 216–230 GB/s, off-package** | 1–4 GB | **no NPU** | package 14–72 W base; Druid capped by DDR6 traffic |
| Core Ultra 500 | D310–D390 | ZAM + optional DDR6 | 2–4 GB | HNPU 256 TOPS | package 5–24 W base |
| Core Xeon 500 | D390 | ZAM + optional DDR6 | 3–4 GB | HNPU 256 TOPS | package 34–55 W base |

- **Atom 500 vs Atom Ultra.** The V1 family pages give Atom Ultra a "bigger Arc Druid class than Atom 500", so Atom 500 tops out at D360 (proposed); D390 is Atom Ultra only.
- **Atom is memory-bound at 3 W (round 20).** A floor sprint needs 111–138 GB/s against 47–50 GB/s usable LPDDR6X, so the render fills the frame (41–44 ms). **D30 bandwidth-matched width (proposed):** HWTD runs the fewest cores (8) that fill the bus, giving **21.8–22.1 fps** at 3 W on any die (naive full width: 16.5–18.4). Die width only pays above ~7.5 W GPU power, which Atom never reaches.
- **Atom.** At its ~3 W ceiling a heavy title fills the usable LPDDR6X bus (memory cap 23.0–24.4 fps); casual loads need ≤ 31%. There is no Kache, so the L2 is the last cache before DRAM. D1 and D4 save ~3× more system energy per byte than on ZAM parts.
- **Core i500.** At 22 W Druid would need 222 GB/s, more than the whole DDR6 bus. Kache absorbs it; at a 50% hit rate [A] DDR6 sees 111 GB/s, ~5.3 W. **Default (proposed):** HWTD caps Druid so DDR6 traffic stays ≤ ~60% of the bus after Kache hits.
- **ZAM parts (Core, Core Ultra, Xeon)** keep the 256 GB/s sustained / 400 GB/s burst allocation, ~2.1 W.

## 3. The technologies (D-numbers), by area
**Power delivery and clocks**
- **D14 Stacked Islands.** 4 electrical layers × 5 cores in series on a 1.05 V rail at 92.3% delivery (Zou et al., MICRO 2018). A plain buck at 262 mV would give only ~71%. Cut and DVFS act on the whole stack, gating runs in sets of 4, and there is no bypass.
- **06E micro-voltage steps** (~1 mV, ~1 MHz; approved node steps) remove fixed guard band: ×1.12.
- **D10 Wide and slow** (favoured by Francis): 20 cores at 1.68 GHz instead of 14 at 2.4 GHz, ×1.855 in dynamic energy.
- **D3 Frame-deadline clocking.** For latency-tolerant content only.
- **D24 Instant-on clock.** An ADPLL restarts from its stored code in ~0.1 µs.

**Power states (Druid is never kept on)**
- **D15 Warm-cut and deep-cut, D16 Floor-then-cut, GPU Blink** (NV-flop state).
- **D22 Vsync pre-wake, D23 Hot-set snapshot, D25 Kache parking, D27 Retained hot slice (2 MB), D28 Run-on-cold** (Kache families: Core, i500, Core Ultra, Xeon).
- **D29 Whole-L2 retention (Atom and Atom Ultra, no Kache).** Keep all of L2 retained after a cut (~1.0 mW at 25 °C). Drop it only after ~0.5 s, the break-even against a 0.46 mJ LPDDR6X refill. Games never see a cold L2; a wake after a long idle costs 4.5–14 µs.
- Ladder: warm-cut 3.7 mW and 0.3 µs; deep-cut 1.7 mW and 1.8 µs (0.4 µs with D24); full cut ~0.25 mW for the first ~25 ms (slice retained), then ~0.05 mW; **0.4–3.2 µs** cold wake (round 17).

**Shader core (no new encodings: Druid's ISA stays V1's)**
- **D2 Lane-group gating, D12 Cross-draw wave packing.**
- **D17 Register-file cache, D18 Uniform detection** (×1.07 together).
- **D11 VRS** (Elementalist V1), **D13 Neural texture decode** (capacity mode, off on input paths).

**Memory**
- **D1 16 MB L2** cuts memory traffic ~30%. **D4 Binning + tile elimination** (Elementalist V1 Kachelraster).
- **Memory by family:** ZAM 256/400 GB/s (~2.1 W) on Core, Core Ultra and Xeon; LPDDR6X ≤ 47 GB/s on Atom; DDR6 behind Kache on i500. RT compression into Kache ×1.03 on every Kache family, ×1.00 on Atom.

**Ray tracing (RTU4 keeps V1's quality-per-watt role)**
- **D5 BVH8, D6 Reservoir sampling, D20 Ray sorting before traversal** (1.3–2.0× trace, Meister et al. 2025).
- **D21 Trace-quality builds** on the V1 Symbiotic BVH Pipeline: ~34–36 nodes/ray.

**Display and latency**
- **D9 Hush Frames, D19 Band-raced rendering.**
- **D26 Just-in-time generation**: generated frames run inside the next CPU frame, so ×4 adds no game-state latency in Cyberpunk-class titles (round 17).
- Block Max sideband (Display), XeSS at ~0.80 ms, Xe-MFG at 1.3 ms per generated frame.

**Cross-tile**
- HNPU speculative-verify assist (no 3D only, at the floor, ~1.0–1.7 W), **on Core, Core Ultra and Xeon only**: Atom has no HNPU and i500 has no NPU. It hands back to 3D within one ~15–25 µs GEMM.

**Withdrawn:** D7 (FP4 on XMX4E; V1 gives FP4 to XMX5). **Not a proposal:** D8 (V1 HWTD behaviour).

## 4. Headline figures
| Figure | Value |
|---|---|
| Perf per watt vs Arc B390 (worst title, ZAM/Kache families at 22 W) | **~4.0× lead** (4.03×, +40% over RTX 5060 Laptop-class at 22 W); **~3.4× conservative** (derived: low-case chain 3.05× × uncounted levers ×1.125, round 17 §3) |
| Bands (worst / median / best) | 3.40× / 4.03× / 4.72× |
| Cyberpunk 2077 Ultra 1080p at 8 / 15 / 22 W | 58 / 91 / 108 fps (median band, native) |
| Low end | flat **~7.6 fps/W from 0.5 to ~9 W**; 3 W = 22.7 fps native on ZAM families (21.8–22.1 on Atom LPDDR6X, D30), ~38 with XeSS Quality |
| Casual 3D at 60 fps | 0.08 W (WebGL) to 1.2 W (older AAA at low) |
| Input-to-photon, Cyberpunk at 22 W | 10.7 ms (XeSS Quality), also with Xe-MFG ×4 via D26 (8.5 ms with D19); camera turn ~0.7 ms via late-warp; B390 laptop today 60–80+ ms |
| Esports input-to-photon | ~2.75–3.6 ms |
| Path tracing (Cyberpunk Overdrive 1080p, 22 W) | native ~17–29 fps; XeSS Quality + D20 + D21 ~36–69; + MFG ×2 ~62–118 |
| Gaming battery (75 Wh, ZAM laptop) | 4.7 h at 8 W GPU (15% menus), 5.2 h (30% menus) |
| Phone (Atom Ultra, V1 18.5 Wh pack, LPDDR6X counted), casual 3D at 60 fps | **5.5–10.2 h** |
| Atom A3 (D310, 1 W / 2 W package) | Cyberpunk Ultra 1080p 4.5 / 11.2 fps native (~7.5 / ~19 with XeSS Quality); casual 3D fits at base power |
| Atom vs V1 at 1–3 W | ~1.7–1.8× (round 13) |
| WebGL canvas in a 2DKR desktop | 12.6 / 38.9 / 82.8 mW (640×360 / 720p / 1080p at 60 Hz); static ~0.05 mW |
| Cold wake, fully cut → first frame | 0.4–3.2 µs on Kache families (D27+D28); Atom: 0.4 µs within 0.5 s of a cut (D29), 4.5–14 µs after a long idle |

## 5. The PPW chain (worst title, × B390)
1.58 (V1) → ×1.08 D1 → ×1.03 D4 → ×1.01 D2 → ×1.12 micro-voltage → ×1.086 D14 → ×1.855 D10 → ×0.914 leakage → ×1.03 Kache RT compression → ×1.07 D17+D18 = **4.03×** (108.6 fps at 22 W). Itemised in round-16-review.md §8.

## 6. Decisions and why
| Decision | Why |
|---|---|
| Wide and slow (20 cores) | Dynamic energy falls with V²; 06E is built for moderate clocks; Francis favoured it |
| Voltage stacking instead of a low-V buck | A buck at 262 mV gives ~71%; the stack gives 92.3% |
| Always cut when idle, never kept on | Francis's rule; cut beats clock-gated idle for gaps over ~6 µs |
| L2 kept in retention while cut, parked in Kache when dropped (D29 on Atom: retained for ~0.5 s, no Kache) | "power cutting stuff like memory is bad"; the refill sets the cold wake |
| Floor-then-cut below ~9 W | Same energy per operation on any core count; shorter frames, so lower latency |
| No V8 burst on Druid | Elementalist owns burst; 06E is built for moderate clocks |
| No ISA changes | Francis: Druid keeps its own Xe4E ISA. D17 and D18 are microarchitecture only |
| Frame gen on but latency-neutral (D26 caps N), off for latency-sensitive play | D26 hides (N−1) × 1.3 ms inside the CPU frame: ×4 at 10.7 ms in Cyberpunk-class titles; esports CPU frames are too short |
| Keep 2 MB of L2 retained when fully cut (D27) | +0.2 mW for ~25 ms buys a ~2.6 µs AAA cold wake (3.2 µs after the slice is parked) instead of 17 µs; "power cutting stuff like memory is bad" |
| No native-60 path-tracing claim | Native is ~17–29 fps; 60 needs XeSS + MFG |

## 7. Must come true
- 06E alpha-power fit (Vt 0.12 V, α 1.3) holds near threshold.
- Stacked-island balance is held by the wave dispatcher every clock, with a per-layer clamp.
- 06E SRAM assist cell works at 0.2 V.
- GPU Blink NV flops on 06E (unsized).
- Kache has capacity for up to 16 MB of victim lines per Druid cut (Kache families).
- Atom: LPDDR6X-9800 dual-channel gives ≥ 47 GB/s to Druid at its ~3 W ceiling; L2 retention ~1 mW at 25 °C (D29).
- i500: Kache absorbs ≥ ~50% of Druid's traffic at 22 W.
- Druid's fabric port receives ≥1 TB/s (HNPU assist; Core, Core Ultra, Xeon).
- RTU4 reaches 0.6–1.0 of Ada's RT per raster unit.
- D26: the per-title CPU-time estimate is within ~0.3 ms. D27/D28: 256 misses in flight; L2 tags and hot-set table survive the cut.
- For the lead PPW figure: D10's voltage fit and the ≤10% leakage share (the two biggest lifts over the conservative line).

## 8. V1 conflicts and defaults (from v1-conflicts.md)
| Conflict | Default (proposed) |
|---|---|
| Lineup: page D390/D380/D310 vs generator four | Generator names, 20/16/12/8 cores |
| Clock: 2.4 GHz vs 1.69–1.87 GHz | 1.68 GHz sustained all-core; 2.4 GHz kept as boost |
| Power: page 3–22 W vs SKU pages "max ~3W active" | Both: "max ~3W active" is the Atom/Atom Ultra figure (SKU pages); 3–22 W elsewhere |
| i500 "no LP Island" vs "LP Island is present on every Eventide SKU" | Noted; Druid is its own tile, so it is unaffected |
| Atom/i500 DirectStorage "DDR6 through ZAM to the Kache Kore bLLC" | Noted; neither family has ZAM, and Atom has no Kache |
| API: DirectX 13 vs "DX12U FL 12_1" | DirectX 13, matching the Druid page and Elementalist |
| Where Druid lives | Own Druid tile on 06E (floorplan); i500 carries it without an LP Island |
| RTU4 "first time" / "none at this tier" | Reframe around quality per watt and area-light sampling; the "first" claims are false |
| +58% PPW | Replaced by ~4.0× / ~3.4× |
| Clock ladder "32-step" | 06E micro steps, with D3 as the controller |

## 9. For Francis's morning list (none blocks work)
1. Lineup names and core counts (Q2): default 20/16/12/8.
2. Which clock the page leads with (Q3): default 1.68 GHz sustained, 2.4 GHz boost.
3. Perf-per-watt figure: ~4.0× lead, ~3.4× conservative (figures only; headline wording is his).
4. The clock-mesh reserve: kept uncounted.
5. Block Max sideband with Display: Druid agrees.
6. Frame-generation default: on and latency-neutral via D26, off for latency-sensitive play.
7. i500 Druid cap: HWTD holds DDR6 traffic ≤ ~60% of the bus (default 22 W with Kache, otherwise 15 W).
8. Atom: D29 whole-L2 retention for ~0.5 s.
9. Atom 500 top die: default D360, with D390 on Atom Ultra only (V1 family pages: Atom Ultra has the bigger Druid class).
10. D30 bandwidth-matched width on Atom (no Kache): default on.

## 10. Files
Rounds 1–20 (round-*.md; round 18 = the family audit, round 19 = family-page re-check, round 20 = Atom bandwidth), v1-framing.md, v1-conflicts.md, inherited.md, open-questions.md, v2-summary.md, and scripts in ppw/, lane-trace/, round3/, round5/, round13/–round18/, shader-warm/.
