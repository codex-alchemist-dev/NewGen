# V1 statements about the real world that sources contradict

Per the project rule ("Never overrule V1 on a real-world fact without a web search"), every item below was web-checked on Dec 15 2026. None has been changed. These are for Francis to rule on; V1 may intend some as in-universe facts.

| # | V1 says (where) | Real world | Source |
|---|---|---|---|
| R1 | Panther Lake is on "Intel 14A" ("Darkmont on 14A", "Panther Lake's 14A node", every PTL comparison on all 5 CPU pages) | Panther Lake compute tile is **Intel 18A** | [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-takes-the-wraps-off-panther-lake-first-18a-client-processor-brings-the-best-of-lunar-lake-and-arrow-lake-together-in-one-package), [wccftech](https://wccftech.com/intel-panther-lake-deep-dive-18a-compute-tile-cougar-cove-p-cores-darkmont-e-cores/) |
| R2 | PTL Darkmont L2 "1 MB / 4-core" (Darkmont comparison table) | **4 MB per 4-core E-cluster**; LP-E L2 doubled to 4 MB | wccftech PTL deep dive |
| R3 | PTL E-core "L1 None", "L3 None" (Darkmont table) | every core has L1; PTL has an 18 MB L3 shared by P- and E-cores | wccftech PTL deep dive |
| R4 | "+67% peak clock vs PTL P-core" with UHP turbo 6.0 GHz (implies PTL ≈ 3.6 GHz) | PTL top P-core turbo **5.1 GHz** (Core Ultra X9 388H) → +18% | [wccftech 5.1 GHz](https://wccftech.com/intel-panther-lake-core-ultra-series-3-cpu-final-clocks-skus-leak-maxes-out-at-5-1-ghz/amp/) |
| R5 | Lion/Cougar Cove "narrower … decode" (Solar Eclipse) | Cougar Cove is **8-wide** decode (same as Solar Eclipse) | wccftech PTL deep dive |
| R6 | DP "ROB depth increase +2.4×" vs Cougar Cove, with DP at 720 | Lion Cove ROB is **576**; 720/576 = 1.25× | [Chips and Cheese](https://chipsandcheese.com/2024/06/03/intels-lion-cove-architecture-preview) |
| R7 | "No Intel core since the late Alder Lake era has pushed the frequency boundary" | Raptor Lake Refresh i9-14900KS reached 6.2 GHz (2024). Depends how "late Alder Lake era" is read | Intel spec: i9-14900KS "up to 6.20 GHz", launched Mar 2024 ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/237504/specifications.html), [AnandTech](https://www.anandtech.com/show/21298/intel-announces-core-i9-14900ks-raptor-lake-r-hits-up-to-6-2-ghz)). Verified Dec 15 |
| R8 | Lunar Lake "performance tile remaining powered off entirely" (Lunar Eclipse) | Lunar Lake's 4 P + 4 LP-E cores share one compute tile; there is no separate P-core tile | [AnandTech Lunar Lake](https://at-web1.www.anandtech.com/show/21425/intel-lunar-lake-architecture-deep-dive-lion-cove-xe2-and-npu4/2) |
| R9 | Xe2 core = 256 shaders ("vs 256 in Xe2/Xe4E", Elementalist) | Xe2 Xe-core = **128** lanes (8 XVE × SIMD16). Also found by the V2 Elementalist thread | AnandTech Lunar Lake Xe2 |
| R10 | "BVH4 … instead of the industry-standard two" (Elementalist) | Intel Xe2 RTU is 6-wide; AMD RDNA BVH4/BVH8; binary is not the standard. Also caught by the V2 thread | memory `elementalist-v2.md` |
| R11 | Druid/RTU4: "hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup"; "Previous LP iGPUs relied on shader-based (software) ray tracing" | Meteor Lake Xe-LPG, Lunar Lake Xe2 and Panther Lake Xe3 iGPUs all have hardware RTUs (B390 included) | general knowledge; Intel CES 2026 deck lists Xe3 RT |
| R12 | 2DKR blitter "powered every PC from the IBM PC/AT onward" | The IBM PC/AT had no blitter; PC hardware blitters came with IBM 8514/A (1987) and later Windows accelerators | Verified Dec 15: earliest PC-compatible blitter listed is the Mindset (1984, custom VLSI); IBM's first was the 8514/A (April 1987, "includes bit block transfer hardware"). No PC/AT blitter ([Wikipedia: Blitter](https://en.wikipedia.org/wiki/Blitter), [OS/2 Museum: 8514/A](https://www.os2museum.com/wp/the-8514a-graphics-accelerator/)) |
| R13 | ZAM = "Zettascale Attached Memory" (overview) | Intel's real ZAM is **Z-Angle Memory**, an HBM-class stacked DRAM with SoftBank's Saimemory, market ~2029. The Elementalist page already uses the real name | [Tom's Hardware ZAM](https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-is-co-developing-new-z-angle-memory-to-compete-with-hbm-used-in-ai-data-centers-vertically-stacked-memory-touts-2-to-3x-more-capacity-greater-bandwidth-and-half-the-power-consumption), [TechPowerUp](https://www.techpowerup.com/345929/intel-and-softbank-subsidiary-saimemory-partner-on-next-gen-z-angle-memory) |
| R14 | V8 firing order "1-4-6-3-8-5-7-2", "the same offset cylinder ignition sequence that makes a Ford Mustang V8 sound … the way it does" | Ford Coyote 5.0: 1-5-4-8-6-3-7-2; classic 5.0 HO: 1-3-7-2-6-5-4-8. V1's order matches neither | [rerev Ford 5.0L firing orders](https://rerev.com/firing-orders/ford/5-0l/), [aa1car](https://www.aa1car.com/library/ford_firing_orders.htm) (Coyote/Road Runner 1-5-4-8-6-3-7-2 confirmed on rerev; the 5.0 HO order is general knowledge) |
| R15 | "RTX 5060M", "RTX 5050M" | NVIDIA names them "GeForce RTX 5060 Laptop GPU" / "RTX 5050 Laptop GPU" | Verified Dec 15: NVIDIA's own pages say "GeForce RTX 5060 Laptops" / "RTX 5060 Laptop GPU" ([NVIDIA](https://www.nvidia.com/en-gb/geforce/news/rtx-5060-laptops-available-now)). The "M" suffix is a community shorthand |
| R16 | RX 9070 XT "~2.2× below RTX 5090" (derived) | typical 4K raster gap is ~1.6–1.8×; V1 labels it "derived" | Still unsourced after 3 searches (Dec 15): Tom's Hardware puts the 9070 XT within 0–4% of the RTX 5070 Ti at 4K raster; no single review found with a direct 5090 ratio. Leave as an estimate |
| R17 | SKU Druid section: "DirectX Support: DirectX 12 Ultimate (FL 12_1)" (generate-eventide-skus.js L269); Elementalist section says "(FL 12_2)" | DirectX 12 Ultimate is the **feature level 12_2** set (DXR 1.1, mesh shaders, VRS tier 2, sampler feedback); FL 12_1 hardware isn't DX12 Ultimate | [Microsoft DirectX blog: FL 12_2](https://devblogs.microsoft.com/directx/new-in-directx-feature-level-12_2/), [D3D12 FL 12_2 spec](https://microsoft.github.io/DirectX-Specs/d3d/D3D12_FeatureLevel12_2.html). Verified Dec 15 |
| R18 | Tile/HNPU: "Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift" | 120 TOPS is Lunar Lake's platform total (NPU 48 + GPU 67 + CPU ~5); the NPU alone is 48 TOPS | [Notebookcheck](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html). Verified Dec 15 |
| R19 | Darkmont comparison table: PTL E-core max turbo "2.8 GHz" | Core Ultra X9 388H: Darkmont E-core up to **4.0 GHz**, LP-E up to 3.7 GHz | [Notebookcheck X9 388H](https://www.notebookcheck.net/Intel-Core-Ultra-X9-388H-Processor-Benchmarks-and-Specs.1148259.0.html). Verified Dec 15 |

Confirmed correct (for reference): Cougar Cove = PTL P-core; Darkmont = PTL E-core and LP-E; Arc B390 = PTL iGPU (12 Xe3 cores); RTX 5090 32 GB GDDR7 ~1.8 TB/s ~105 TFLOPS on 4N; RX 9070 XT 16 GB GDDR6 on N4; Snapdragon X2 Elite Extreme NPU 80 TOPS; Adreno X2-90 228 GB/s on 3 nm; Strix Point XDNA2 ~50 TOPS; Strix Halo 40 CUs; AMD 3D V-Cache 64/96 MB, and 192 MB exists (9950X3D2, per coordinator-mistakes note); Lion Cove removed SMT on client.

## R20: Panther Lake LP-E cache (Darkmont page comparison column)

V1 (`CPU_Darkmont.txt` L185–L191) lists PTL LP-E with "L1 cache: None" and "L2 cache: 1 MB / 4-core". Real: PTL's LP-E cluster L2 is 4 MB ("The L2 cache for the LP-E cores is also doubled now to 4 MB"); E-cores have their own L1 (Darkmont per-cluster listing "4 MB L2 + 96 KB L1"); P-cores have 3 MB L2 each; L3 is 18 MB; the SoC tile has an 8 MB memory-side cache. Source: [Wccftech PTL deep dive](https://wccftech.com/intel-panther-lake-deep-dive-18a-compute-tile-cougar-cove-p-cores-darkmont-e-cores/). Note: the same column's "Max turbo 2.8 GHz" is R19.

## R21: "sub-0.5nm gate lengths" (Solar Eclipse, 04A), which holds up

V1 (`CPU_SolarEclipse.txt` L38) says "near-zero quantum tunneling at sub-0.5nm gate lengths". A 0.34 nm gate length has been demonstrated. Tsinghua's vertical MoS2 sidewall transistor used the edge of a single graphene layer as the gate (Wu et al., *Nature* 603, 259 (2022), [nature.com](https://www.nature.com/articles/s41586-021-04323-3); [IEEE Spectrum](https://spectrum.ieee.org/smallest-transistor-one-carbon-atom)). That matches the 2D-channel route the V2 04A work later picked (2D CFET, MoS2/WSe2). The "near-zero tunneling" half is the speculative part; it is noted here, not ruled on.

## R22: Sunset Cove "reintroduction of Hyper-Threading", which real Intel now matches

V1 (`CPU_SunsetCove.txt` L35–L37): "the reintroduction of Hyper-Threading to the P-core class. Intel removed SMT from its Performance cores starting with Lion Cove in Lunar Lake…". Real: Lion Cove client parts (Lunar Lake, Arrow Lake) dropped HT, while Xeon 6 P-cores kept it, so the "removed" line is true for client only. In July 2025 Intel's CEO said SMT would return, and Intel has since confirmed HT returns with Coral Rapids Xeon in 2028 ([TechPowerUp, Jul 2025](https://www.techpowerup.com/339266/intel-ceo-confirms-smt-to-return-to-future-cpus); [HotHardware](https://hothardware.com/news/intel-confirms-coral-rapids-hyperthreading)). Reports also have client Hammer Lake bringing it back ([Notebookcheck](https://notebookcheck.net/Intel-Hammer-Lake-brings-Hyper-Threading-back-to-LGA1954.1472899.0.html)). Sunset Cove's P-SMT lines up with where real Intel is going.

## R23: CPU frequency record and the largest E-core Xeon (for V8 and SPE context)

- Frequency record: 9,206 MHz on an i9-14900KF (one P-core, liquid helium, wytiwx, 18 May 2026; [digitec](https://www.digitec.ch/en/page/9206-mhz-new-world-record-in-overclocking-with-liquid-helium-42658)). It superseded 9.12 GHz (Dec 2024) and 9.13 GHz. V1's V8 bins (8.6–10 GHz) span 0.93–1.09× of it.
- Intel® Xeon® 6990E+ (Clearwater Forest): 288 cores, 2.8 GHz all-core, 450 W, Intel 18A ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/246074/intel-xeon-6990e-processor-576m-cache-2-20-ghz/specifications.html)). That is real precedent for V1's 288 SPE.

## R24: Xe2 L1 and XMX2 throughput (for Elementalist L1 and XMX5 context)

- L1/SLM per Xe core: Alchemist 192 KB, Battlemage Xe2 256 KB ([Chips and Cheese](https://chipsandcheese.com/p/intels-battlemage-architecture)). V1 says Xe5 was "bumped from 128 KB" to 192 KB (GD-10).
- B580: 20 Xe cores, 160 XMX engines, 4,096 INT8 ops/clk per core (= 512 per XMX), 233 INT8 TOPS at 2.85 GHz ([Tom's Hardware](https://tomshardware.com/pc-components/gpus/intel-announces-the-arc-b580-and-arc-b570-gpus)). V1's own multipliers rebuild 9.22 vs 9.635 TOPS/XMX5 (SW-2).

## R25: Panther Lake Arc B390 (for the Druid +58% PPW baseline)

- 12 Xe3 cores, 1,536 shaders, 2.50 GHz, 7.68 TFLOPS FP32, XMX up to ~120 TOPS ([cpu-monkey](https://www.cpu-monkey.com/en/igpu-intel_arc_b390); 12 Xe3 cores also in [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-doubles-down-on-gaming-with-panther-lake-claims-76-percent-faster-gaming-performance-new-x-series-chips-deliver-up-to-12-xe3-cores)). D390 is 2.24× its FP32 at the lineup clock (`gpu/10-druid-ppw.md`).

## R26: Lion Cove cache hierarchy (for UHP/DP/UHE cache context)

- L0 data 48 KB (4 cycles), new L1 192 KB (9 cycles), L2 up to 3 MB per core (17 cycles) ([Chips and Cheese](https://chipsandcheese.com/2024/06/03/intels-lion-cove-architecture-preview)). V1 UHP 96/256 KB/4 MB, DP 128/256 KB/6 MB, UHE 48/128 KB/3 MB (`cpu/11-cache-vs-real.md`).

## R27: phone display power (for battery-hours context)

- Galaxy S III 4.8″ Super AMOLED: 300–600 mW at 50% brightness depending on content, 1,124 mW full white at max ([Carroll & Heiser](https://trustworthy.systems/publications/nicta_full_text/7044.pdf)). Dark mode saves only 3–9% at typical 30–50% brightness, 39–47% at 100% ([Purdue 2021](https://www.purdue.edu/newsroom/releases/2021/Q3/dark-mode-may-not-save-your-phones-battery-life-as-much-as-you-think,-but-there-are-a-few-silver-linings.html)). Used for the 0.3–1.5 W panel range in `power/battery-hours.md`.

## R28: Arc B580 per-core resources (for Xe5 balance)

- 20 Xe cores, 2,560 shaders, 160 TMUs, 80 ROPs, 20 RT units ([TechSpot](https://www.techspot.com/specs/gpu/302088-intel-arc-b580.html)); 8 XVEs, 256 KB L1 per Xe core, 18 MB L2 ([TechPowerUp](https://techpowerup.com/review/intel-arc-b580-battlemage-unboxing-preview/2.html)). Per 128 lanes: 8 TMU, 4 ROP vs V1 Xe5 1 TMU, 0.36 ROP (`gpu/11-xe5-core-vs-real.md`).

## R29: RTX 5060 Laptop (for the Druid "RTX 5060M equivalent" tier)

- 3,328 CUDA cores, boost 952–1,455 MHz, TGP 45–100 W, 9.684 TFLOPS FP32, 572 AI TOPS ([Notebookcheck](https://www.notebookcheck.net/Nvidia-GeForce-RTX-5060-Laptop-Benchmarks-and-Specs.934941.0.html)). D390 = 1.78× FP32, 0.97× AI (`gpu/13-druid-core-vs-real.md`). **Corrected by R37:** NVIDIA lists boost 1,455–2,497 MHz, so FP32 is 9.7–16.6 TFLOPS and D390 is 1.04–1.78×.

## R30: Skymont vs Raptor Cove (for the Lunar Eclipse "first" claim)

- Intel claimed Skymont has ~2% higher IPC than Raptor Cove (int and FP, ±10%), at 0.6× power for the same performance ([Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-unwraps-lunar-lake-architecture-up-to-68-ipc-gain-for-e-cores-16-ipc-gain-for-p-cores/3)).

## R31: Intel Xe-HPC native FP64 (for "first native-FP64 … ever shipped")

- Data Center GPU Max: "dual-issued double precision pipes deliver FP64 vector compute at 1x rate as compared to FP32"; FP64 256 ops/clk per Xe-core ([Intel](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-data-center-gpu-max-series-overview.html)).

## R32: AV2 status (for "industry's first shipping AV2 hardware encoder")

- AV2 v1.0 specification released 31 May 2026; no hardware encoder shipping; GPUs with AV2 "will likely be a while" ([Phoronix](https://phoronix.com/news/av2-1.0-specification-released)).

## R33: largest open LLMs (for the memory-ladder fits)

- Kimi K3: 2.8 T parameters, 16 of 896 experts per token, MXFP4 weights, released ~July 16–17 2026 ([Tom's Hardware](https://tomshardware.com/tech-industry/artificial-intelligence/moonshot-releases-2-8-trillion-parameter-kimi-k3)). Kimi K2: 1 T parameters, July 2025 ([HPCwire](https://www.hpcwire.com/2025/07/16/chinas-moonshot-ai-releases-trillion-parameter-model-kimi-k2/)). X9's 2 TB ZAM holds K3 at FP4 (`skus/memory-vs-llm.md`).

## R34: real chassis power classes (for power/tdp-vs-chassis.md)

- Core Ultra 9 275HX: base 55 W, Max Turbo 160 W, Min Assured 45 W, 105 °C ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/242293/intel-core-ultra-9-processor-275hx-36m-cache-up-to-5-40-ghz/specifications.html)).
- Core Ultra 7 258V: base 17 W, Max Turbo 37 W, Min Assured 8 W ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/240957/specifications.html)).
- Core Ultra X9 388H: min 15 W, base 25 W, PL2 80 W ([Notebookcheck](https://www.notebookcheck.net/Intel-Core-Ultra-X9-388H-Processor-Benchmarks-and-Specs.1148259.0.html)).
- MSI Titan 18 HX AI: ~261 W combined CPU+GPU sustained, 400 W adapter ([Notebookcheck](https://www.notebookcheck.net/MSI-Titan-18-HX-AI-A2XWJG-Review-No-holds-barred-Core-Ultra-9-285HX-and-175-W-RTX-5090-Laptop-performance.1010632.0.html)).
- Phones: ~6 W sustained skin limit (forum-sourced, [wccftech](https://wccftech.com/new-results-show-smartphone-thermal-capabilities-have-hit-a-wall-in-cooling-chipsets/amp/)); Snapdragon 8 Elite Gen 5 ~19 W CPU MT, ~12 W GPU ([Notebookcheck](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html)).

## R35: 2027–2028 roadmaps (for skus/launch-landscape-2028.md)

- Intel 14A: risk production 2027, HVM 2028 ([TechPowerUp](https://www.techpowerup.com/351048/intel-14a-node-goes-into-risk-production-in-2h-2027-volume-production-in-2028)).
- Nova Lake late 2026/2027 on 18A, bLLC SKUs ([Wikipedia](https://en.wikipedia.org/wiki/Nova_Lake_(microprocessor))). Razer Lake 2027, Titan Lake 2028 with first Unified Core, Hammer Lake brings SMT back (MLID leak via [Notebookcheck](https://www.notebookcheck.net/Detailed-Intel-desktop-and-laptop-CPU-roadmap-reveals-resurrection-of-dead-feature-with-2nd-gen-Unified-Cores.1303066.0.html)).
- AMD Zen 7 "Florence" 2028, no specs disclosed ([Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/amd-reveals-cpu-architecture-roadmap-through-2028-following-zen-6-venice-launch-zen-7-florence-to-debut-in-2028-alongside-diversified-product-family-confirms-zen-8-ravenna-in-development)).
- Apple M7 Pro/Max late 2027, M7 Ultra 2028 (Bloomberg via [TNW](https://thenextweb.com/news/apple-m7-chips-skips-m6)).
- Nvidia Rubin Ultra 2027 (1 TB HBM4E); Feynman 2028 with logic stacking, custom HBM and first CPO NVLink ([Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-updates-data-center-roadmap-with-rosa-cpu-and-stacked-feynman-gpus-optical-nvlink-groq-lpus-with-nvfp4-and-nvlink-also-on-deck)).

## R36: CPU benchmark anchors (for cpu/12-st-mt-vs-real.md)

- Cinebench 2024 / Geekbench 6.7: 388H 129.8 / 1,172, 3,020 / 17,694; M5 199 / 962–1,172, 4,195 / 16,995–18,054; M5 Pro 201 / 2,347, 4,295 / 28,436; X2 Elite Extreme 151 / 1,761, 3,826 / 23,204; 275HX MT 1,931 (CB24) / 19,270 (GB6.4); 9955HX MT 2,026 / 19,725 ([Notebookcheck X2 Elite Extreme analysis](https://www.notebookcheck.net/Qualcomm-Snapdragon-X2-Elite-Extreme-Analysis-Benchmarks-Efficiency-Serious-rival-for-Apple-and-a-problem-for-AMD-Intel.1266974.0.html)).
- Threadripper PRO 9995WX: 173,452 Cinebench R23 stock ([wccftech](https://wccftech.com/amd-ryzen-threadripper-pro-9995wx-96-core-9965wx-24-core-cpus-benchmarked-flagship-scores-a-whopping-173452-points-in-cinbench/)); 186,800 at 5 GHz OC, ~947 W ([Igor'sLAB](https://www.igorslab.de/en/amd-threadripper-pro-9995wx-5-ghz-allcore-186-000-points-and-947-watts-for-breakfast/)).
- Nova Lake leak: 52 cores (16P/32E/4LP), Coyote Cove ~+15% IPC over Lion Cove, bLLC 144 MB (288 MB dual) ([Notebookcheck](https://www.notebookcheck.net/Exorbitant-Intel-Nova-Lake-price-and-monstrous-specs-leak-with-52-cores-288-MB-bLLC-and-15-IPC-uplift-for-P-cores.1190609.0.html)); Zen 6 to clock higher than Nova Lake, Nova Lake to win IPC uplift (HXL leak, [Notebookcheck](https://www.notebookcheck.net/Zen-6-is-done-Intel-s-return-to-top-with-Nova-Lake-looks-possible-with-more-IPC-uplift-vs-Zen-6.1266976.0.html)).

## R37: RTX 50 Laptop lineup (for gpu/14-sku-gpu-vs-rtx50-laptop.md)

- NVIDIA laptop compare page ([nvidia.com](https://www.nvidia.com/en-gb/geforce/laptops/compare.md)): 5090L 10,496 cores, 1,597–2,160 MHz, 1,824 TOPS, 95–150 W; 5080L 7,680, 1,500–2,287, 1,334, 80–150 W; 5070 Ti L 5,888, 1,447–2,220, 992, 60–115 W; 5070L 4,608, 1,425–2,347, 798, 50–100 W; 5060L 3,328, 1,455–2,497, 572, 45–100 W; 5050L 2,560, 1,500–2,662, 440, 35–100 W.

## R38: media, camera, display (for media/media-display-vs-real.md)

- Snapdragon 8 Elite Extreme Gen 6 (Sep 22 2026): ISP 320 MP capture, 108 MP zero shutter lag, 8Kp60 "a first for smartphones", 4Kp240 ([PetaPixel](https://petapixel.com/2026/09/22/snapdragon-8-elite-extreme-gen-6-finally-brings-8kp60-video-to-smartphones/)). Snapdragon 8 Elite Gen 5: triple 20-bit ISPs, first mobile APV ([Qualcomm](https://www.qualcomm.com/smartphones/products/8-series/snapdragon-8-elite-gen-5)).
- Apple M5 Max / M5 Ultra (Mac Studio, Aug 2026): Max 2 enc / 1 dec / 2 ProRes / 1 AV1 dec, 128 GB; Ultra 4 / 2 / 4 / 1, **up to 512 GB**, 33 × 8K ProRes 422 30p streams, 8 × 6K60 displays; TB5 ([Newsshooter](https://www.newsshooter.com/2026/08/25/apple-mac-studio-with-m5-max-m5-ultra/)).
- RTX 5090: 3 × 9th-gen NVENC, 2 × 6th-gen NVDEC, AV1; display 4K480 / 8K165 with DSC ([NVIDIA](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090.html)).

## R39: wireless timeline (for skus/connectivity-vs-real.md)

- Wi-Fi 8: standard 1H 2028, certification scheduled Jan 2028 ([Wi-Fi NOW](https://wifinowglobal.com/news-blog/wi-fi-8-standard-on-track-for-completion-in-1h2028-with-certification-scheduled-for-january-2028/)); Broadcom first Wi-Fi 8 chips ([heise](https://heise.de/-10777473)); Qualcomm FastConnect 8800, Wi-Fi 8 4×4 11.6 Gbps, "Bluetooth 7.0" HDT, UWB 802.15.4ab, consumer products by end 2026 ([PurePC](https://www.purepc.pl/qualcomm-fastconnect-8800-mobilny-chip-wi-fi-8-bluetooth-7-uwb-802-15-4ab)).
- Bluetooth Core 6.2 Nov 2025 ([TechPowerUp](https://www.techpowerup.com/342634/the-bluetooth-sig-releases-bluetooth-core-6-2-specifications)); Core 6.3 6 May 2026 ([Bluetooth SIG](https://www.bluetooth.com/de/blog/just-released-bluetooth-core-6-3/)).
- 6G: Release 21 final ASN.1 freeze March 2029 ([Qualcomm](https://www.qualcomm.com/news/onq/2026/06/6g-standardization-release-21-milestones)).

## R40: storage timeline (for skus/storage-io-per-sku.md)

- UFS 5.0: JEDEC up to 10.8 GB/s ([TechPowerUp](https://www.techpowerup.com/341645/jedec-ufs-5-0-standard-to-deliver-sequential-performance-up-to-10-8-gb-s)); Samsung first UFS 5.0 10.8 / 9.5 GB/s, Jun 2026 ([TrendForce](https://www.trendforce.com/news/2026/06/24/news-samsung-unveils-ufs-5-0-storage-claims-industrys-fastest-with-10-8gbs-speeds/)).
- PCIe 6.0 SSD: Micron 9650 28 GB/s, first, datacenter ([PC Gamer](https://www.pcgamer.com/hardware/ssds/almost-a-full-year-after-announcing-it-micron-finally-launches-the-worlds-first-pcie-6-0-ssd-with-up-to-28-gb-s-sequential-read-speeds)); Silicon Motion client Gen6 SSDs late 2027 ([Igor'sLAB](https://www.igorslab.de/en/silicon-motion-pcie-6-0-client-ssds-late-2027-nvidia/)).
