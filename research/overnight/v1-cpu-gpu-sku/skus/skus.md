# Dossier: the 107 V1 SKU pages and the SKU generator

Sources: `Intel/Eventide/SKU/<CODE>/index.html` ×107, `Intel/Eventide/SKU/skus.json`, `scripts/eventide-sku-model.js` (tiers, suffixes, formulas), `scripts/generate-eventide-skus.js` (page sections), `scripts/eventide-glossary.js` (help pop-ups), `Intel/Eventide/assets/{spec-engine,tile-catalog,tile-sizes}.js` (die map). Verbatim flagship page: `../verbatim/SKU_X9-599HKX.txt`.

**Key fact: the pages are pure generator output.** Regenerating from main in a scratch copy reproduced all 107 pages and `skus.json` byte-for-byte. The generator header still says "consistent across the 58-SKU catalog" but there are 107.

## 1. Naming scheme

`<Line><Series>-5<Series><n><Suffix>`, e.g. X9-599HKX. Line letters: C Core 500, I Core i500, U Core Ultra 500, X Core Xeon 500, A Atom 500, P Atom Ultra 500. Brand strings: "Intel® Core™ 9", "Intel® Core™ i9", "Intel® Core™ Ultra 9", "Intel® Core™ Xeon® 9", "Intel® Atom™ 9", "Intel® Atom™ Ultra 9". The third digit ladder (3…9) is per suffix within a tier.

## 2. Tier table (verbatim model constants)

See `../families/families.md` for per-family framing. Constants (per Compute Tile for UHP/DP/SPE):

| Tier | CT | UHP/DP/SPE | UHE | LPE | Druid | Elementalist (HX/HKX) | E-tiles low/high | HNPU | LPNPU | GNA | Kache GB | RAM GB | IPU MP | BionzXR | TDP base | Clock override |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C3 | 0 | – | 2 | 2 | D310 | — | 0/0 | 24 | 88 | 4 | 0.5 | 32 | 0 | 0 | 9 | |
| C5 | 0 | – | 3 | 3 | D330 | — | 0/0 | 32 | 88 | 4 | 1 | 40 | 0 | 0 | 12 | |
| C7 | 0 | – | 4 | 4 | D360 | — | 0/0 | 40 | 88 | 5 | 2 | 56 | 0 | 0 | 15 | |
| C9 | 0 | – | 4 | 5 | D390 | — | 0/0 | 48 | 88 | 5 | 3 | 72 | 0 | 0 | 18 | |
| I3 | 1 | 4/2/0 | 0 | 0 | D310 | — | 0/0 | 0 | 0 | 4 | 1 | DDR6 256 | 32 | 0 | 35 | |
| I5 | 1 | 6/4/0 | 0 | 0 | D330 | — | 0/0 | 0 | 0 | 4 | 2 | DDR6 256 | 48 | 0 | 45 | |
| I7 | 1 | 8/4/0 | 0 | 0 | D360 | — | 0/0 | 0 | 0 | 5 | 3 | DDR6 256 | 64 | 0 | 65 | |
| I9 | 1 | 8/8/0 | 0 | 0 | D390 | — | 0/0 | 0 | 0 | 5 | 4 | DDR6 256 | 64 | 0 | 85 | |
| U3 | 1 | 2/2/9 | 4 | 4 | D310 | "E580" 150 cores | 0/1 | 96 | 20 | 5 | 2 | 64 | 64 | 2 | 15 | |
| U5 | 1 | 4/2/18 | 4 | 4 | D330 | "E770" 176 | 0/1 | 160 | 24 | 6 | 3 | 128 | 96 | 3 | 18 | |
| U7 | 1 | 6/2/27 | 4 | 4 | D360 | "E980" 200 | 0/1 | 208 | 28 | 6 | 3 | 256 | 128 | 4 | 22 | |
| U9 | 1 | 8/4/36 | 4 | 4 | D390 | E1080 220 | 0/1 | 256 | 32 | 7 | 4 | 512 | 160 | 4 | 28 | |
| X7 | 2 | 8/6/72 | 16 | 16 | D390 LP | E1080 220 | 1/2 | 256 | 88 | 8 | 3 | 1,024 | 201 | 8 | 45 | |
| X9 | 4 | 8/6/72 | 16 | 16 | D390 LP | E1080 220 | 2/4 | 256 | 88 | 8 | 4 | 2,048 | 201 | 8 | 55 | |
| A3 | 0 | – | 0 | 6 | D310 | — | – | 0 | 88 | 4 | — | 8 | 48 | 0 | 3 | LPE 2.6 |
| A5 | 0 | – | 1 | 6 | D330 | — | – | 0 | 88 | 4 | — | 12 | 64 | 0 | 4 | UHE 3.4 |
| A7 | 0 | – | 2 | 6 | D360 | — | – | 0 | 88 | 5 | — | 16 | 96 | 0 | 5 | UHE 3.7 |
| A9 | 0 | – | 3 | 5 | D390 | — | – | 0 | 88 | 5 | — | 24 | 128 | 0 | 6 | UHE 4.0 |
| P3 | 0 | – | 2 | 5 | D330 | — | – | 0 | 88 | 5 | — | 12 | 64 | 1 | 5 | UHE 4.3 |
| P5 | 0 | – | 2 | 6 | D360 | — | – | 0 | 88 | 5 | — | 16 | 96 | 1 | 6 | UHE 4.6 |
| P7 | 0 | – | 2 | 8 | D390 | — | – | 0 | 88 | 6 | — | 20 | 128 | 1 | 6 | UHE 4.7 |
| P9 | 0 | – | 4 | 6 | D390 | — | – | 0 | 88 | 6 | — | 28 | 160 | 1 | 8 | UHE 5.0 |

(Atom RAM shown = base before RAM-tier suffix; HNPU column = tier flagship value before the suffix scaling below.)

## 3. Suffix table (verbatim model constants)

| Suffix | Label | Form | Unlocked | tdpMult | clockMult | Wi-Fi | Cellular | Extra |
|---|---|---|---|---|---|---|---|---|
| U | Ultra-Low-Power Mobile | Mobile | no | 0.35 | 0.90 | yes | no | |
| H | Mobile | Mobile | no | 0.50 | 0.95 | yes | no | |
| HX | High-Performance Mobile | Mobile | no | 0.75 | 0.98 | yes | no | "X" = higher GPU tile count |
| HK | Unlocked Mobile | Mobile | yes | 0.85 | 0.99 | yes | no | |
| HKX | Unlocked Mobile Xtreme | Mobile | yes | 1.00 | 1.00 | yes | no | reference (X9-599HKX) |
| V | Efficiency Mobile | Mobile | no | 0.30 | 0.88 | yes | yes | |
| F | Desktop (No Integrated Graphics) | Desktop | no | 0.80 | 0.97 | no | no | no iGPU |
| T | Low-Power Desktop | Desktop | no | 0.40 | 0.86 | no | no | |
| DX | Flagship Dual-ISP | Phone | no | 0.85 | 1.00 | yes | yes | 2× Killer S1 |
| HF | Foldable | Phone | no | 0.72 | 0.96 | yes | yes | cores 3 UHE + 6 LPE |
| UL / UXL | Ultra-Low-Power Mobile | Mobile | no | 0.35 | 0.91 / 0.92 | yes | no | RAM ×1.5 / ×2 |
| VL / VXL | Efficiency Mobile | Mobile | no | 0.30 | 0.89 / 0.90 | yes | yes | RAM ×1.5 / ×2 |
| HL / HXL | Mobile | Mobile | no | 0.50 | 0.96 / 0.97 | yes | no | RAM ×1.5 / ×2 |
| DXL / DXXL | Flagship Dual-ISP | Phone | no | 0.85 | 1.01 / 1.02 | yes | yes | 2× S1, RAM ×1.5 / ×2 |

Overview suffix reference (verbatim, Core): U Ultra-low power mobile · H Mobile standard TDP · HX Mobile with higher end GPU · HK Unlocked mobile · HKX Unlocked mobile with higher end GPU · F No iGPU (i-SKU primarily) · V Efficiency-specialised (LNL-style) · **X Higher end GPU** (no SKU uses bare X) · **T missing** (used by 4 i500 SKUs, listed in the SKU filter). Atom reference: U, UL, UXL, V, VL, VXL (Atom 500); H, HL, HXL (Atom Ultra); DX, DXL, DXXL (Atom Ultra only); HF "Foldable — 9-core 3+6 (Atom Ultra 9 only)".

## 4. Formulas (verbatim from model; what every SKU number comes from)

- Turbo clocks = fixed per-core constant × suffix clockMult (base clocks fixed). V8 = 10.0 × clockMult.
- Threads = cores + DP (only DP has SMT).
- L3 = 12 MB × Compute Tiles + 8 MB LP Island. Kache Kore = tier constant (0.5–4 GB), none on Atom.
- GPU: Elementalist tiles only on U/X lines with an X-suffix (high) else tier low; shaders = Xe5 × 512; XMX5 = Xe5 × 8; RTU5 = Xe5 × 4; GPU TOPS = XMX5 × 9.6; GPU boost = 1.9 + 0.045·n (+0.15 if unlocked). Druid cores = round(4 + 1.1·n), shaders ×256, boost = 1.6 + 0.03·n.
- HNPU = tier HNPU × (0.5 + 0.5·tdpMult) (none on I, A, P). LPNPU = tier constant (0 on I). System TOPS = HNPU + LPNPU + GNA.
- Memory: ZAM GB = tier ramGB (U/X), max(32, 8n) (C), LPDDR6X table × ramTier (A/P); I = DDR6 only (256 GB). DDR6 max 1,024 GB on U/X. ZAM bandwidth = 5,500 × (0.5 + 0.5·tdpMult) GB/s. DDR6 speed = 7,200 + 200n (+400 unlocked).
- Display: 6 displays / 15,360×9,600@1200 with ≥4 GPU tiles; 4 / 7680×4320@480 with 1–2; else 2 / 5120×2880@240. PCIe 7.0 only with ≥4 GPU tiles.
- SoRT clusters: 1 (C), 4 (X), 2 (others); ray budget = clusters × 6,144; max sources = clusters × 64.
- Power: Efficiency = floor + 1.0 (+0.15 Atom) + 0.3·CT + 0.5·GPU tiles + 0.9·HNPU/256 + 0.3·LPNPU/256; Balanced = tdpBase × tdpMult; Performance = Balanced × (1.7 + 0.1·CT) + 15·GPU tiles; Unleashed (unlocked only) = min(2000, 150 + 100·CT + 350·GPU tiles + 50).
- Price: X = 1200 + 120n + 900·CT + 700·GPU + 800 unlocked; A/P = phone formula (×1.9 + 65 for Ultra); others = 89 + 34n + 55·CT + 260·GPU + 0.4·HNPU + 60 unlocked.
- Fixed text on every SKU: UPI 24 GT/s, 4 links (X); High-priority cores = 25% of cores at UHP turbo; low-priority = rest at SPE turbo; Kache latency "9 ns typical" (+3 ns without Compute Tiles); Elementalist "DirectX 12 Ultimate (FL 12_2)", "XeSS 3 (XMX5-accelerated)", "OpenCL 3.0"; Druid "DirectX 12 Ultimate (FL 12_1)", "Min 0.3W standby, max ~3W active"; package 58.5×51 mm (X), 35×30 mm (C/I/U), 12×10 mm (A/P); launch quarter = Q(1 + n mod 4) 2028; "Status Launched".

## 5. SKU page section inventory (flagship X9-599HKX, verbatim headings)

Hero (subtitle "Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 48MB Cache, up to 6 GHz (10 GHz HyperBOOST)"; badges "Core Xeon 500", "HKX · Unlocked Mobile Xtreme", "FOveros 2.0 Photonic", "352 TOPS AI (NPU)"; stats 6 GHz / 376 cores / 352 TOPS / "~56 MB + 4 GB") · Interactive Die Map · Essentials · Supplemental Information · CPU Specifications · Compute Tile · LP Island Tile · Cache Specifications · Memory Specifications · Graphics — Elementalist GPU Tile · Graphics — Arc Druid (LP) · Graphics — 2DKanvas (2D) · Display Engine · AI — HNPU · AI — LPNPU · AI — GNA (Audio NPU) · Audio — Klangkerne · Audio — SoRT · Audio — Sonoral & AcoustX Platform · Media & Imaging · Expansion Options · Wireless & Connectivity · Security & Manageability (24 cards) · Advanced Technologies (30 cards) · Package Specifications · Power & AFFINITY™ (profile table + tile-state matrix).

Flagship AFFINITY table (verbatim): Supersaver 0.5W Battery "~140h on a 70Wh battery" Fanless · Efficiency 5.7W Battery "~12.3h" Fanless/passive · Balanced 55W Adapter · Performance 176W Adapter · Unleashed 2000W Docked "Liquid-assisted power-delivery dock required". Tile state: LP Island Active ×5; Compute Tiles Parked/Parked/Active/Turbo/Max; Elementalist Parked/Parked/Idle/Active/Max; HNPU Parked/Idle/Active/Active/Max; V8 Off ×4 / 10 GHz.

## 6. SKU-vs-architecture-page inconsistencies (the SKU pages say X, the deep dives say Y)

| # | Item | SKU pages | Architecture/overview pages |
|---|---|---|---|
| 1 | V8 HyperBOOST | Printed on every unlocked SKU with UHP, with "all 8 UHP cores", even with 2/4/6 UHP (U3-536HK, I3-535HK, I5-555HK, U5-556HK, U7-576HK) or 16/32 UHP (X7, X9). HK = 9.9 GHz. | "all 8 UHP cores", "octets", 10 GHz |
| 2 | GPU model names | U3 "E580" 150 cores, U5 "E770" 176, U7 "E980" 200 | E580 18 cores, E770 48, no E980 |
| 3 | Druid models | D330, D360 on 40+ SKUs; D310 7 cores; clocks 1.69–1.87 GHz; "max ~3W active" | D310 6 cores, D380 exists, D390 2.4 GHz, 3–22 W |
| 4 | E1080 clock / TOPS | 2.45 GHz, 67,584 TOPS (×4) | 2.5 GHz, ~67,830 TOPS |
| 5 | APIs / XeSS | DirectX 12 Ultimate FL 12_2, OpenCL 3.0, "XeSS 3" | DirectX 13, OpenCL 3.1, XeSS 5.0 suite |
| 6 | iDP | 15,360×9,600 @1200 Hz over **PCIe 7.0** ×16×3 | 16K@1200 Hz over **PCIe 6.0** ×16×3 |
| 7 | Memory max (X9) | 2 TB ZAM + 1 TB DDR6 = 3 TB; ZAM 5,500 GB/s | Overview 1 TB ZAM + 1 TB DDR6 = 2 TB; Elementalist 2 + 2 = 4 TB; 5–6 TB/s |
| 8 | DDR6 speed | DDR6-7800…9400 / LPDDR6X-8600…10200 (formula) | "DDR6-9600+ / LPDDR6X-10400" |
| 9 | Kache Kore | 0.5–4 GB by tier (X7 3 GB), "9 ns typical" | "4 GB" everywhere, "~8 ns" |
| 10 | LPNPU | Core Ultra 20–32 TOPS; "< 1.5W" | 88 TOPS, "<1.4W" |
| 11 | NPU total | X9 "352 TOPS AI (NPU)" (256+88+8 GNA) | "344 TOPS COMBINED" (no GNA) and hero "256 TOPS NPU" |
| 12 | AVX-512 | "AVX-512 (UHP/DP only)" in ISA row | Venusmont has full-width AVX-512 |
| 13 | AMX | Adv. Tech card "Tile-based matrix multiply units on DP cores" | UHP also has AMX (Solar Eclipse pills); SKU CPU row says "AMX-INT8/BF16 on UHP/DP" |
| 14 | L0 | "96 KB instruction + 64 KB data" (UHP), "128 KB instruction + 80 KB data" (DP) | L0 96 KB / 128 KB, no separate data L0 |
| 15 | LP Island | "present on every Eventide SKU"; bundles "Arc Druid iGPU, BionzXR media encode, and LPNPU" in one tile | Core i500 has no LP Island; overview tile mosaic lists BionzXR as its own tile |
| 16 | Cache subtitle | "48MB Cache" | hero stat "~56 MB + 4 GB" on same page |
| 17 | Performance power | 176 W | model comment and AFFINITY band "175W" |
| 18 | Efficiency power | 5.7 W (X9) | AFFINITY "Efficiency Typical TDP 1–12W" ✓ but Supersaver/Efficiency bands differ from Darkmont "1–5W" |
| 19 | MFX power | "~35% lower power than BionzXR for sustained playback" | "−35% vs PTL QuickSync" |
| 20 | Max encode | "8K120 ProRes; 8K240 AV1; 4K480 AV2" | "8K120 ProRes · 8K240 AV1" (AV2 res not stated) |
| 21 | Thread Director | "5 hardware classes + GPU-coupled RT/BVH dispatch class" | "5 (UHP, DP, SPE, UHE, LPE)" |
| 22 | Xeon form factor | Vertical "Mobile (HKX)"; socket "FCLGA-Eventide-X (workstation/server)"; 1S–8S; UPI; "Datacenter liquid / air" | "Mobile supercomputer", "in a mobile chassis" |
| 23 | OS name | "Alloy OS" (EGP, Pluton cards) | "Eventide OS" (overview PSM), "NewGen's custom OS" (AFFINITY) |
| 24 | High-priority cores | 25% of all cores (X9: 94) at UHP turbo | no such concept on core pages; X9 has only 32 UHP |
| 25 | Unleashed without Elementalist | HK parts on i500/Core Ultra get 300 W Unleashed with no V8-capable octet and no GPU tile | "Docked: V8 HyperBOOST, all 4× E1080 tiles" |
| 26 | Wi-Fi chip name | "2× X1 chips (8 bands total)" / "1× X1 chip" | "Killer SignalBoost S1", "2× S1" |
| 27 | USB | "USB4 Gen 4×2 (80 Gbps)"; Core 500 "USB4 Gen 3×2 (40 Gbps)" | "USB4 Gen 5 (80 Gbps)" |
| 28 | Druid on Core i500 | Druid present (06E) | "No Low Power Island" |
| 29 | Kache on Core i500 | "1 GB shared LLC in front of DDR6" | family pages silent |
| 30 | Phone verticals | Atom U/V SKUs print "Mobile (U — Ultra-Low-Power)" | Atom = phone |
| 31 | Atom clocks | A9 tops at 3.6 GHz, A3 LPE 2.3 GHz; P9 DXXL 5.1 GHz | Atom "2.6–4.0 GHz", Atom Ultra "peak 5.0 GHz" |
| 32 | Atom cores | A9 3+5, P7 2+8, P9 4+6, HF 3+6 | "0–2 UHE + 6–8 LPE", "2 UHE", "P7 7-core foldable (2+5)" |
| 33 | LPE cluster | LPE counts 2, 3, 5, 6 (not multiples of 4) on 57 SKUs | "1 MB / 4-core cluster" |
| 34 | HX vs HK power | X9-598HK Performance 129 W < X9-597HX 146 W; HK cheaper than HX ($8,080 vs $8,680) | HK/HKX described as the higher tier |
| 35 | Overview price filter | max SKU $9,480 | filter range to $10,999 |

## 7. Open questions

1. Canon source for GPU models per SKU: overview lineup or generator?
2. V8 on parts with ≠ 8 UHP per tile and on multi-tile Xeons.
3. Canon memory maximum (2/3/4 TB) and ZAM bandwidth (5.5 TB/s fixed vs 5–6 TB/s).
4. Core Xeon 500: mobile, socketed workstation, or both?
5. Should Unleashed exist on parts without an Elementalist tile or V8 octet?
6. Should LPE counts be whole 4-core clusters?
7. Which OS name: Alloy OS, Eventide OS, or "NewGen's custom OS"?
