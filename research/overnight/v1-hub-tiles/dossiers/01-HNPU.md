# Dossier 01 — HNPU (High-Performance Neural Processing Unit)

Source: `main` @ e240fba. Locations cite the text extracts in `../sources/` (`HUB.txt:line`, `Tile_HNPU.txt:line`) and `tile-catalog.js` key `hnpu`. Raw HTML: `Intel/Eventide/index.html`, `Intel/Eventide/Tile/HNPU/index.html`.

## 1. What it is
The primary AI inference tile of Eventide. A dedicated "tile-array" matrix fabric on **Intel 04A**, separate from CPU and GPU tiles. Paired with the always-on LPNPU (06E); together "344 TOPS". Coordinated by the hardware Thread Director in a 3-level escalation ladder (LPNPU → HNPU → GPU XMX5).

## 2. V1 framing — verbatim words
| Where | Exact text |
|---|---|
| Tile page hero eyebrow (`Tile_HNPU.txt:3`) | "AI Compute · HNPU · Intel 04A" |
| Tile page headline (`:4`) | "256 TOPS. On the World's Most Advanced Node." |
| Tile page lede (`:5`) | "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads. Manufactured on Intel 04A—the same cutting-edge node as the HPiGPU—the HNPU delivers unprecedented neural network density and power efficiency for next-generation client compute." |
| Badges (`:6-11`) | "Intel 04A" · "256 TOPS" · "INT2→FP32" · "OpenVINO 5.0" · "XeSS 5.0" · "Sole Intel IP" |
| Stat strip (`:12-19`) | "256 TOPS Peak Throughput" · "32 MB Scratchpad SRAM" · "7 Precision Modes" · "344 TOPS w/ LPNPU" |
| Hub card eyebrow (`HUB.txt:1025-1027`) | "High-Performance NPU · Intel 04A" / "HNPU" / "Neural Processing Unit · Intel 04A · Compute Tile" |
| Hub card body (`HUB.txt:1028-1032`) | "The flagship neural processor in the Eventide lineup. Built on Intel's most advanced node, the HNPU delivers 256 TOPS with full INT2 through FP32 precision coverage and 32 MB of tightly-coupled on-die scratchpad SRAM for model weight staging. Handles Copilot+ AI features, real-time XeSS 5.0, LLM inference, and heavy background AI workloads — coordinated with the LPNPU by the Hardware Thread Director." |
| Hub stat chips (`HUB.txt:1043-1048`) | "256 TOPS" · "32 MB SRAM" · "7 Precisions" |
| Hub section heading (`HUB.txt:1024`) | "◆ AI Compute Tiles" |
| Catalog tagline | "The world's most advanced node, built for matrix math." |
| Catalog short | "The high-throughput NPU tile — the primary AI inference engine on every Eventide part." |
| Hub top badge (`HUB.txt:16`) | "256 TOPS NPU" |
| Architecture heading (`Tile_HNPU.txt:20`) | "Tile-Array NPU Architecture" |
| Key sentence (`:22-24`) | "INT2 matrix multiplication is the cornerstone of the HNPU's breakthrough throughput. By reducing datapath width to 2-bit integer operations, the HNPU achieves 4× the effective throughput of INT4 at the same silicon area" |

## 3. Every spec (V1)
| Spec | Value | Where |
|---|---|---|
| AI throughput | 256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16) | Tile spec table |
| Precision ladder (bar chart) | INT2 256T · INT4 180T · INT8 120T · FP8 96T · BF16 48T · FP16 48T · FP32 ~12T | Tile "Precision Modes & Effective Throughput" |
| Process | Intel 04A (CMOS) | Tile; hub 04A tile list "Compute, Kache Kore™, iGPU (Arc E1080), HNPU" (`HUB.txt:44`) |
| Precisions | INT2, INT4, INT8, FP8, BF16, FP16, FP32 (7) | Tile; hub "INT2/4/8, FP8, BF16, FP16, FP32" |
| On-die SRAM | 32 MB scratchpad (tile-to-tile coherency) | Tile + hub |
| Frameworks | OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export | Tile (hub: "OpenVINO 5.0, ONNX, TFLite, PyTorch") |
| Power | ~6–8 W sustained; ~12–14 W turbo | Tile |
| Copilot+ | "256 TOPS = 6.4× minimum 40 TOPS requirement" | Tile |
| XeSS 5.0 frame cost | ~0.5–1.2 ms per frame (independent of GPU load) | Tile |
| XeSS model footprint | ~32–48 MB (INT2 quantized, on-die SRAM resident); elsewhere "model size stays under 64 MB, fitting entirely in tile SRAM" | Tile |
| XeSS targets | 1440p → 4K, 1080p → 4K, 720p → 1440p | Tile |
| XeSS API / engines | DirectX 12, Vulkan (XeSS 5.0 extensions); Unreal Engine 5.5+, OpenVINO | Tile |
| LLM claim | "real-time token generation for 7B–13B parameter models with full context windows" | Tile use cases |
| Gen-on-gen | "Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift"; "~35 TOPS/W vs Lunar Lake ~12 TOPS/W" (3×) | Tile |
| Partner | "Sole Intel IP" | Tile badge |
| Family availability | Core 500: "HNPU (low config)"; Core i500: "No NPU (AI disabled)"; Core Ultra 500: "HNPU 256 TOPS + LPNPU"; Xeon 500: "HNPU 256 T + LPNPU 88T"; Atom/Atom Ultra: "No HNPU" | `HUB.txt:1403,1414,1426,1437,1474,1486` |
| Catalog note | "TOPS figures scale with SKU tier and power class" | catalog `hnpu.detail[1]` |

## 4. Escalation ladder (verbatim, tile page)
- "Level 1: LPNPU — Always-on, low-power background AI. Transcription, translation, ambient listening, telemetry inference. Power budget: ~0.3–0.5 W continuous."
- "Level 2: HNPU — Primary inference engine. LLM chat, Copilot+, XeSS upscaling, local AI agents. Activated by app demand or thermal headroom. Power budget: ~6–12 W sustained."
- "Level 3: GPU XMX5 — Parallel matrix flood for large batch inference, training workloads, or collaborative tasks with CPU. Unrestricted power envelope; driven by OS scheduling."

## 5. Connections to other tiles
- **Elementalist / XeSS 5.0**: HNPU runs the upscaling network "while the Elementalist handles pixel rasterization… freeing GPU XMX5 matrix units". Also powers XeFG 3.0, Xe-MFG 2.0 ("AI engine HNPU + Xe5 XMX5") and XeLL Pro+ edge-regen ("HNPU AI border inpainting") (`HUB.txt:662-718`).
- **LPNPU**: Level-1 sibling; "344 TOPS combined".
- **Thread Director**: routes tasks HNPU⇄LPNPU; TD "AI TASK → HNPU/LPNPU (silicon offload)" (`HUB.txt:547-548`); TD "offloads to HNPU or Arc E1080 without driver round-trip".
- **AFFINITY**: Balanced "Shared HNPU + LPNPU"; Performance "Full 256 TOPS"; Unleashed "Full 344 TOPS" (`HUB.txt:1590-1621`).
- **Kache Kore**: hub "AI model inference — Model weights cached in bLLC" (`HUB.txt:493-494`); catalog: activation written by HNPU readable by Compute without leaving cache.
- **Floorplan**: catalog zone "band2-right"; Kache catalog puts HNPU in the "innermost ring".

## 6. Lineage story in V1
Gen-on-gen only against **Lunar Lake NPU 4.0** ("vs Lunar Lake NPU 4.0"). Hub mentions Copilot+. No mention of Meteor Lake NPU 3, Panther Lake NPU 5, or of Lunar Lake/Panther Lake as the Eventide parents (the hub frames Eventide as "spiritual successor to Lunar Lake's efficiency ethos and Panther Lake's performance ambition", `HUB.txt:8`).

## 7. Internal inconsistencies & errors
1. **INT2 "4× INT4" vs its own chart.** Text says INT2 gives "4× the effective throughput of INT4 at the same silicon area", but the chart gives INT2 256 vs INT4 180 = **1.42×**. A normal halving ladder would be INT2 ≈ 2× INT4.
2. **Non-uniform precision ladder.** INT4/INT8 = 1.5×, INT8/FP8 = 1.25×, FP8/BF16 = 2×, BF16 = FP16, FP16/FP32 = 4×. No single datapath model produces this. Notably FP16 = 48T in the chart but **64 TOPS (FP16)** in the spec table — direct contradiction on the same page.
3. **Copilot+ maths uses the wrong precision.** Microsoft's 40 TOPS bar is an INT8 figure. At INT8 the HNPU is 120 TOPS = **3×**, not 6.4×.
4. **Lunar Lake comparison mixes platform and NPU TOPS.** "Lunar Lake 120 TOPS" is LNL's platform total (CPU+GPU+NPU); LNL's NPU 4 is ~48 TOPS INT8 (verify by web search before any change, per coordinator rule). Against NPU 4 at INT8 the honest uplift is 120/48 = 2.5×; at headline 256 it's 5.3×.
5. **XeSS model does not fit the SRAM it says it fits.** "~32–48 MB … on-die SRAM resident" and "under 64 MB, fitting entirely in tile SRAM" vs 32 MB scratchpad. Only the 32 MB lower bound fits.
6. **"Powered by HNPU XMX5"** (hub XeSS card, `HUB.txt:674,680`) — XMX5 is the GPU's matrix unit; the HNPU page says the HNPU *frees* the XMX5 units. The hub names the wrong engine.
7. **"Driven by OS scheduling"** (Level 3) contradicts Thread Director's "OS dependency: None — fully hardware-native" (`HUB.txt:563-564`).
8. **Power budget drift:** spec table ~6–8 W sustained / 12–14 W turbo; escalation card "~6–12 W sustained".
9. **35 TOPS/W check:** 256 TOPS ÷ 6–8 W = 32–43 TOPS/W (OK at sustained, but 256 is a turbo-class figure; at 12–14 W turbo it's 18–21 TOPS/W).
10. **"Compute Tile" label on hub card** (`HUB.txt:1027`) implies HNPU sits on/in the Compute Tile, but the catalog and tile page treat it as its own 04A tile.
11. **"HPiGPU"** term (tile lede) is used for Elementalist only here and in the Display card; elsewhere it's "Arc E1080"/"Elementalist".
12. **Core 500 has "HNPU (low config)"** but no Compute Tile and fanless designs — the only sub-256 HNPU mention; no TOPS number given for it. Core i500 has "No NPU (AI disabled)" yet the Display/IPU/Thread Director all assume an NPU exists.

## 8. Derived numbers
- MACs: 256 TOPS INT2 = 128 T MAC/s. At an assumed ~2.0 GHz NPU clock that's 64 K INT2 MACs/cycle (≈ 16 K INT8-equivalent if a 4× packing held).
- 7B model at INT4 = ~3.5 GB, 13B INT4 ≈ 6.5 GB — neither fits Kache (4 GB) entirely at 13B; both fit ZAM. Token rate is bandwidth-bound: at ZAM 5–6 TB/s, 13B INT4 → ~800 tok/s ceiling; via 4 GB Kache, 7B INT4 fits.
- XeSS 4K output: 0.5–1.2 ms per frame → at 240 fps output (4.17 ms/frame) HNPU uses 12–29 % of the frame window.

## 9. Open questions a designer would ask
1. Which precision is the headline 256 TOPS, and should the ladder be rebuilt as a clean 2× ladder (INT2 → INT4 → INT8…)?
2. Is the HNPU its own tile (catalog) or part of the Compute Tile (hub label)?
3. What does "HNPU (low config)" on Core 500 mean in TOPS and in physical form?
4. How many "tiles" in the tile-array, and what is a tile's size? (V1 never says.)
5. Is XeSS 5.0 run on HNPU, on GPU XMX5, or both? (Hub and tile page disagree.)
6. Should the Copilot+ and Lunar Lake comparisons be restated at INT8 to be defensible?
7. Does the HNPU share the 32 MB scratchpad with anything (catalog says "tile-to-tile coherency")?


## Web-check addendum (Dec 15 night)
Lunar Lake's 120 TOPS is the **platform** total: NPU 48 + GPU XMX 67 + CPU ~5 (Notebookcheck: "the 48 TOPS NPU", XMX "adding another 67 TOPS", "a total of 120 TOPS platform AI compute performance": [source](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html)). §7.4 confirmed. NPU vs NPU at headline: 256/48 = 5.3×; at INT8: 120/48 = 2.5×.
