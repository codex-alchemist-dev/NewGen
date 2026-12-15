# Eventide X9 599HKX: Foveros 2.0 Photonic package floorplan (V2 draft, round 3)

Status: seven layouts for the coordinator and Dom-tron to choose from. No winner is picked here, and no page was edited.
Scope: the X9 flagship only. `fp.py` regenerates everything from `tiles_x9.json` and `scenarios_x9.json`, so V2 tile changes re-pack every candidate.

## 1. Ground rules used

- Mobile package: bare dies, **no IHS**. Laptop: liquid-metal TIM → vapor chamber → twin-fan fin stacks. Docked: copper micro-fin cold plate on the dock's liquid loop.
- **ZAM is never on top of or under any tile** (Francis). Stacks sit beside the tiles as ~750 µm stacks.
- **ZAM is one interleaved pool.** Every tile reaches every stack through the ONE memory-controller tile (14A-E, never split), plus DDR6 on the same tile. X9 = 8 Intel ZAM stacks × 128 GB = 1 TB, ~5.3 TB/s per stack peak (~42 TB/s), DVFS ~20 TB/s docked.
- **All tile-to-tile data is photonic** (V1 page, Francis kept it for V2). Copper carries only control and power. The V2 fabric is **~1 Pbps (125 TB/s)** aggregate, with 10.5 TB/s from the MC to each GPU tile (42 TB/s) and ~16 TB/s GPU bisection.
- **The 4 GPU tiles are one block in every layout** (Francis). **The 4 compute tiles are one CPU block** in every layout; the split version of C is kept only to show what grouping costs (section 5).
- Kept decisions: 24 MB L3 per compute tile, Thread Director on 04A, Kache Kore as its own tile, 2 Killer S1 chips, 4 SoRT dies hybrid-bonded on Klangkerne, GRF-L4 SRAM under each GPU.
- Every tile sits on the Foveros 2.0 photonic base die (Lightmatter Passage-style; the real M1000 is ~4,000 mm², multi-reticle).

## 2. The seven layouts

| | Idea | Base (mm) | Grade | What must come true |
|---|---|---|---|---|
| **A Memory Spine** | Controller bar + 8 ZAM turned 90° down the middle. GPU block west; CPU block, Kache Kore and LP cluster east. | 85.3 × 52.7 (4,494 mm²) | Grounded (HBM-style abutment, like H100 / MI300X) | Only the speculative 04A/06E nodes. |
| **B Central Hub** | Kache Kore in the middle with the CPU block on its north face and LP cluster south; GPU block east; memory bank along the north edge. | 57.5 × 75.4 (4,332 mm²) | Grounded | Same. |
| **C GPU Core + Kache Wings** | GPU block in the centre. West wing: CPU block between two 1 GB Kache slices. East wing: the other two slices + LP cluster. Memory bank south. | 67.1 × 70.7 (4,739 mm²) | Grounded | Kache works as 4 interleaved slices. |
| C-split (comparison only) | As C, but the CPU tiles are split into the two wings. | 57.7 × 76.7 | Grounded | — |
| **D ZAM Ring** | 8 stacks on the north and south package edges behind 2 mm moats; logic in the middle; square controller. | 85.7 × 65.9 (5,644 mm²) | Semi-grounded | ZAM base dies carry **optical I/O at ~42 Tbps per stack**. Under the all-photonic rule every layout needs this anyway (section 4). |
| **E Self-cooled ZAM** | A's floorplan, with micro-channels etched between the DRAM layers fed by the dock or laptop loop. HotSpot keeps 25% of ZAM heat in the package. | 85.3 × 52.7 | Speculative | Microfluidics inside a DRAM stack. It is shown in logic dies (Microsoft, 2025) but never in DRAM, and the TSVs have to route around the channels. |
| **F Fibre-attached memory module** | ZAM + controller on their own module ~5 cm away with their own cooler, joined by optical fibre. The logic package shrinks. | 63.7 × 42.8 (2,724 mm²) + module | Semi-grounded to speculative | The fibre link at ≤ 0.3 pJ/bit (≈ 100 W at 42 TB/s). Today's optical I/O is 1–5 pJ/bit (336–1,680 W). If Francis's 10 fJ/bit stack also covers fibre, the link is ~3 W. Added latency is ~2.6 ns, against 50–100 ns DRAM access. |
| **G Edge-mounted vertical ZAM** (analytic) | Stacks stand on edge along the package border, each with its own heat-pipe fin. | — | Speculative | HBM bump arrays can't edge-connect, so it needs a right-angle interposer or a photonic base die. At 1.2 pJ/bit a stack is ~24 W (20 TB/s) to ~50 W (42 TB/s), so each fin needs ≤ 2.5 K/W at 35 °C air (≤ 1.2 K/W at peak). That is easy for a heat pipe (laptop CPU coolers are 0.3–0.5 K/W). |

Images: `diemaps_all.png` (A–F), `<cand>/diemap.png`, `F/diemap_mem.png`.
Dropped: the double-sided package (Francis: the socket would need both PCB faces).

## 3. Area and power at node

The node scaling is an assumption, and every factor is a parameter in `tiles_x9.json` → `nodes`:

| Node | Logic shrink vs 22 nm | SRAM shrink vs 22 nm | Energy/op vs 22 nm | Basis |
|---|---|---|---|---|
| N4P / N3B (anchors) | 8.5× / 13× | 4.4× / 4.6× | 0.40 / 0.33 | Public density figures |
| 14A-E | 16× | 4.4× | 0.22 | Extrapolated from Intel 18A/14A, with wider rules |
| 06E (0.6 nm-class) | 60× | 9.2× | 0.10 | **Speculative** (CFET-era) |
| 04A (0.4 nm-class) | 85× | 12.3× | 0.08 | **Speculative** |

How each tool was used:

- **CACTI 7** at 22 nm (`tool-runs/cacti_22nm.txt`) gives 1.08 mm²/MB for large SRAM (64 MB = 69 mm²). SRAM area at node = MB × 1.08 × cell factor / SRAM shrink. The cell factor is 1.0 for LLC, 1.3 for L0–L2 and 2.0 for multi-ported GPU register pools.
- **Core logic** is anchored to real cores, then shrunk by the logic factor:
  - UHP = 1.3× Lion Cove logic (~3.4 mm² on N3B)
  - DP V2 = 2× Lion Cove
  - SPE = 0.8 mm² N3B (Skymont-class)
  - UHE = Lion Cove-class
  - LPE = Skymont-class
  - An Xe5 core = 7.5 mm² N4P of logic, about 4× an RTX 5090 SM.
- **McPAT 1.3** at 22 nm (`tool-runs/mcpat_22nm_cores.txt`) gave core areas UHP 2.66, DP 6.58, SPE 1.11, UHE 2.75 and LPE 2.61 mm². These are far below real cores, a known McPAT under-estimate. The A9-derived template finished; the Xeon and Penryn templates ran past 15 minutes for 8–16-wide cores. McPAT is used here only as a ratio cross-check. Its DP/UHP area ratio is 2.5×, against 1.55× in the anchor model.

Per-tile results (full parts breakdown in `areas.md`):

| Tile | Node | Count | mm² each | Box (mm) |
|---|---|---|---|---|
| Elementalist E1080 (Xe5 V2) | 04A | 4 | 300 | 17.3 × 17.3 |
| Kache Kore 4 GB (own tile) | 04A | 1 (C: 4 × 103) | 414 | 20.3 × 20.3 |
| Compute (8 UHP + 6 DP + 72 SPE, **24 MB L3**) | 04A | 4 | 43 | 7.9 × 5.4 |
| Memory controller (8× HBM4E-class PHY + DDR6) | 14A-E | 1 (never split) | 140 | 44.8 × 3.1 bar (D: 11.8 square) |
| ZAM stack (Intel ZAM, 128 GB) | DRAM | 8 | 132 | 11 × 12 |
| LP Island (16 UHE + 16 LPE) | 06E | 1 | 30 | 6.0 × 5.0 |
| I/O | 14A-E | 1 | 51 | 9.0 × 5.7 |
| Killer S1 / IPU / Display | 14A-E | 1 each | 33 / 30 / 29 | |
| MFX / Klangkerne+SoRT / PSM / Druid / BionzXR | | 1 each | 19 / 18 / 17 / 13 / 10 | |
| GNA / HNPU / LPNPU / TD / 2DKR | | 1 each | 8 / 7 / 4 / 4 / 4 | |
| **Total footprint** | | | **~3,290 mm²** | |

The memory model is in `scenarios_x9.json` → `memory_energy`: ZAM side **1.2 pJ/bit** (V1 NewGen ZAM, Francis's decision) and controller side 0.6 pJ/bit. At 20 TB/s (160 Tbps) that gives **ZAM ≈ 192 W (24 W per stack) plus ~3 W idle, and the controller ≈ 97 W**. At the full 42 TB/s peak, ZAM is ≈ 403 W. The fabric uses the attojoule photonic stack at **~10 fJ/bit** (Francis): ~1 W on battery, ~10 W docked at 1 Pbps, ≤ 80 W at the 8 Pbps ceiling.

## 4. Links and the fabric (photonic model)

Every hop is modelled as photonic: 10 fJ/bit, a fixed ~2.5 ns for serialise + E/O + O/E per hop, and 6.7 ps/mm.

| | A | B | C | C-split | D | E | F |
|---|---|---|---|---|---|---|---|
| GPU → MC (avg mm / ns) | 40 / 2.77 | 44 / 2.80 | 40 / 2.77 | 43 / 2.79 | 32 / 2.72 | 40 / 2.77 | 54 + fibre / 2.86 + ~2.6 |
| GPU → Kache (mm / ns) | 65 / 2.93 | 37 / 2.75 | 20 / 2.63 | 17 / 2.62 | 37 / 2.75 | 65 / 2.93 | 37 / 2.75 |
| GPU ↔ GPU (avg pair, mm) | 23 | 23 | 23 | 23 | 23 | 23 | 23 |
| Longest hop (mm) | 101 | 108 | 111 | 113 | 94 | 101 | — |
| ZAM on package edge | 2/8 | 4/8 | 0/8 | 0/8 | 8/8 | 2/8 | off-package |

- **Distance barely matters** (Dom-tron's point holds): every layout's average hop lands between 2.6 and 2.9 ns, and the fixed conversion cost dominates. Layouts should be chosen on thermals.
- **Fabric demand:** MC → clients 42 TB/s + GPU bisection 16 TB/s + Kache ~10 TB/s ≈ 68 TB/s = **544 Tbps, 54% of the kept 1 Pbps** (V1's 448 Tbps would be 1.21× over). At 10 fJ/bit that is ~5 W.
- **Memory controller I/O:** 42 TB/s out of a 140 mm² tile is 0.3 TB/s per mm² of optical area I/O.
- **Big consequence of the all-photonic rule:** if ZAM↔controller is photonic too, **no stack has to abut the controller**. The 44.8 mm controller bar exists only because electrical HBM-style abutment needs ~10 mm of PHY edge per stack, and at 42 TB/s that edge must carry 0.53 TB/s per mm (2.1× HBM4). With optical ZAM base dies, the controller can be a square and the stacks can go wherever the heat is best (D's layout). A, B, C and E keep the electrical bar as the grounded fallback.

## 5. HotSpot results (HotSpot 7, 3D grid 64 × 64, steady state, peak °C)

Scenarios (`scenarios_x9.json`):
- **Gaming 175 W:** laptop vapor chamber, 35 °C ambient.
- **CPU 175 W:** all-core render.
- **Unleashed 2,000 W:** rebalanced to fit 2,000 W (coordinator budget): 4 × E1080 at 275 W, CPU 4 × 119 W = 476 W, ZAM 20 TB/s = 195 W, MC 97 W, Kache 30 W, GRF-L4 4 × 8 W, fabric 10 W, platform ~60 W. Docked cold plate, 30 °C.

| Peak °C | A | B | C | C-split | D | E | F (logic / mem module) |
|---|---|---|---|---|---|---|---|
| Gaming 175 W | 81.3 | 82.4 | 83.0 | 82.5 | 83.7 | 77.9 | 76.3 / 50.4 |
| CPU 175 W | 89.4 | 92.6 | 91.0 | **84.3** | 92.5 | 87.0 | 87.0 / 46.1 |
| Unleashed: hottest (CPU block) | 149.1 | 161.0 | 172.4 | **147.1** | 173.3 | 144.0 | 171.8 / 88.2 |
| Unleashed: GPU max | 136.7 | 143.4 | 162.3 | 144.4 | 155.3 | 132.2 | 152.9 |
| Unleashed: ZAM max | 123.2 | 134.4 | 124.9 | 109.4 | **101.6** | 114.3 | 86.2 (module) |

Battery (round 1, unchanged): ~51 °C in every layout.

**Grouping the CPU block (Francis's ask), C vs C-split (`cpu_grouped_vs_split.png`):** +0.5 °C gaming, **+6.7 °C on the CPU-heavy 175 W case**, **+25 °C at Unleashed**. Four tiles of ~43 mm² at 119 W each (2.8 W/mm²) is the densest heat on the package, so packing them into one block stacks their spreading. In the laptop cases grouping costs little. At 2,000 W it is the single biggest thermal penalty in the study. The C-split heat map is the evidence.

**New limit at Unleashed:** with ZAM fixed (below), the **CPU block** becomes the hottest spot in every layout. The rebalanced 2,000 W budget puts 119 W on each ~43 mm² compute tile. Even the chilled loop leaves it at 111–127 °C. Holding ~100 °C needs either a CPU share near the bottom of the 400–600 W range (rough estimate ~95–100 W per tile, scaled from these runs, not a HotSpot result) or the CPU tiles spread apart (C-split).

## 6. ZAM over temperature at 2,000 W: the fix

Runs on A, B and D, Unleashed (`<cand>/zamfix.json`, `zamfix_chilled.png`):

| ZAM max °C (package peak) | A | B | D |
|---|---|---|---|
| No fix, 20 TB/s | 123.2 (149.1) | 134.4 (161.0) | 101.6 (173.3) |
| **Chilled dock loop** (20 °C, 0.004 K/W) | **82.4** (111.1) | **94.0** (118.9) | **66.3** (126.8) |
| DVFS cap at 10 TB/s, normal dock | 115.0 | 126.6 | 95.6 |
| Chilled loop, ZAM at the full **42 TB/s** peak | 95.1 (118.0) | 106.3 (125.6) | **76.2** (129.2) |

Proposed fix, in order of strength:
1. **Its own heat path: a chilled, lower-resistance dock loop** (20 °C water, 0.004 K/W cold plate). This alone brings ZAM under 95 °C at 20 TB/s in all three layouts. Grounded: it is a stronger pump/radiator or a small chiller in the dock.
2. **Edge placement with photonic ZAM (D)** keeps ZAM 16–28 °C cooler than abutting layouts, and is the **only layout that holds ZAM ≤ 95 °C at the full 42 TB/s** (76 °C).
3. **DVFS cap** as the safety net: the firmware lowers ZAM bandwidth when a stack nears 95 °C. On its own it is weak (−5 to −8 °C for halving bandwidth), because most of ZAM's heat comes from the logic next to it, not from ZAM itself.
4. Not worth doing (rounds 1–2): thermal pillars (−2.6 °C), a split cold-plate zone (~0 °C), a 1 mm oxide trench in the base die (~0 °C).

## 7. Trade-offs (numbers only, no pick)

- **A Memory Spine:** coolest grounded layout at Unleashed (149 °C peak, 111 °C chilled) and on CPU load; GPU → Kache is the longest hop (65 mm, still 2.9 ns). ZAM is 95 °C at the 42 TB/s peak on the chilled loop, right at the limit.
- **B Central Hub:** the V1 concept, the most compact grounded base (4,332 mm²). It runs ZAM hottest (134 °C unfixed; 106 °C at 42 TB/s even chilled) because the bank sits beside the hot hub.
- **C GPU Core + Kache Wings:** shortest GPU → Kache (20 mm). With the CPU block grouped it is the hottest grounded layout at Unleashed (172 °C). C-split is among the coolest (147 °C).
- **D ZAM Ring:** best for ZAM (102 °C unfixed, 66 °C chilled, 76 °C at 42 TB/s). The logic is packed tighter, though, so its CPU/GPU peaks are the highest (173 °C unfixed, 127 °C chilled). The base is the largest (5,644 mm²). Needs photonic ZAM base dies, which the all-photonic rule already implies.
- **E Self-cooled ZAM:** lowest Unleashed peak (144 °C) and coolest gaming (78 °C), but it rests on the most speculative technology.
- **F Fibre memory:** smallest logic package (2,724 mm²); the memory module runs 50 °C (laptop) to 88 °C (Unleashed) on its own cooler. The logic package is tightly packed (172 °C at Unleashed), and everything depends on fibre pJ/bit.
- **G Edge ZAM:** analytic only (section 2).

## 8. Lunar Lake: why "die on top, memory on the bottom"?

In Lunar Lake the memory is **not under** the die. The compute tile and platform-controller tile sit on a Foveros base die, and the two LPDDR5X packages sit **beside** them on the same package substrate. In photos it looks like "die at the top, memory at the bottom" only because of how the package is pictured. Intel puts the memory beside the logic so that the hot die touches the cooler, DRAM stays away from logic heat (DRAM has to refresh twice as often above 85 °C), the memory is a separate known-good package from a DRAM fab, and the memory PHY sits on the compute tile's edge facing it with short traces. It is the same reason ZAM is never stacked on compute here.

## 9. V1 conflicts and open items

Resolved: L3 = 24 MB; Thread Director on 04A; Kache Kore is a tile; ZAM = 8 × 128 GB = 1 TB + DDR6; one MC on 14A-E; 2 Killer S1; 4 SoRT; all-photonic fabric at ~1 Pbps and 10 fJ/bit.
Open:
1. **Layout pick** (Francis).
2. **ZAM↔MC link:** electrical abutment (A/B/C/E bar) or photonic ZAM base dies (D-style). The all-photonic rule points to photonic, which would free every layout from the bar.
3. **CPU share at Unleashed:** 119 W per compute tile is ~2.8 W/mm². Either cap it nearer ~95–100 W per tile or accept split CPU tiles.
4. **Klangkerne:** 4 SoRT × 7.2 mm² doesn't fit on 18 mm²; it is modelled as two 2-high stacks.
5. The 06E/04A density and energy factors are speculative and drive every area.

## 10. Re-run

```bash
# needs HotSpot 7 (v2-toolbox README §4), numpy, matplotlib; ~5 min per HotSpot run at 64x64
python3 fp.py --grid 64 --scen perf175_gaming,perf175_cpu,unleashed2000   # all layouts
python3 fp.py --grid 64 --only D --zamfix                                  # ZAM-fix variants
python3 fp.py --only A --redraw                                            # re-render from saved grids
python3 fp.py --scen none                                                  # geometry + links only
```
Layouts are nested HBox/VBox containers in `fp.py` (`cand_A` … `cand_F`, `cand_Cs`). Fabric inputs are under `scenarios_x9.json` → `fabric`; photonic link constants are in `tiles_x9.json` → `photonic_link`.
Round-3 HotSpot outputs are in `out/`. Round 1 (old A/B/C) and the ZAM-fix round-1 log are in `tool-runs/`.

## 11. Round 4 (Dec 15): Francis's picks, original B and original C, tightened

Francis preferred the original corner-GPU layouts (round 3's grouping cost 19–36 °C at 2,000 W). Changes made for this round:
- **Sizes re-checked:** Xe5 logic is now 9 mm²/core at N4P (coordinator: GB202 SM ≈ 2.3 mm² × 4), L1/SLM uses the kept 1 MB/core, and the XMX5 accumulators (256 KB/core) are added. **E1080 is now 359 mm², 19.0 × 19.0 mm** (it was 300). The 512 MB stacked L3 per tile is a stacked die, so it adds no footprint.
- **B2** (`cand_B2`): the platform row is gone. io, PSM and Killer 0 sit on the south edge under the hub; display is on the west edge and Killer 1 on the east edge. **2DKR touches Kache Kore's north face**, under the Thread Director.
- **C2** (`cand_C2`): **one memory controller** (a 44.8 mm bar with 4 stacks on each side) in the middle band. The band's ends touch the west and east package edges, so the I/O tiles stand there rotated and the platform row is gone. **2DKR touches Kache slice 0.**

Same inputs for all four (rebalanced 2,000 W, ZAM 1.2 pJ/bit, 10 fJ/bit fabric):

| | Base (mm) | Gaming 175 W | CPU 175 W | 2,000 W peak | 2,000 W GPU | 2,000 W ZAM |
|---|---|---|---|---|---|---|
| Original B | 60.7 × 79.2 (4,809 mm²) | 81.8 | 88.3 | 139.2 | 122.3 | 102.6 |
| **B2** | **61.1 × 75.5 (4,613 mm²)** | 82.1 | 88.6 | 139.7 | 120.0 | 101.4 |
| Original C (split MC) | 61.0 × 74.0 (4,511 mm²) | 81.5 | 87.9 | 134.2 | 112.0 | 113.6 |
| **C2 (one MC)** | **61.0 × 68.7 (4,189 mm²)** | 81.2 | 86.8 | 140.8 | 115.6 | 133.7 |

- B2 is 4% smaller than original B at the same temperatures.
- C2 is 7% smaller than original C and the smallest layout so far. Putting all 8 stacks in one central band between the four hot quadrants makes ZAM 20 °C hotter at 2,000 W (134 °C), and the peak rises 6.6 °C.
- In both layouts the 2,000 W hottest spot is still the CPU tiles (119 W each). ZAM still needs the round-3 fix (chilled dock loop, ~−30 to −40 °C on ZAM).
- Files: `out/round4/` (die maps, heat maps, HotSpot inputs per layout).

## 12. Round 5 (Dec 15): B3, Francis's lean

B3 (`cand_B3`) is B2 with two changes. The **four E1080s are mirror-symmetric**: both side strips are forced to the same height, so GPU 0/1 and 2/3 sit at the same y. The **memory bank (two rows of 4 ZAM with the controller bar between them) moves to the bottom package edge**, Lunar Lake-style. Off-package I/O (io, PSM, Killer 0) moves to the top edge above the hub; display stays on the west edge and Killer 1 on the east edge. 2DKR still touches Kache Kore. The package is the same 61.1 × 75.5 mm (4,614 mm²).

| B3 | Peak | GPU | CPU | ZAM | Kache | MC |
|---|---|---|---|---|---|---|
| Gaming 175 W | 81.5 | 80.0 | 81.4 | 78.9 | 81.2 | 76.7 |
| CPU 175 W | 88.2 | 82.0 | 88.2 | 84.2 | 87.2 | 78.8 |
| 2,000 W | 141.8 | 120.6 | 141.8 | 115.6 | 128.9 | 92.4 |

Against B2: within 0.6 °C at 175 W and +2 °C peak at 2,000 W. ZAM is +14 °C at 2,000 W because the bank now sits next to the hot CPU 2/3 row and GPUs 2/3 instead of beside the cooler I/O tiles. The round-3 chilled-loop fix still applies. Files: `out/round5/`.

B3 with the round-3 ZAM fix (chilled dock loop, 20 °C water, 0.004 K/W), 2,000 W: **ZAM 77.7 °C at 20 TB/s** (peak 102.1 °C, set by the CPU tiles) and **91.1 °C at the full 42 TB/s** (peak 110.2 °C). Both are under the 95 °C DRAM limit, so B3 needs no extra layout fix for ZAM. The 115.6 °C above is on the normal dock plate.

## 13. Round 6 (Dec 15): B3 with the LP Island on Kache Kore, 2DKR sized from parts

- **LP Island** now touches Kache Kore's west face; the west strip is right-aligned and the hub left-aligned. The GPUs stay mirrored.
- **2DKR** was a stated 4 mm². It is now built from the V1 2DKanvas spec (coordinator-checked): 8 alpha-blend units, 16 overlay layer pipes, a scanline rasteriser and blitter, a glyph/AA unit, FB compression, and 2 MB of line buffers plus a 1 MB cache. That is 9.2 mm² of N3B logic → **9.6 mm² on 14A-E (3.1 × 3.1 mm)**. There is no scan-out stage, because V2 puts scan-out on the Display tile. It still touches Kache Kore.
- The package is unchanged at 61.1 × 75.5 mm.

| B3 r6 | Peak | GPU | CPU | ZAM | LP Island |
|---|---|---|---|---|---|
| Gaming 175 W | 81.6 | 80.2 | 81.5 | 79.0 | 80.2 |
| CPU 175 W | 88.2 | 82.7 | 88.2 | 84.2 | 83.4 |
| 2,000 W (normal dock) | 142.3 | 123.1 | 142.3 | 115.9 | 113.2 |

This is within 0.5 °C of round 5 everywhere except the LP Island itself, which now sits beside the hot Kache. At 2,000 W the LP Island idles while the big cores run, so its 113 °C is inherited heat; at 175 W it is 80–83 °C. Files: `out/round6/`.

## 14. Round 7 (Dec 15): B3 clean-up per Francis

- **BionzXR resized.** Each core is a whole Sony BIONZ XR-class imaging chip. Per core (N3B): RAW ISP 4, multi-codec engines 6, image/AI engines 3, plus 8 MB of line buffers; one shared scheduler/DMA/RAW-ingest block adds 2 mm² N3B. X9 has 8 cores on 06E, which gives **35 mm² (6.5 × 5.4 mm)**, up from 9.6. This is coordinator-checked. It now touches Kache Kore's east face. MFX is unchanged and moved into the hub's top row.
- **CPU block is mirror-clean.** CPU 0/2 sit flush with Kache's left edge and CPU 1/3 flush with its right edge (new `Spread` container in `fp.py`).
- **The NPU pair sits together.** HNPU and LPNPU are side by side in the west strip, with LPNPU touching the LP Island (always-on domain), which touches Kache. GNA moved between CPU 2 and CPU 3.
- The package is 61.1 × 74.9 mm (4,574 mm²). Scenario power per tile is unchanged, so BionzXR is still modelled at its old wattage.

| B3 r7 | Peak | GPU | CPU | ZAM | LP Island |
|---|---|---|---|---|---|
| Gaming 175 W | 81.5 | 80.4 | 81.5 | 78.5 | 80.4 |
| CPU 175 W | 87.8 | 82.4 | 87.8 | 83.9 | 83.2 |
| 2,000 W (normal dock) | 139.4 | 122.4 | 139.4 | 114.4 | 116.7 |

Files: `out/round7/`.

## 15. Round 8 (Dec 15): B3 with the final E1080

- **E1080 final** (coordinator, from the Elementalist thread): a ~305 mm² 04A logic die (**17.5 × 17.5 mm**) hybrid-bonded onto a same-footprint 06E SRAM base die that holds L1/SLM, L2, cold registers and GRF-L4. It is modelled as one tile column: 92.5% of tile power in the logic die and 7.5% in the base die (`scenarios_x9.json` → `gpu` + `grfl4_each`, so tile totals are unchanged). A 400 mm² interim run was superseded and is not kept. `tiles_x9.json` gains a `footprint_mm2` override for stacked tiles.
- The display tile is rotated in the west strip so both GPU columns are the same width; the GPUs sit 1 mm from each side edge, mirrored.
- **Package: 58.1 × 71.9 mm (4,179 mm²)**, down from 4,574.
- The 2,000 W total is now 1,967 W, because GRF-L4 is part of each GPU's 275 W instead of an extra 8 W per tile.

| B3 r8 | Peak | GPU | CPU | ZAM | LP Island |
|---|---|---|---|---|---|
| Gaming 175 W | 80.5 | 79.5 | 80.5 | 77.7 | 79.4 |
| CPU 175 W | 87.7 | 82.7 | 87.7 | 85.9 | 83.2 |
| 2,000 W (normal dock) | 140.2 | 126.0 | 140.2 | 128.8 | 118.1 |

The smaller package puts ZAM closer to the GPUs: 128.8 °C at 2,000 W on the normal dock plate, up from 114 °C. The chilled-loop fix has not been re-run for this package (round 5 B3: 77.7 °C). Files: `out/round8/`.

## 16. Round 9 (Dec 15): ZAM die resized; B3 LOCKED

**Francis locked B3 as the X9 general layout.** It will evolve as V2 tiles change and new tiles are added, and the ZAM die size may be revisited then.

- **One ZAM die size across NewGen, sized to X9:** **13.84 × 12.0 mm (166 mm², +26%)**, so each row of four spans the 56.1 mm logic block exactly. At the same bit density that is **161 GB per stack, 1.26 TB on X9**. Francis's rounding ("just double it") gives **256 GB/stack = 2 TB**, which needs ~1.6× bit density or ~1.6× the DRAM layers. Capacity per product comes from stack height, HBM-style. Each ZAM controller addresses one row (4 stacks, up to 1 TB); that is trivial for its address width.
- **Bandwidth:** 5.3 TB/s per stack = 42 TB/s peak with the interface unchanged. The 26% longer die edge would allow ~6.7 TB/s per stack (~53 TB/s) if the interface widens with it.
- **ZAM power** stays at 1.2 pJ/bit: ~196 W at 20 TB/s, ~407 W at 42 TB/s, ~513 W at 53 TB/s. Idle and self-refresh are scaled ×1.26 for capacity.
- **Memory controllers (V1 ZAM page):** one 14A-E controller tile holds 2 dual-channel ZAM controllers (ctrl 1 → top row of 4, ctrl 2 → bottom row) plus a third dual-channel DDR6/LPDDR6X controller on higher SKUs. The MC tile already includes the DDR6 controller and PHY (8 mm²). In B3 the 56.1 mm MC bar ends on the west and east package edges, so the DDR PHY sits at one end for board breakout. No area change.
- Package: **58.1 × 71.3 mm (4,142 mm²)**.

| B3 r9 (locked) | Peak | GPU | CPU | ZAM |
|---|---|---|---|---|
| Gaming 175 W | 80.6 | 79.8 | 80.6 | 77.8 |
| CPU 175 W | 87.7 | 82.9 | 87.7 | 86.5 |
| 2,000 W, normal dock | 138.7 | 125.8 | 138.7 | 130.8 |
| 2,000 W, chilled dock loop | 99.9 | 87.6 | 99.9 | **92.7** |

Tile/node table for the coordinator's node re-think: `out/tile-node-table.md`. Files: `out/round9/`.

## 17. Round 10 (Dec 15): node rule applied

The node rule (Francis's decision card, coordinator reasoning):
- **04A:** busy compute (compute tiles, E1080 logic, HNPU), plus Kache Kore, kept on 04A so it fits the reticle.
- **06E:** always-on or mid-load logic (LP Island, Druid, LPNPU, BionzXR, and now the **Thread Director**, moved from 04A, and the **IPU 8.2**, moved from 14A-E). The E1080's SRAM base die is also 06E.
- **14A-E:** analog-, RF- and PHY-heavy tiles (I/O, Display, Killer S1, PSM, MFX, GNA, 2DKR, Klangkerne), plus the **memory controller**, which is 82% PHY.

Effects: the IPU shrinks from 30.1 to 8.7 mm² (3.2 × 2.7 mm) and stays beside BionzXR as an imaging pair. The Thread Director stays at the 4 mm² minimum tile. Watts are unchanged, as instructed. The package is still 58.1 × 71.3 mm. HotSpot matches round 9 to within 0.1 °C: 80.6 / 87.7 °C at 175 W, 138.7 °C at 2 kW, and ZAM at 92.7 °C on the chilled loop. Files: `out/round10/`.

## 18. Round 11a: stacking study, Foveros 2.0 V2 hop model, 14A-E update (Dec 15)

Stacking study on B3 (not re-packed): `floorplan-x9/out/stacking/README.md`, driver `stack_study.py`. Kache as SRAM
tiers is ~free thermally (+1.5 C under the CPUs, ~0 under the E1080s) and frees 414 mm². Closing the freed slot costs
+23-28 C. 2-tier CPU +26 C, 2-tier E1080 +15 C (frees 610 mm²). Its 2 kW absolute numbers used dock models that are now void.
Hop model = Foveros 2.0 V2 (F 27.5 ps + 7 ps/mm + router 0 / 0.5 ns). 14A-E logic 14.0x.

## 19. Round 11b: B4 re-pack, V1 cooling dock (Dec 15)

**All dock results before this section (normal 30 C dock, chilled 20 C loop) are VOID.** Francis rejected both. The only
2 kW case is the V1 cooling dock (dry contact): no coolant in the laptop, dock = big radiator, coolant ~40 C, lid to coolant
0.006-0.010 K/W (assumption), thermal-gate contact pad (S). Undocked limit = 176 W laptop, Tj 105 C.

B4 (`cand_B4`): Kache = 4 x 06E SRAM tiers under the E1080s; E1080 on 2 logic tiers (Francis); CPU-row spacing kept, gap
filled with low-power tiles; I/O + photonic E/O zone on the top edge; 58.1 x 67.3 mm (3,911 mm²). 176 W: 80.6 / 84.2 C.
2 kW: 120.9-137.4 C (0.006-0.010 K/W, 40 C coolant); B3 119.0 at 0.008. Holding 105 C at 2 kW needs ~0.002 K/W, or a
~1.4-1.6 kW sustained cap with 2 kW bursts. Full table, hop table and thermal-gate spec: `floorplan-x9/out/round11/README.md`.

**Canon 2 kW (Dec 15 ruling):** V1 cooling dock (dry contact), 30 C coolant, 0.004 K/W, blank-Si fill: B4 100.1 C sustained
at 2 kW (~2.1 kW holds 105 C). fp.py default.

**Canon 2 kW updated (Dec 15, later):** the VC-fin dock is now canon and the fp.py default. It is pumpless: a flat wick loop
(loop heat pipe), and the fins are one vapor chamber at ~37.5 C. B4 runs 95.1 C sustained at 2 kW. The pumped dock
(100.1 C) is now a sensitivity sweep only.

## 20. Round 12: B5, Kache central again (Dec 15)

Francis rejected Kache under the E1080s (V1 also puts Kache "at the physical center of the package"). B5 = B4 with Kache
back in B3's central slot as 2 stacked 06E SRAM tiers (16.6 mm square), small tiles around it, and CPU-row spacing kept.
E1080 = 309 mm² net logic split over 2 tiers, L2 12 MB (V1). Thread Director = 8 director cores (6.8 mm², x4 assumption).
fp.py does not inherit the tile-sizes.js 14A-E bug. 58.1 x 67.2 mm. 176 W: 81.7 / 84.8 C. 2 kW canon VC-fin dock: 93.9 C.
V1 package is 58.5 x 51 mm: B5 is ~16 mm taller because of the bottom ZAM bank (open for Francis). Details: `out/round12/README.md`.

## 21. Round 13: B6, E1080s at Kache's corners and CPUs touching Kache (Dec 15)

Francis picked option 1 (ZAM at the bottom) and restored the B3 lock: E1080s at Kache's corners, CPUs touching Kache.
B6 is 58.1 x 77.5 mm, B6c (compact: I/O + PSM above the CPUs, Killers + display on the side edges) is 58.4 x 71.3 mm.
176 W CPU 89.2 / 89.1 C, 2 kW VC-fin dock 93.4 / 94.6 C. Details: `out/round13/README.md`.
**LOCKED: B6c (Francis, Dec 15), 58.4 x 71.3 mm, fp.py default.**

## 22. Round 14: B6c table aligned (Dec 15)
ZAM 2 TB (256 GB/stack) idle power and PSM EGP-only applied. IPU/TD on 06E and 14A-E 14.0x were already in. 14A-E total 384 mm².
B6c: 176 W 84.0 / 89.7 C; 2 kW 94.7 C; ZAM at 42 TB/s 98.9 C (ZAM 90.1). Details: `out/round14/README.md`.
