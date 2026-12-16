# Eventide in one page (as V1 describes it)

*Faithful summary of the V1 site on `main` @ e240fba. Numbers are V1's; conflicts are marked ⚠ with the dossier that explains them. No V2 decisions are mixed in.*

**What it is.** Intel® Core™ "Generation Eventide" (2028): "the most architecturally ambitious APU Intel has ever built", a "spiritual successor to Lunar Lake's efficiency ethos and Panther Lake's performance ambition". A **tile mosaic** on three Intel nodes joined by a photonic interconnect, sold as a "unique one-off generation — not a platform" from $85 phones to a $9,480 Core™ Xeon® 9. Co-built with NewGen members: Lightmatter (photonics), Sony (BionzXR, IPU), Bang & Olufsen (Klangkerne), OPPO/BBK (Killer S1), Ford (V8 HyperBOOST), Microsoft (Pluton).

**Core idea (Francis):** *scalability through cores* — a hardware Thread Director so good that scheduling more, and more kinds of, cores is never the problem.

## The silicon
| Layer | V1 content |
|---|---|
| **Nodes** | **04A** (0.4nm-class GAA, GaNSi): Compute, Kache Kore, Elementalist E1080, HNPU, SoRT, Thread Director ⚠(hub says TD is 14A-E). **06E** (efficiency-first, 0.6nm-class): LP Island, Druid, BionzXR, LPNPU. **14A-E** (mature, >98 % yield): MFX, IPU, 2DKR, I/O, PSM, Display, GNA, Klangkerne base, Killer S1, memory controller. |
| **FOveros 2.0** (FiberOptic-VEROS, Intel × Lightmatter) | Silicon-photonic tile-to-tile links: 448 Tbps aggregate, 0.08 pJ/bit (×31 vs copper), −70 % latency, PAM-8 @1310 nm, copper for control; 4× E1080 as one GPU (3.2 TB/s bisection, <2 ns); dark links leak nothing. |
| **CPU (5 classes)** | Compute Tile (04A, up to 4): **Solar Eclipse** UHP (6.0 GHz, V8 HyperBOOST 10 GHz, no SMT) · **Sunset Cove** DP (5.2 GHz, P-SMT) · **Venusmont** SPE (9 per UHP footprint, 288+ on X500). LP Island (06E): **Lunar Eclipse** UHE (4.8 GHz, ≥ PTL P-core) · **Darkmont** LPE (PTL E-core rebin, 0.18 W/core). X9: 32+24+288+16+16 = 376 cores ⚠(TD page says 372). |
| **Thread Director** | Dedicated scheduler silicon, <100 ns decisions, 5 classes + MESH/BVH dispatch class, LPNPU + GNA co-pilots, tile sleep/wake, GPU/NPU escalation, V8 sequencing, AFFINITY enforcement, XeAPO per-title GPU tuning. |
| **Kache Kore™** | 4 GB bLLC/L4 at the package centre, shared by CPU/GPU/NPU, ~8 ns, "How Intel Beats x3D" (40× V-Cache) ⚠(skus.json scales it 0.5–4 GB). |
| **Memory** | ZAM ("Z-Angle Memory" ⚠ hub: "Zettascale Attached") on the FOveros substrate, 2 controllers × 2–3 TB/s = 5–6 TB/s, up to 1 TB; + DDR6-9600/LPDDR6X-10400 up to 1 TB; 2 TB unified, inline ECC, fully coherent, DirectStorage 2.0 4-tier (NVMe→DDR6→ZAM→Kache) ⚠(X9 data: 2 TB ZAM + 1 TB DDR6; Core i500 has no ZAM). Phones: LPDDR6X. |
| **GPU (3 archs)** | **Elementalist Xe5** (04A, Arc E-series; E1080 = 220 Xe5-cores, ~5× RTX 5090 raster per tile, ×4 = "20× RTX 5090", ~67,830 TOPS) · **Druid Xe4E** (06E, always-on, D390 ≈ RTX 5060M at 22 W) · **2D Kanvas Renderer** (14A-E, zero-shader blitter, <1 W). XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+. |
| **AI** | HNPU 256 TOPS (04A, INT2, 32 MB SRAM) + LPNPU 88 TOPS (<1.4 W, always-on) = 344 TOPS; GNA 5.0 (45 mW) for always-on audio. |
| **Media & imaging** | BionzXR (Intel × Sony, 06E, up to 8 cores): world-first AV2 encode, ProRes 8K120, VRV1/VRV2 VR codecs. MFX (14A-E): low-power decode, −35 % vs PTL. IPU 8.2 (14A-E): 201 MP, Sony α tethering. |
| **Audio** | Klangkerne™ (Intel × B&O): 18 mm² 14A-E base (DSP, Tiefton modal bank, Hallraum output, analog out, no external codec) + 7.2 mm² 04A SoRT sound-ray-tracing die hybrid-bonded on top; 412 mW peak, 0.0 % frame cost; Sonica™ runtime, Sonoral™ implementation, AcoustX open API. |
| **Display** | Unified Display Engine (14A-E): any GPU → any of 6 displays, no MUX; iDP 1.0 (eDP-derived over PCIe 6.0 ×16×3) 16K@1200 Hz, 96-bit RGB+MCY for Sony XCD-LED; DP 2.1b, eDP 1.6, HDMI 2.2. |
| **I/O & wireless** | I/O tile: TB6 160/240 Gbps ×4, PCIe 6.0, NVMe 3.0 ~24 GB/s, USB4 Gen 5, 2.5GbE, Need Technologies QoS. Killer SignalBoost S1 (Intel × OPPO): Wi-Fi 7 quad-band per chip (×2 = 8 bands, 11.5 Gbps), BT 6.2, 5G Sub-6 + mmWave, SONAR Wi-Fi presence radar. |
| **Security** | PSM: EGP (in-house root of trust for NewGen's OS) + Pluton 2.1, CSME 2.0/AMT, vPro, TDT AI threat detection, platform PUNIT. |

## Power: AFFINITY™
One chip, many identities: **0.5 W → 2,000 W** ("4,000×"). Three contexts — Battery 0.5–45 W, Adapter 15–175 W, Dock up to 2,000 W (cooling + power-delivery dock, liquid-assisted). Profiles: Supersaver (0.5–5 W, LPE only, 0 Hz display, tickless OS) · Efficiency/"Casual" ⚠ (1–12 W) · Balanced (15–45 W) · Performance (55–95 ⚠/175 W) · Performance+ (175–300 W, TD page only) · Unleashed (≤2,000 W, V8, all 4 E1080). "Not a throttle. A philosophy." — smoothness first.

## Families (107 SKUs in skus.json)
| Family | Shape |
|---|---|
| **Core 500** (12) | No Compute Tile; LP Island + Druid + 2DKR + MFX + LPNPU; small ZAM (32–72 GB) + 0.5–3 GB Kache; fanless |
| **Core i500** (20) | Compute Tile (UHP+DP only); no LP Island, no NPU, no ZAM (DDR6 ≤256 GB); Druid only; F = no GPU |
| **Core Ultra 500** (20) | 1 Compute Tile, limited SPE, 4+4 LP Island, ≤1 E1080, HNPU+LPNPU, BionzXR ≤4 cores, ZAM 64–512 GB + DDR6 |
| **Core Xeon 500** (6) | 2 Compute Tiles (X7: 16/12/144) or 4 (X9: 32/24/288), 16+16 LP Island, 1–4× E1080, 8 BionzXR, vPro + Pluton, 1–2 TB ZAM + DDR6, 2,000 W docked; X9-599HKX $9,480 |
| **Atom 500** (24) | Phone: LP Island + compact Druid + 2DKR + LPNPU, LPDDR6X, single compact Killer S1 |
| **Atom Ultra 500** (25) | Flagship phone: 2+ UHE, bigger Druid, 1 tiny BionzXR core, DX = dual Killer S1, HF foldable |

## The ten things a V2 designer must settle first (from the dossiers)
1. One source of truth: hub vs tile pages vs `tile-catalog.js` vs `skus.json` disagree on I/O, Display, ZAM, Kache, TD node, core counts.
2. Names: FOveros 2.0 everywhere; one expansion each for DP/SPE/LPE; one OS name; one audio API name; Z-Angle vs Zettascale.
3. Memory bandwidth vs GPU claims (6 TB/s for four "5× 5090" tiles).
4. Display colour: 96-bit = RGBMCY ×16 bpc to match Puretone.
5. Ownership: wake-on-voice, SONAR, camera ISP, power sequencing, VRV codecs.
6. Kache: fixed 4 GB or tiered; physical form (4 GB SRAM doesn't fit a 126 mm² tile).
7. I/O generation: TB6 on a USB4 v3-class base; Wi-Fi 8/BT 6.x/5G-Advanced for 2028.
8. HNPU precision ladder and Copilot+ maths at INT8.
9. AFFINITY profile names and ranges; Thread Director always-on power.
10. Year (2028) and removal of "Not a real product" footers (Francis's page-tone rule applies to V2 pages).

## Later findings (Dec 15 night), from the deeper passes
- **AI numbers use three different precisions.** E1080 TOPS = exactly 5.06 × RTX 5090's 3,352 FP4-sparse TOPS, so Elementalist's numbers are FP4-sparse. HNPU's headline is INT2. Copilot+ is INT8. Labelling precision per number dissolves several apparent conflicts ([COMPETITOR-CLAIMS](COMPETITOR-CLAIMS.md)).
- **Implicit GPU numbers V1 never prints:** E1080 = 563 TFLOPS FP32 and ~281 TFLOPS FP64 per tile (×4 = 2.25 / 1.1 PFLOPS) ([DERIVED-NUMBERS](DERIVED-NUMBERS.md)).
- **SKU data is the most consistent source.** X9 L1/L2/L3 rebuild exactly from the core pages. The family cards trail it: Core 500 has Kache, the X7 has 144 SPE, and Atom memory reaches 48/56 GB.
- **Memory ceiling has four values:** 2 TB (hub, ZAM page), 3 TB (skus.json: 2 ZAM + 1 DDR6), 4 TB (Elementalist: 2 + 2) ([CROSS-CHECKS](CROSS-CHECKS.md) §2).
- **0.8 W Supersaver doesn't add up** from V1's own idle figures (≈0.84 W before the TD's 2–3 W). Druid is "no shutdown, 3 W floor" on the hub but "power-cut" on the TD page ([POWER-BUDGET](POWER-BUDGET.md)).
- **Real-world anchors confirmed:** ZAM is a real Intel + SoftBank program (Z-Angle Memory, prototypes FY2028). Beosonic is a real Ford B&O feature. GNA 1.0 was Ice Lake. Panther Lake is on 18A (V1's Darkmont page says 14A).
- **Names:** bLLC is expanded two ways ("beyond-Last-Level" vs "bandwidthLLC"), 2DKR is spelled three ways, and 14 instances of "Foveros 2.0" should be FOveros 2.0 ([GLOSSARY](GLOSSARY.md)).
- **The catalog's "every SKU" claims don't survive the data.** HNPU, ZAM, LP Island and Druid are each missing from some families (69 of 107 SKUs have no ZAM) ([CATALOG-AUDIT](CATALOG-AUDIT.md)).
- **Some GPU SKUs exist only in data.** E980 is only in skus.json, and D330/D360 likewise. D380 is on the hub but in no SKU. Core Ultra HX carries E580/E770/E980/E1080 ×1 ([FAMILY-MATRIX](FAMILY-MATRIX.md)).

## Physical and power reality check (Dec 16, Rounds 24–35; reference only)
- **Areas hold where V1 sizes logic.** The E1080 box (224.8 mm², 220 Xe5) sits inside the real GPU range at 04A. Only Kache and the IPU boxes are too small for planar SRAM, and V2's stacked tiers answer Kache. ([AREA-BENCHMARK](AREA-BENCHMARK.md), [AREA-CROSSCHECK](AREA-CROSSCHECK.md))
- **Hottest tiles:** the V2 E1080 at 1.78 W/mm² per heat-path footprint, and the Compute Tile at 1.61 (RTX 5090 ≈ 0.76). ([POWER-DENSITY](POWER-DENSITY.md))
- **The fabric is cheap and roomy:** 448 Tbps × 0.08 pJ/bit = 35.8 W, and V1's stated flows use only 16–21% of it. ([FABRIC-LOAD](FABRIC-LOAD.md))
- **Kache bandwidth** is V1's one missing number. Real anchors put a fitting range at about 17–60 TB/s. ([KACHE-BANDWIDTH](KACHE-BANDWIDTH.md))
- **ZAM's "−75% vs GDDR7" ≈ 1.1 pJ/bit**, which is the same as V2's 1.2. ([MEMORY-POWER](MEMORY-POWER.md))
- **At 2 kW, V1's own numbers leave 115–120 W per Compute Tile,** which is V2's 119 W. V1 names the arbiter: the TD's "thermal budget allocation — all in hardware". ([POWER-ROLLUPS](POWER-ROLLUPS.md))
- **Room to grow is in the small families.** Atom's tile set at X9 size is 3–4× a phone SoC, and TD's 2–3 W equals Atom's whole envelope. V1's "rescaled for a phone chassis" has no rescaled numbers yet. ([PACKAGE-BY-FAMILY](PACKAGE-BY-FAMILY.md), [ATOM-POWER](ATOM-POWER.md))
- **New open questions #46–51** cover the per-family power split, Core 500 ZAM peak, and Atom memory, tiles and power, plus the HNPU area. ([OPEN-QUESTIONS](OPEN-QUESTIONS.md))
