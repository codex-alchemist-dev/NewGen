# V1 Eventide: comparisons to real products (hub + tile pages)

Overnight research (not V2). This ledger covers every comparison the hub and tile pages make against a real product, checked against that product's real public specs (web-checked Dec 15, 2026).
CPU/GPU deep-dive pages are the sibling thread's scope (`research-overnight/v1-cpu-gpu-sku/`), so only hub and tile claims are listed here.

## Real reference figures used (sources)
- **RTX 5090:** "3352 AI TOPS", "21760" CUDA cores, boost "2.41" GHz, "32 GB GDDR7", 512-bit ([NVIDIA](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090.md)). FP32 ≈ 104.8 TFLOPS (derived: 21,760 × 2 × 2.41).
- **RTX PRO 6000 Blackwell:** "4000" AI TOPS ("Theoretical FP4 TOPS using sparsity"), 125 TFLOPS FP32, 96 GB GDDR7 ECC, 1,792 GB/s, 600 W ([NVIDIA](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000.md)).
- **Panther Lake Arc B390:** 12 Xe3 cores, 2.5 GHz boost, **122 TOPS INT8**, GPU tile on TSMC N3E, announced Jan 5 2026. It sits below a laptop RTX 4050 in synthetics (Steel Nomad 1,539 vs 4050 1,613 vs 5050 1,814) ([Notebookcheck](https://www.notebookcheck.net/Intel-Arc-B390-12-Xe3-Panther-Lake-iGPU-Benchmarks-and-Specs.1169503.0.html)).
- **Lunar Lake:** NPU 48 TOPS, GPU XMX 67, platform 120 ([Notebookcheck](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html)).
- **Panther Lake:** Intel 18A compute tile ([Intel](https://newsroom.intel.com/client-computing/intel-unveils-panther-lake-architecture-first-ai-pc-platform-built-on-18a)).
- **AMD X3D:** the 192 MB L3 part is the Ryzen 9 9950X3D2 (Mar 2026, per project memory, which was web-checked earlier). A single V-Cache die is 64 MB stacked + 32 MB native = 96 MB per CCD.

## Ledger

| # | V1 claim (page) | Real check | Verdict |
|---|---|---|---|
| 1 | "A single E1080 tile delivers ~5× the raster performance of the RTX 5090" (hub) | FP32 563 vs 104.8 = 5.4×. Pixel fill 800 vs ~424 GPix/s = 1.9× (DERIVED-NUMBERS §1) | Holds on shader throughput; "raster" is generous on ROPs. |
| 2 | "~20× RTX 5090 raster … ~67,830 combined AI TOPS" (hub) | **16,958 / 3,352 = 5.06×**, ×4 = 20.2× | Consistent. **New finding:** V1's E1080 TOPS are exactly 5.06× the 5090's 3,352. That means E1080 "TOPS" follow NVIDIA's convention (**FP4 with sparsity**). This is the missing precision label (DERIVED-NUMBERS §1.2). |
| 3 | "PERFORMANCE vs COMPETITION — ×4 TILE AI TOPS: RTX 5090 / PRO 6000 / Arc E1080" (hub chart) | PRO 6000 = 4,000 FP4-sparse TOPS | OK, the bars compare like with like if E1080 is FP4-sparse. The chart should say so. |
| 4 | E-series tiers "rivals RTX 5090 (E770) · RTX 5080 / 5070Ti / 5070 / 5060Ti / 5060 / 5050 tier" (hub) | E770 FP32 162 TF (1.5× 5090) but pixel fill 231 GPix/s (0.55×) | Tier names track FP32, not ROPs. They're internally consistent; flag the basis. |
| 5 | D390 "RTX 5060M-class raster at 22W peak", "RTX 5060M equivalent" (hub) | D390 FP32 17.2 TF (derived). B390 (12 Xe3, 2.5 GHz) already sits just under a 4050 laptop | Plausible as a gen-on-gen jump (14 cores × 256 lanes, 06E). |
| 6 | D390 "PPW vs B390 +58%" (hub) | No real D390 to test. B390 is real and named correctly as Panther Lake's iGPU | Naming correct. Number is an internal claim. |
| 7 | D390 vs Panther Lake iGPU "AI TOPS (always-on) +280%" (hub Druid gen-on-gen) | D390 553 (INT4) vs B390 122 (INT8). 553/122 = **4.53× (+353%)**. At INT8, D390 ≈ 277 → **+127%** | **Mismatch.** +280% matches neither like-for-like reading. 4.8× would be 585 TOPS. Pick a precision and recompute. |
| 8 | HNPU "vs Lunar Lake 120 TOPS: +112% uplift" (HNPU tile) | 120 is LNL's **platform** total; NPU 4 = 48 | Compares NPU to platform (dossier 01 §7.4, now web-confirmed). NPU-to-NPU = 5.3× (headline) or 2.5× (INT8). |
| 9 | HNPU "~35 TOPS/W vs Lunar Lake ~12 TOPS/W" (HNPU tile) | LNL NPU power isn't published as a single figure | Unverified; leave as an internal claim. |
| 10 | Copilot+ "256 TOPS = 6.4× minimum 40 TOPS" (HNPU tile) | Microsoft's 40 TOPS bar is INT8 NPU TOPS | Precision mismatch (dossier 01). At INT8 it's 3×. |
| 11 | "Kache Kore … 40× AMD V-Cache size", "x3D tops out at 192 MB" (hub) | 4,096/96 = 42.7× (per CCD), 4,096/192 = 21× | Both true on their own baselines; the two sentences mix baselines. |
| 12 | MFX "up to 35% lower power than Panther Lake's previous-gen QuickSync" (MFX tile, hub) | Panther Lake (2026) is real and has QuickSync media | Naming OK; number is internal. |
| 13 | "Spiritual successor to Lunar Lake's efficiency ethos and Panther Lake's performance ambition" (hub) | Both real, in the right roles | OK |
| 14 | Darkmont: "Panther Lake's 14A node" (CPU page, cross-listed) | Panther Lake = 18A | Wrong (real world). |
| 15 | IPU "Intel 14A-E (Lunar Lake / Meteor Lake era)" (IPU tile) | LNL compute is TSMC N3B; MTL compute is Intel 4. Neither is 14A | Wrong (real world, dossier 05). |
| 16 | GNA "since Ice Lake (GNA 1.0) through Arrow Lake (GNA 3.5)" (GNA tile) | GNA 1.0 Ice Lake ✓ (TechInsights). Wikipedia's Meteor Lake article doesn't mention GNA; GNA 3.5 not confirmed in sources fetched | Partly backed; the 3.5 step is still unverified. |
| 17 | ZAM "exceeds discrete GDDR7 by roughly 3×" (ZAM tile) | 5–6 TB/s vs 5090's 1.79 TB/s = 2.8–3.4× | OK for the total. (Not per controller; dossier 10 §6.9.) |
| 18 | ZAM "−75% power vs GDDR7", "latency ~40% higher than GDDR7" (ZAM tile) | Real ZAM (Intel + SAIMEMORY) is pitched as "half the power" vs **HBM** (Tom's Hardware headline) | Same direction as the real program; V1's figure is stronger and benchmarked against GDDR7, not HBM. |
| 19 | Kache "~8 ns … comparable to dedicated GDDR7" (ZAM tile) | GDDR7 load-to-use latency is hundreds of ns at the GPU | Undersells Kache (dossier 10 §6.8). |
| 20 | "ZAM … unlike HBM used in data-centre GPUs" (ZAM tile) | Real ZAM targets the data-centre HBM market directly | V1 positions it as a client part, which is fine for fiction, but the real program's framing is the opposite. A V2 can lean into "HBM-class memory, now in a laptop". |
| 21 | FOveros 2.0 "0.08 pJ/bit (vs ~2.5 pJ/bit electrical)", "×31 Signal efficiency vs copper" (hub) | 2.5 / 0.08 = 31.25, so the ×31 is arithmetically right. But the real electrical baseline is better: UCIe die-to-die links run "anywhere from 0.5 to 0.25 pJ/bit" with "sub-2-nanoseconds" latency ([Tom's Hardware](https://www.tomshardware.com/news/new-ucie-chiplet-standard-supported-by-intel-amd-and-arm)) | **Baseline is pessimistic.** Against UCIe, 0.08 pJ/bit is a 3–6× gain, not 31×. (V2 context: the fabric now uses ~10 fJ/bit, which would be 25–50× better than UCIe.) |

## Takeaways (no decisions)
1. The single most useful find: **E1080 TOPS = 5.06 × RTX 5090's FP4-sparse TOPS.** V1's AI numbers for Elementalist are therefore FP4-sparse. HNPU and LPNPU are INT2/INT4-headline, and Copilot+ is INT8. A V2 table that labels precision per number fixes several "inconsistencies" at once.
2. Real-world naming in V1 comparisons is mostly right (B390, Panther Lake, Lunar Lake, PRO 6000, 9950X3D2). Wrong ones: Panther Lake "14A" and IPU "LNL/MTL 14A-E era".
3. The only arithmetic miss in hub comparisons is D390's "+280% AI TOPS" vs B390.
