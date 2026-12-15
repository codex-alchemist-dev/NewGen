# Reference latencies for the tiles without a fact-sheet latency figure

Overnight research (not V2). These are **reference numbers, not decisions**. Each one is derived from V1's own specs (clocks, cache sizes, frame rates) plus real measured precedent, using the coordinator's fabric hop model. Francis decides what, if anything, goes on a page.

## First, a correction to TILE-NUMBERS

The 13-tile "no latency" list in [TILE-NUMBERS](TILE-NUMBERS.md) came from spec tables only. Searching the full page text shows that 8 of those 13 tiles do state a time figure, just outside the tables:

| Tile | V1 time figure found in the page text | Page |
|---|---|---|
| 2DKR | "Sub-ms UI Latency" / "<0.3ms" | GPU/2DKanvas |
| BionzXR | "Encode latency: <6ms @ 1080p120"; "VRV1/VRV2 native encode with <6ms latency" | Tile/BionzXR |
| Compute (Solar Eclipse, Venusmont) | "sub-100ns arbitration latency"; Venusmont "Per-core <1ns gate transition" | CPU/SolarEclipse, CPU/Venusmont |
| Elementalist | "<2 ns" tile-to-tile; Kache "~8 ns" | GPU/Elementalist |
| HNPU | "~0.5–1.2 ms per frame (independent of GPU load)" (XeSS 5.0) | Tile/HNPU |
| I/O | PCIe / storage | PCIe 7.0, NVMe 3.0 ~24 GB/s | **Device→host 64 B DMA read round trip: 547 ns median, 573 ns p99 (Xeon E5, measured; [pcie-bench](https://www.cl.cam.ac.uk/research/srg/netos/projects/pcie-bench/neugebauer2018understanding-slides.pdf)) · NAND 4K QD1 read ~30 µs class (a reader's 120–140 MB/s on WD SN8100, weak source)** | measured RTT; QD1 from throughput | G / S |
| Killer S1 | "<30ms" gaming latency; "~8ms" single path; BT "<2ms" overhead | Tile/KillerS1 |
| LP Island (Lunar Eclipse, Darkmont) | "<1ns clock-gate and power-gate transitions." | CPU/LunarEclipse, CPU/Darkmont |

**The real gaps, where V1 states no time figure anywhere:** Display, Druid, GNA, MFX, PSM, plus Sunset Cove (the DP core) and every CPU cache level. TILE-NUMBERS and MORNING-BRIEF are corrected.

## Model and precedent used

- **Fabric hop (coordinator model):** t = 27.5 ps fixed + 7 ps/mm + router (0 for a circuit path, 0.5 ns for a packet). On the locked B6c package (58.4 × 71.3 mm, Kache in the centre):

| Path | Distance | Circuit | Packet |
|---|---|---|---|
| inner-ring tile → Kache | ~15 mm | 0.13 ns | 0.63 ns |
| outer-ring tile → Kache | ~30 mm | 0.24 ns | 0.74 ns |
| edge tile → far edge tile | ~45 mm | 0.34 ns | 0.84 ns |

  All three sit well inside V1's "<2 ns" tile-to-tile figure.
- **CPU caches (measured, Lion Cove in Lunar Lake at 4.8 GHz, [Chips and Cheese](https://old.chipsandcheese.com/2024/09/27/lion-cove-intels-p-core-roars/)):** L0 48 KB = 4 cycles, L1 192 KB = 9 cycles (1.88 ns), L2 2.5 MB = 17 cycles, L3 12 MB = 51 cycles. Bigger V1 caches get a cycle or two more by size, as is normal.
- **GPU (measured, Battlemage B580, [Chips and Cheese](https://chipsandcheese.com/p/intels-battlemage-architecture)):** the 256 KB L1/SLM block is "just over 15 ns"; VRAM is "just over 300 ns".
- **Media chain:** the best hardware ultra-low-latency encode → decode chain measured end to end is 83 ms (5 frames at 60p), and Intel reached it on HEVC and AV1 ([arXiv 2511.18688](https://arxiv.org/html/2511.18688v2)). That figure covers capture through display, not the codec alone.
- **Noise suppression:** RNNoise uses 10 ms of look-ahead ([Valin](https://jmvalin.ca/demo/rnnoise)).
- **TPM signing:** a Chrome study of real TPMs measured ECDSA P-256 at 200 ms median and 600 ms p95 ([stiankri](https://stiankri.substack.com/p/tpm-performance)).

G = grounded in measured precedent. S = a derivation that rests on a stated assumption.

## Reference numbers per tile

| Tile | Metric | V1 inputs | Reference value | How | G/S |
|---|---|---|---|---|---|
| Compute: Solar Eclipse (UHP) | L0 / L2 / L3 load-to-use | 6.0 GHz, L0 96 KB, L2 4 MB, L3 24 MB/tile | **L0 ~5 cyc = 0.8 ns · L2 ~18–20 cyc = 3.0–3.3 ns · L3 ~55–60 cyc = 9–10 ns** | Lion Cove cycles + size step | G |
| Compute: Sunset Cove (DP) | L0 / L2 | 5.2 GHz, L0 128 KB, L2 6 MB | **L0 ~5 cyc = 1.0 ns · L2 ~20–22 cyc = 3.8–4.2 ns** | same | G |
| Compute: Venusmont (SPE) | L0 / cluster L2 | 3.6 GHz, L0 24 KB shared, L2 2 MB / 9 cores | **L0 ~4 cyc = 1.1 ns · L2 ~18–20 cyc = 5.0–5.6 ns** | E-core cluster L2 ~17–19 cyc | G |
| Compute → Kache | core to bLLC | V1 "~8 ns" | **~8 ns array access after the L3 lookup; ~17–18 ns from the core on a full L3 miss** (L3 9–10 ns + hop 0.63 ns + V1's 8 ns) | sum | S |
| LP Island: Lunar Eclipse | L2 / L3 | 4.8 GHz, L2 3 MB, L3 8 MB | **L2 ~17 cyc = 3.5 ns · L3 ~45 cyc = 9.4 ns** | Lion Cove / LNL cycles | G |
| LP Island: Darkmont | cluster L2 | 3.0 GHz, L2 1 MB / 4 cores | **~18 cyc = 6 ns** | E-core L2 | G |
| Elementalist (E1080) | L1, Kache, ZAM | 2.5 GHz boost, L1 192 KB/core, V1 Kache ~8 ns | **L1 ~40 cyc = 16 ns · Kache ~8 ns + 0.63 ns hop · ZAM ~60–80 ns** (DRAM array ~45 ns + controller + hop) vs B580 VRAM ~300 ns | B580 SLM cycles; DRAM tRC class | G/S |
| Druid (D390) | L1, Kache | 2.4 GHz boost | **L1 ~40 cyc = 17 ns · Kache ~8 ns + 0.63–0.74 ns hop** | same | G/S |
| 2DKR | compose → scan-out | 8K60 per output, scanline pipeline, V1 "<0.3ms" UI latency | **8K60 line = 3.86 µs; a 2–4-line pipeline = 8–15 µs**, leaving >280 µs of V1's 0.3 ms budget for input and update | 16.67 ms / 4,320 lines | G |
| Display | pipe latency at 16K@1200 | 16K@1200 Hz, no-MUX fabric | **Frame 0.83 ms · line ~96 ns (8,640 lines, before blanking) · pipe ~0.3–0.5 µs (3–5 lines) · no-MUX path adds one hop, 0.63–0.84 ns, under 1% of one line** | arithmetic | G |
| HNPU | LLM decode per token | V1 ZAM 5–6 TB/s; 32 MB scratchpad | **8B INT4 (4 GB): 0.67–0.8 ms/token (1,250–1,500 tok/s ceiling) · 8B INT2 (2 GB): 0.33–0.4 ms/token** (bandwidth-bound; scratchpad too small to hold the weights). At the V2 floorplan's 42 TB/s: ~0.1 ms/token at INT4 | weights / bandwidth | S |
| GNA | noise-suppression delay | "milliwatt-class", Klangkerne path | **~10 ms frame + ~10 ms look-ahead = ~20 ms algorithmic** + Klangkerne <1 ms | RNNoise | G |
| MFX | decode latency per frame | AV1/AV2 8K @ 120 fps | **one 8K frame ≤ 8.3 ms; one 4K frame ~2.1 ms at the same pixel rate**; low-latency mode ≈ 1 frame of buffering | pixel-rate arithmetic | G |
| BionzXR | check of V1 | V1 "<6ms @ 1080p120" | consistent: 1080p120 frame = 8.3 ms, so <6 ms implies sub-frame (slice) encoding, as ULL encoders do | arithmetic | G |
| I/O | PCIe / storage | PCIe 7.0, NVMe 3.0 ~24 GB/s | **root-complex traversal ~100–200 ns · NAND 4K read 50–100 µs (device-bound)** | typical figures, not web-checked tonight | S |
| Killer S1 | on-package | outer ring | V1 covers air latency; on package the modem → Kache path is **~0.74 ns**, negligible | hop model | G |
| PSM | attestation / boot | on-tile key vault, dual root | **discrete-TPM P-256 sign: 200 ms median (measured). An on-tile hardware ECDSA engine is a ~0.1–1 ms-class target · SHA-384 measure of 64 MB of firmware at 1–4 GB/s = 16–64 ms · key-vault fetch: one hop ~0.84 ns + engine time** | Chrome TPM study; engine rate assumed | G/S |

## Notes for the V2 talks (observations, not proposals)

1. **Kache "~8 ns".** A 24 MB L3 at 6 GHz lands near 9–10 ns on precedent, so V1's 8 ns reads most naturally as Kache's own access time once the L3 lookup misses. Full core-to-Kache is then ~17–18 ns, which is still 4× faster than DDR5's ~70 ns and ~17× faster than B580 VRAM. This is a strong figure as either reading.
2. **ZAM vs GPU VRAM.** On-package ZAM at ~60–80 ns is about 4–5× faster than discrete-GPU VRAM (~300 ns, measured on B580). This is a natural strength for V1's unified-memory story.
3. **Display.** At 16K@1200 a line is ~96 ns, so the no-MUX hop of under 1 ns is below 1% of a line. V1's "no added latency" holds at line level.

## Round 19 web check of the S rows

- **I/O:** promoted to G for the PCIe round trip (measured 547 ns median). The NAND QD1 figure stays S, because the only number found is a reader comment.
- **PSM:** no published latency found for hardware ECDSA P-256 signing (OpenTitan's paper gives only a speedup), so the 0.1–1 ms on-tile target stays S. The measured 200 ms discrete-TPM median stands.
- **GPU L2:** Chips and Cheese gives no ns figure for B580 L2, so no L2 row was added. The E1080 L1 and ZAM rows stand as written.
