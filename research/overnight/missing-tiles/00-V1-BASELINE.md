# Eventide V1 baseline: what already exists (read from main @ e240fba)

Research only, not V2, not a page plan. Source: `Intel/Eventide/index.html` + all `Tile/`, `CPU/`, `GPU/`, `Technology/` pages on main. Read-only glance at `v2-docs` (FRANCIS-DECISIONS.md, EVENTIDE-INVENTORY.md, Elementalist game-compression.md, tiles_x9.json) only to avoid re-proposing decided items. Nothing in docs/v2 was changed.

## V1 framing (verbatim words that matter)
- Hub: "The most architecturally ambitious APU Intel has ever built." "Eventide collapses six specialized silicon eras into a single, vertically integrated package."
- "Four process nodes. One package." (04A, 06E, 14A-E + FOveros 2.0 photonic)
- Tile Mosaic: "Every function. Its own silicon." Badge: "12 Discrete Tile Domains". "TILE COUNT 12 DISTINCT SILICON DOMAINS".
- Family: "Eventide is a unique one-off generation — not a platform."
- Fabric: "All tiles. One fabric. Zero boundaries."

## Silicon on the package (V1)
| Block | Node | Core facts |
|---|---|---|
| Compute tile (UHP Solar Eclipse, DP Sunset Cove, SPE Venusmont) | 04A | 6.0 GHz / V8 HyperBOOST 10 GHz; DP P-SMT 10-wide, 720 ROB; SPE 9 per UHP footprint, 288+ in X500. AMX on UHP/DP/SPE (strike-through on UHE/LPE). |
| Low Power Island (UHE Lunar Eclipse, LPE Darkmont) | 06E | UHE ≥ PTL P-core, 1.2-8 W; LPE 0.18 W/core, 1-5 W system. |
| Kache Kore™ | 04A | 4 GB bLLC/L4, "40× AMD V-Cache", ~8 ns, CPU+GPU+NPU. (V2 decided: SRAM hot tier + IGZO 2T0C gain-cell tiers, central.) |
| Thread Director tile | 14A-E | <100 ns, 5-class arbitration, LPNPU co-pilot, AFFINITY™ enforcement, tile sleep/wake, PMIC pre-programming. (V2 decided: scalable director cores.) |
| Arc Elementalist E1080 ×1-4 | 04A | Xe5, XMX5, RTU5; 4 tiles = one render device. (V2: decompression engine GDeflate/Zstd/GACL/DGF already KEPT.) |
| Arc Druid D390 | 06E | Xe4E, 3-22 W, always on. |
| 2D Kanvas Renderer | 14A-E | ~4 mm², <1 W, desktop composition + overlays. |
| HNPU | 04A | 256 TOPS, INT2-FP32, 32 MB SRAM. |
| LPNPU | 06E | 88 TOPS <1.4 W, always-on: wake-on-voice, SONAR, TD co-pilot. |
| QuickSync BionzXR (Intel × Sony) | 06E | 8 cores X500; world-first AV2 encode; ProRes 8K120; AV1 8K240; VRV1/2; Sony camera RAW plug-and-play. |
| MFX QuickSync | 14A-E | LP decode, limited encode. |
| IPU 8.2 (× Sony) | 14A-E | 201 MP, RAW/HDR/NR/lens, optical flow blur risk, LPNPU scene AI. |
| Klangkerne™ (× B&O) | 14A-E | full in-package audio, no codec chip; Sonoral™ SoRT acoustic RT stacked on it; AcoustX API. |
| GNA 5.0 | 14A-E | sub-mW speech, noise, wake word, speaker ID. |
| Display Engine | 14A-E | unified, no MUX; iDP 1.0 16K@1200 Hz over PCIe 6 ×16×3; 96-bit RGB+MCY; 6 displays; 0 Hz refresh-on-demand. |
| ZAM controller (× Lightmatter) | 14A-E | 2-3 dual-ch ZAM (5-6 TB/s, 1 TB) + DDR6/LPDDR6X (1 TB) = 2 TB; inline ECC; HW coherency; DirectStorage 2.0 4-tier pipeline. Hub calls ZAM "Zettascale Attached Memory", tile page calls it "Z-Angle Memory" (noted only). |
| Killer SignalBoost S1 (× OPPO) ×2 | 14A-E | Quad-band Wi-Fi 7 per chip, 5G Sub-6+mmWave+LTE modem, BT 6.2, SONAR WiFi Doppler presence, spectral sensing. |
| I/O Controller | 14A-E | TB6 160/240 Gbps ×4, PCIe 6.0, NVMe 3.0 ~24 GB/s, USB4 Gen 5, 2.5GbE, Intel Need Technologies QoS. |
| PSM | 14A-E | EGP root of trust + Pluton 2.1 + CSME 2.0/AMT + SSE + vPro + TDT (with its own NPU) + Boot Guard, CET, Key Locker, VT-d, SGX-NG, FIPS 140-3 L2, SP800-193. Platform PUNIT (all-tile sleep/wake). |
| FOveros 2.0 | photonic | Lightmatter, 448 Tbps, 0.08 pJ/bit, PAM-8 1310 nm, copper fallback for control. |

## Technologies V1 lists only on SKU pages (not on hub or tile pages)
Found by reading all 107 SKU pages. Families: A=Atom, C=Core 500, I=Core i500, P=Atom Ultra, U=Core Ultra, X=Core Xeon.
- Every family: TME-MK (full-memory AES-XTS over ZAM + DDR6, multi-key), AMT, Boot Guard, CET, Key Locker, Secure Key, TXT, OS Guard, VT-x/VT-d/EPT, VT-rp, VMD, TDT, SIPP, Speed Shift, Smart Sound, Wake on Voice, Wake on Wi-Fi (SONAR), Deep Learning Boost.
- Xeon 500 (X7/X9) only: **QAT, DSA, IAA, DLB, RDT, TDX, SGX, TSX, Run Sure (MCA recovery, mirroring, rank sparing), Speed Select (PP/CP/TF/BF), AMX, UPI 24 GT/s up to 4 links, 1S/2S/4S/8S**. X9 599HKX package 58.5 × 51 mm FCLGA.
- Atom phones: UFS 5.0 storage (~7 GB/s), LPDDR6X, in-band ECC, 14 tiles on package (599HF), 12 × 10 mm package.
None of the Xeon-only accelerators has a tile, node or size anywhere in V1.

## What V1 does NOT have (gaps found by keyword sweep of every V1 page incl. SKUs)
None of these appear anywhere in V1 (hub, tiles, tech pages or SKUs): post-quantum crypto, memory tagging, FPGA/CGRA, sensor hub/ISH, UWB, Thread/802.15.4, NFC, GNSS/satellite, haptics, CXL, integrated voltage regulators (only "PMIC pre-programmed"), in-field scan / aging monitors, PUF, KV-cache engine, neuromorphic, processing-in-memory (ZAM "compute logic" is named but undefined), Movidius/VPU-style vision unit, on-package NAND controller, photonic external I/O, high-speed Ethernet/RDMA, Wi-Fi 8, MRAM.

(First version of this list wrongly included QAT/DSA/IAA/DLB, memory encryption and RAS; those are on the SKU pages. Corrected after the full SKU read.)

These are the candidate pool for the missing-tiles list (files 01-03).
