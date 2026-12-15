# Fit study: missing-tile candidates in the locked X9 layout (B6c)

Research only, not V2. I used a **read-only copy** of `fp.py`, `tiles_x9.json` and `scenarios_x9.json` from v2-docs `docs/v2/intel/eventide/packaging/floorplan-x9/` (copied to /tmp/fp, nothing written back), with the HotSpot 7 build at grid 64. Scripts: `fit/fit_study.py` (thermal variants) and `fit/fit_hosts.py` (host-tile growth). Results are in `fit/out/`. Locked blocks were never moved: Kache central, CPUs touching Kache, E1080s on Kache corners, ZAM bank at the bottom.

## 1. How much slack B6c has
The package is 58.4 × 71.3 mm = 4,164 mm². Dies cover 2,883 mm², so 1,281 mm² is not die. Most of that is thin keep-out strips and margins, though. The usable rectangles are:

| Slack | Where | Size |
|---|---|---|
| Right edge column | under Killer S1 #1, beside E1080 #1/#3 | 6.8 × 36.9 mm = 251 mm² |
| Left edge column | under the display tile, beside E1080 #0/#2 | 6.6 × 31.8 mm = 209 mm² |
| West hub | between E1080 #0 and #2, left of Druid | 4.0 × 17.1 mm = 69 mm² |
| East hub | right of IPU / GNA | 3.0 × 17.1 mm = 51 mm² |
| Under CPU 2 / CPU 3 | between the south CPUs and the ZAM bank | 49 mm² + 35 mm² |

## 2. New tiles placed (package size unchanged)

| Candidate | mm² | Placed | W @176 W / 2 kW | Peak at 2 kW, added on top / budget held | Peak at 176 W (held) |
|---|---|---|---|---|---|
| C3 photonic external I/O | 66 (6.6 × 10) | right edge, between E1080 #1 and #3 (fibre exits the side) | 2 / 128 | 81.3 / 78.8 °C | 76.0 °C |
| C8 CGRA | 27.5 (5.5 × 5) | left edge, between E1080 #0 and #2 | 5 / 15 | 66.2 / 64.0 °C | 77.5 °C |
| A1 accelerator complex ×2 | 9.1 each | under CPU 2 and CPU 3 (next to Kache and the ZAM controllers) | 3 / 10 each | 92.8-93.2 / 88.0-88.3 °C | 80.9-81.3 °C |
| A7 XR vision unit | 4 (min tile) | west hub, beside the E1080s | 1.5 / 2 | 75.0 / 72.0 °C | 81.1 °C |

**All four fit in existing slack, with no change to package size or to any locked block.** A1 runs warmest because it sits between the hot south CPUs and the ZAM bank. If that matters, the east-hub slot (51 mm²) is the cooler alternative.

## 3. Candidates folded into existing tiles (`out/host_fit.md`)

| Host | Adds | Fits? | Proposed fix |
|---|---|---|---|
| Compute ×4 | B1 0.66 mm² (0.17 each) | yes | none |
| PSM | C2 + A3 + B5 = 1.4 mm² | yes (13 mm² free below) | none |
| Thread Director | A5 0.49 | yes | none |
| Klangkerne | B6 0.2 | yes | none |
| IPU | A9 0.08 | yes | none |
| I/O | B3 5.1 + A8 12.2 = 17.3 | **no** (~14 mm² free over two sides) | B3 fits in the I/O tile. Move A8's NIC/RDMA logic into the C3 photonic I/O tile (it is external I/O too). |
| Killer S1 | C6 + B4 + C9 = 4.6 | **not on #0** (boxed in) | put the radios on Killer S1 #1 only, which has 255 mm² free below it |
| Kache Kore | C1 1.23 | **no**, and it must not grow (CPUs and E1080s abut it by Francis's B3 rule) | put C1 in the Kache tier stack (0.45 % of one tier) rather than the footprint. Francis's call. |
| LP Island | A2 0.75 | **no** (boxed in) | host A2 in the LPNPU tile, which touches LP Island and has 20 mm² free on its west side |
| Memory controller | C4 1.34 | **no** (bar sits between the ZAM rows) | +0.024 mm of bar height (pushes ZAM row 2 down by the same amount), or put C4 in C3 |

## 4. Thermal results (HotSpot, grid 64, canon 2 kW = VC-fin dock)

| Variant | Package W | Peak °C | CPU max | E1080 max | ZAM max |
|---|---|---|---|---|---|
| **2 kW base B6c** (matches the floorplan thread's 94.7) | 1,967 | 94.7 | 94.7 | 92.5 | 83.3 |
| + new tiles, watts added on top | 2,132 | 97.1 | 97.1 | 95.6 | 85.6 |
| + C3 only | 2,095 | 95.9 | 95.9 | 94.7 | 84.9 |
| + A4 conversion loss only (95 % efficiency, under each load) | 2,055 | 97.5 | 97.5 | 95.2 | 85.4 |
| + C5 PIM only (+5 W per ZAM stack) | 2,007 | 95.2 | 95.2 | 93.1 | 84.2 |
| + everything (new tiles + host growth + A4 + C5), added on top | 2,286 | **101.1** | 101.1 | 99.4 | 88.9 |
| new tiles, **budget held** at 1,967 W (CPU + GPU × 0.89) | 1,967 | 91.7 | 91.7 | 90.5 | 81.7 |
| everything, **budget held** (CPU + GPU × 0.80, net 0.84 after A4) | 1,969 | 90.7 | 90.7 | 89.5 | 81.3 |
| **176 W gaming base** (matches 84.0) | 169 | 84.0 | 82.8 | 82.1 | 79.5 |
| 176 W gaming + new tiles, held | 169 | 83.4 | 82.1 | 81.6 | 79.6 |
| **176 W CPU base** (matches 89.7) | 170 | 89.7 | 89.7 | 84.5 | 82.5 |
| 176 W CPU + everything, held (CPU + GPU × 0.77) | 170 | 88.2 | 88.2 | 83.6 | 82.1 |

## What this says (trade-offs up front)
1. **Temperature is not the problem; watts are.** With everything added on top, 2 kW peaks at 101.1 °C, still under V1's 105 °C Tj max but with only 3.9 °C margin. When the package is held at its budget, peaks *fall* (90.7-91.7 °C), because watts move from the hot CPU/GPU core into cool edge tiles.
2. **The real cost is CPU/GPU watts.** At 2 kW, the new tiles take 165 W (C3 alone is 128 W), so CPU + GPU get 11 % less power. With A4 + C5 + host growth included it is 16 %. At 176 W, everything costs the CPUs and GPUs about 18 % of their watts when all candidates are busy at once, which they rarely are (C3 is dock-only and A1 is server work).
3. **A4 has the biggest single thermal cost (+2.8 °C)**, because its loss lands directly under the hottest loads. That is the trade for removing ~5,000 low-voltage package balls (deep/A4).
4. **C3 is thermally easy at the right edge** (78-84 °C at 128 W). That edge is also where its fibres exit. Its photonics would like it cooler still, which is one more reason to keep the lasers off-package (ELSFP-style, per the FOveros 2.0 thread).
5. **Nothing here needs Francis to reopen B6c.** Four small host-growth conflicts each have a local fix (section 3). The Kache C1 fix touches his locked central block, so that one is his call.

Caveat: these are fp.py's model and hand-set watts (no leakage-temperature feedback), at grid 64. They are good for deltas against the B6c baseline, not as absolute sign-off numbers.
