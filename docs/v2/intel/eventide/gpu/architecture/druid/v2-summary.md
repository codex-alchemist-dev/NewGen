# Druid V2 · Summary for review (rounds 1–10, Dec 17 2026)

> **REJECTED pitch (Francis, Dec 18 2026).** Some figures here assumed Atom uses ZAM. It does not: Atom and Atom Ultra use LPDDR6X with no Kache Kore and no HNPU, and Core i500 uses DDR6 with no NPU. The family audit is round-18-family-audit.md, and the new report is DRUID-V2-REPORT-R2.md.


> **Complete report (Dec 18):** [DRUID-V2-REPORT.md](DRUID-V2-REPORT.md), with the review answers in [round-16-review.md](round-16-review.md) and the slide deck at https://claude.ai/artifact/LWT65Z95iqUv1uD9tTqjTr. Everything is still proposed.

Status: **every item here is Proposed.** Nothing is kept until Francis decides. D10 is **favoured by Francis** (card, Dec 17), and it is still proposed. This file only gathers what the rounds already contain, with figures and where to find them. It is not a page plan. Each figure's basis, cost and "must come true" are in the file named.

Druid's V1 purpose is unchanged: Eventide's power-efficient GPU, Xe4E on Intel 06E with its **own Xe4E instruction set** (Francis), Lunar Eclipse to Elementalist's Solar Eclipse. Judged on performance per watt and low-power snappiness, with nothing that adds latency.

## 1. Spec sheet: V1 against V2 proposed (D390)

| Spec | V1 (quoted) | V2 proposed | File |
|---|---|---|---|
| Xe4E cores / shaders | 14 / 3,584 | 20 / 5,120 (D10, wide and slow) | round-2-figures §1 |
| Clock | 2.4 GHz | 1.68 GHz at ~262 mV for the same throughput; 0.20 V floor = 1.05 GHz | round-2-figures §1 |
| FP32 / XMX4E INT4 | 17.2 TFLOPS / ~553 TOPS | same peaks, at ~0.73× the voltage | round-2-figures §1 |
| XMX4E / RTU4 units | 112 / 56 | 160 / 80 | round-2-figures §1 |
| BVH | BVH2 | BVH8 (D5) | round-1 |
| L2 | not stated | 16 MB on the 06E signature cell (D1), retained across power-cut | round-1, round-3 §5 |
| Power range | 3–22 W | 3–22 W (V1 kept) | — |
| Perf per watt vs Arc B390 | "+58%" | **~4.0× lead (worst title, +40% over RTX 5060 Laptop-class)**; ~3.4× conservative | round-4, round-5 §F |
| Raster at 22 W | "RTX 5060M-class" | 5060 Laptop-class +40% (worst title) | round-5 §F |
| Cyberpunk 2077 Ultra 1080p | — | 58 / 91 / 108 fps at 8 / 15 / 22 W (median band) | round-5 §A |
| Power delivery | — | D14 Stacked Islands: 4 electrical layers, 1.05 V rail, 92.3% delivery (Zou et al.) | round-3 §3, §8–9 |
| Static (leakage) share | "Standby draw <50mW (full Xe4E die)" | ~0.9% of 22 W bottom-up at 85 °C; 10% for planning | round-3 §1 |
| ZAM bandwidth | — | 256 GB/s sustained, 400 GB/s burst, ~2.1 W | round-3 §4 |
| Wake from HWTD power-cut | "deep sleep state within a single clock cycle, and wake within two cycles" (per EU) | tile: ~104 ns warm, ~1.6 µs deep, ~0.5 µJ; shader warm ~39 nJ per core (GPGPU-Sim/AccelWattch) | round-3 §5, §5b |
| Residual when cut | — | 3.7 mW warm, 1.7 mW deep (85 °C) | round-3 §5 |
| XeSS SR cost | — | ~0.80 ms at 1080p; Quality +49–57% fps | round-5 §B, §G |
| Frame generation | — | ~1.3 ms per generated frame; slots within one scan line (86.8 ns) | round-5 §C |
| Input-to-photon (Cyberpunk, 22 W) | — | 10.7 ms with XeSS Quality; ×4 extrapolation 12.4 ms band-raced (8.5 ms with XeLL just-in-time) | round-5 §D, §J, §M |
| Esports input-to-photon | — | ~2.75–3.6 ms (CPU-bound titles) | round-5 §M |
| Ray rate | "RT rays/s at 10W +500%" (vs software RT on prior LP iGPUs) | 33.6 G nodes/s; ~0.93 G incoherent rays/s (36 nodes/ray), 1.2–1.9 G with D20 | round-5 §N–O |
| Path tracing (Cyberpunk Overdrive 1080p, 22 W) | — | **~36–69 fps** with XeSS Quality + D20 + D21 (RTX 4060-anchored) | round-5 §O |
| Low end (8 W and below) | "3W sustained active floor" | ~7.6 fps/W flat from 0.5 to ~9 W via D16 floor-then-cut (1.5× its 22 W efficiency); ~1.7–1.8× V1 at 1–5 W; casual 3D 0.08–1.2 W at 60 fps | round-13 |
| Cold wake (fully cut → first frame) | "wake within two cycles" (per EU, never cut) | **0.4–3.2 µs** with D27+D28 (was 1.5–17 µs with D23–D25); ~0.25 mW for the first ~25 ms, then ~0.05 mW; hidden by V1 TD prediction | round-15, round-17 |
| WebGL canvas in a 2DKR desktop | — | Druid 12.6 / 38.9 / 82.8 mW at 60 Hz (640×360 / 720p / 1080p canvas); static page: Druid fully cut, ~0.05 mW | round-14 |
| Gaming battery life (75 Wh, HWTD cuts Druid in menus) | — | 4.7 h (15% menus) to 5.2 h (30% menus) at 8 W GPU; 3.1–3.5 h at 15 W | round-5 §I, §L |

## 2. Proposals, one line each

| ID | Name | One line | File |
|---|---|---|---|
| D1 | Deep 06E L2 | 16 MB L2 on the signature cell (~2.0 mm²); cuts memory traffic ~30% | round-1 |
| D2 | Lane-group gating | gating at 4-lane groups on top of V1 per-EU gating (+4–11 pts gateable lane cycles in traces) | round-1, lane-trace/ |
| D3 | Frame-deadline clocking | latency-tolerant content only; off for input-driven frames | round-1, open-questions |
| D4 | Binning + tile elimination | Kachelraster-style binning (Elementalist V1) on Druid | round-1 |
| D5 | BVH8 | RTU4 reads the RTU5 BVH8 format | round-1 |
| D6 | Reservoir sampling | many-light ReSTIR-style sampling in RTU4 | round-1 |
| D9 | Hush Frames | skip repeated 3D frames (2D goes to 2DKR, V1) | round-1 |
| D10 | Wide and slow | 20 cores at 1.68 GHz / 262 mV; **favoured by Francis** | round-1, ppw/ |
| — | GPU Blink | NV-flop state retention across power-cut | round-1 |
| D11 | VRS | Tier 2 VRS (from Elementalist V1), ×1.05–1.08 on supported titles | round-2 |
| D12 | Cross-draw wave packing | fills wave tails across draws; overlaps D2 | round-2 |
| D13 | Neural texture decode | capacity mode for LPDDR-only parts; off on input-critical paths | round-2 |
| D14 | Stacked Islands | voltage-stacked shader array; whole-stack cut and DVFS only; gating in sets of 4 cores | round-3 |
| D15 | Warm-cut / deep-cut | tile power-cut sequence; L2 kept in retention | round-3 |
| D16 | Floor-then-cut | at the 0.20 V floor, race and then cut | round-3 |
| D17 | Register-file cache | hardware-managed, no encodings; ×1.045 | round-4, round-5 §E |
| D18 | Uniform detection | runtime uniform-value detection, no encodings; ×1.07 with D17 | round-4, round-5 §E |
| D19 | Band-raced rendering | present each Display band as it finishes; nearly free on D4 bins | round-5 §M |
| D20 | Ray sorting before traversal | SoRT-style binning in RTU4; 1.3–2.0× trace (Meister et al.) | round-5 §N |
| D21 | Trace-quality BVH builds | SBVH + restructure on the V1 Symbiotic BVH Pipeline; ~36 nodes/ray | round-5 §O |
| D22 | Vsync pre-wake | deep-cut between vsync-tied canvas frames, PLL relocked ~2 µs before vsync; −2 mW, 0 added latency | round-14 |
| D23 | Hot-set snapshot | NV-flop table of last frame's hot L2 lines + TLB; bulk refill on wake (AAA 109 → 42 µs) | round-15 |
| D24 | Instant-on clock | ADPLL restart from stored DCO code, ~0.1 µs; deep-cut wake 1.8 → 0.4 µs | round-15 |
| D25 | Kache parking | dropped L2 hot lines parked in Kache Kore; cold wake 1.5–17 µs, 6–44 µJ (not on Atom) | round-15 |
| D26 | Just-in-time generation | generated frames run inside the next CPU frame; ×4 at native 10.7 ms in Cyberpunk-class titles; off for latency-sensitive play | round-17 |
| D27 | Retained hot slice | 2 MB of L2 kept when fully cut, +0.2 mW, parked after ~25 ms | round-17 |
| D28 | Run-on-cold | cores start at 0.40 µs, L2 streams back from Kache in hot-set order | round-17 |
| — | HNPU speculative-verify assist (cross-tile, NPU thread, hnpu/ROUND11 §6) | no 3D only; XMX4E W4A8 at INT8 rate, at the 0.20 V floor ~172 TOPS, ~1.0–1.7 W; same 1,190–1,330 tok/s (weight-read bound); hands back within one ~15–25 µs GEMM when 3D arrives. Must come true: ≥1 TB/s fabric receive, L2 streaming ring | NPU thread |
| — | Block Max sideband | Display PR 602 cross-tile item; ~10 nJ per 1080p frame | round-5 §M |
| — | Clock-mesh reserve | 06E resonant mesh: ×1.05 fps if new, ×1.01–1.04 if V1 covers it (uncounted) | round-4 |

Withdrawn or not proposals: D7 (FP4 on XMX4E: V1 gives FP4 to XMX5), D8 (V1 HWTD behaviour).

## 3. For Francis (gathered from the rounds and the coordinator's notes)
- **Q2 lineup:** page D390/D380/D310 (14/10/6) against generator D390/D360/D330/D310 (14/12/10/7). On the morning list. Under D10 the cores scale to 20/17/14/10; D14 needs multiples of 4, so 20/16/12/8 (round-13 §5).
- **Q3 clock:** V1 2.4 GHz against generator 1.69–1.87 GHz. Under D10 the D390 runs 1.68 GHz at the same throughput. Which number the page shows is his call.
- **Q4–Q6:** power range, API row (DX13 vs DX12U on SKU pages), and where Druid lives (own tile vs LP Island). Recommendations are in open-questions.md.
- **Q9:** RTU4 "first" claims are false in the real world (Lunar/Panther Lake, Adreno X2 and RDNA 3.5 have RT). Recommend reframing them.
- **Clock-mesh reading:** whether V1's overview resonant mesh already covers the GPU tile.
- **Block Max sideband:** cross-tile agreement with Display (Druid agrees, subject to him).
- **Headline:** lead ~4.0× B390 perf per watt, conservative ~3.4×.

## 4. Self-audit (round 12, Dec 17)
- V1 quotes re-checked against the V1 HTML on main; two summary quotes fixed to V1's exact words (standby draw, per-EU sleep/wake, RT rays/s row). Other quoted lines are Francis's own words or paper titles.
- No awake-Druid baselines: battery §I/§L now give hours with HWTD cutting Druid in menus, with no "kept awake" comparison (script round5/round6.py updated, outputs re-run).
- Superseded banners on ppw/README.md, round-2-figures.md and round-3 §7, pointing to round-5 §F (4.03× worst title).
- round-1: V1's "always-on" read as available, not always awake (Francis, Dec 17; v1-conflicts A10).

## 5. Files
README.md (index), v1-framing.md, v1-conflicts.md, inherited.md, round-1-proposals.md, open-questions.md, round-2-figures.md, round-3-figures.md, round-4-technologies.md, round-5-figures.md (rounds 5–10), round-13-low-end.md, round-14-canvas.md, round-15-cold-wake.md, ppw/, lane-trace/, round3/, round5/, round13/, round14/, round15/, shader-warm/.
