# V1 Eventide's headline leads vs the real 2028 field

Overnight research (not V2). This file estimates where each V1 headline lead sits against the rivals expected by 2028, using credible public reporting as of 15 Dec 2026. Each row records whether the lead holds and by how much. Thin leads are listed as **extend** opportunities, places where V2 can widen the gap. Nothing here is decided.

**Source solidity:**
- **A** = vendor-official or shipped product.
- **B** = a major outlet relaying a named, track-record channel (Bloomberg, DigiTimes, Tom's Hardware from vendor roadmaps).
- **C** = leaker or anonymous tip (MLID, kopite7kimi, RGT, unnamed tipsters).
- Margins use V1's own X9-599HKX numbers unless marked V2.

## The 2028 field (what's reported)
| Rival | Expected | Key reported specs | Solidity |
|---|---|---|---|
| Intel **Nova Lake** (Core Ultra 400) | H2 2026, may slip to 2027 | up to 52 cores (16P+32E+4LPE); **bLLC up to 288 MB** (144 MB/tile); NPU6 ~74 TOPS; Xe3 iGPU; 18A + TSMC N2; dual-tile PL2 ~496 W | C (leaks, via Wccftech roundup) |
| Intel **Razor Lake** | late 2027 | Griffon Cove P + Golden Eagle E cores, same LGA 1954 | B (DigiTimes via TechSpot, May 2026) |
| Intel **Titan Lake** | 2028 | unified "Copper Shark" core; may pair with **Nvidia RTX GPU tiles** in mobile APUs | B/C (DigiTimes; "may") |
| AMD **Zen 6** (Olympic Ridge / Medusa / Venice) | server Nov 2026; desktop H1 2027 | 12 cores/CCD, 48 MB L3/CCD (128 MB on Venice-X); desktop up to 24 cores, mobile 26, HEDT to 144, server to 256 (Zen 6c); TSMC N2P | A/B (AMD docs + Wikipedia) |
| AMD **Medusa Halo** | 2027 | up to 24 Zen 6 cores, 48 RDNA 5 CUs; LPDDR6 (~+80% bandwidth vs Strix Halo) | C (leak) |
| AMD **Zen 7** | ~2028 | TSMC 16A/14A on roadmap table; no specs | B (roadmap table, Wikipedia) |
| Apple **M7 / M7 Ultra** | M7 H1 2027; Pro/Max end 2027; **Ultra 2028** | **M5 Ultra shipped (announced 25 Aug 2026): up to 36 CPU / 80 GPU cores, up to 512 GB unified at 1.2 TB/s** ([Apple Newsroom](https://www.apple.com/ca/newsroom/2026/08/apple-introduces-new-mac-studio-with-m5-max-and-m5-ultra/)); the pre-launch 768 GB rumour did not ship. Base M7 ~240 GB/s (B) | A (Apple) for M5 Ultra; B (Bloomberg via MacRumors, Jun 2026) for M7 |
| Qualcomm **Snapdragon X3** ("Kydal", SC8580) | announce Sep 2027, laptops H1 2028 | TSMC 2 nm; specs unknown. Today's X2 Elite Extreme: 18 cores, **5.0 GHz**, **80 TOPS** NPU | C for X3 (anonymous tip, Notebookcheck Dec 2026); A for X2 |
| NVIDIA **Rubin / Rubin Ultra** | Rubin H2 2026; Rubin Ultra H2 2027; Feynman 2028 | Rubin: 50 PF FP4, 288 GB HBM4, ~13 TB/s, 1,800 W. **Rubin Ultra: 100 PF FP4, 1 TB HBM4E, 32 TB/s, 3,600 W/package** | A/B (NVIDIA roadmap via Tom's Hardware) |
| NVIDIA **RTX 60** (GR20x) | **2028** | RTX 6090 ~2× path tracing, ~+30–35% raster vs 5090; 32 GB GDDR7 512-bit; TSMC 3 nm | C (kopite7kimi/Kepler timing; RGT specs disputed) |
| AMD **RDNA 5** | from Apr 2027 | AT0 up to 184 CU (154 CU desktop XL), 512-bit GDDR7 at 36 Gb/s (≈2.3 TB/s), 36 GB, 380–600 W | C (MLID) |
| Wi-Fi 8 (802.11bn) | standard 1H 2028; certification scheduled Jan 2028 | reliability-focused, not raw speed | B (Wi-Fi NOW) |
| HDMI 2.2 | first devices 2027 | 96 Gbps | A/B |
| AV2 | spec 1.0 May 2026; YouTube web streams early 2027 on **CPU decode**; Chips&Media AV2 **decoder** IP done | no hardware **encoder** announced | A/B |

## Lead by lead
| # | V1 headline lead | Nearest 2028 rival | Lead holds? | Margin | Note |
|---|---|---|---|---|---|
| 1 | **376 CPU cores** in one mobile package | Nova Lake 52 (C); Zen 6 mobile 26 (A/B); M7 Ultra ~36+ (B); server Zen 6c **256** (A) | **Holds** | ~7× vs client; **1.47× vs Venice 256** | X9 also has a socketed form (FCLGA). Against servers the margin is thinner, so **extend**: say it plainly as "server-class core count in a laptop" |
| 2 | **6.0 GHz UHP** (V2: 6.5) | 14900KS 6.2 GHz (A, 2024); X2 Elite Extreme 5.0 (A); Nova/Razor Lake turbos not public | V1 6.0: **thin**. V2 6.5: **holds** | V1 −3%; V2 +5% vs 6.2 | **Extend:** V2's 6.5 GHz already clears it. V8 "effective 10 GHz" is +61% on a different metric |
| 3 | **Kache Kore 4 GB bLLC** | Nova Lake bLLC **288 MB** (C); Zen 6 Venice-X 128 MB/CCD (A/B); 9950X3D2 192 MB (A) | **Holds** | **~14× vs Nova Lake**; ~21× vs 192 MB | V1's own term "bLLC" is the name Intel's Nova Lake leaks now use, which makes the lineage clean |
| 4 | **HNPU 256 TOPS** (INT2), 120 INT8; 344 combined | X2 Elite 80 TOPS (A); Nova Lake NPU6 ~74 (C); X3 unknown (C) | **Holds** | INT8 like-for-like **1.5× vs 80**; headline INT2 3.2× | **Extend:** a 2028 Snapdragon X3 on 2 nm could narrow INT8. Lead with INT8 (120) plus the LPNPU (88) as 208 INT8-class combined, or raise HNPU's INT8 in V2 |
| 5 | **E1080 ×4 ~67,830 TOPS** (FP4 sparse); "5× RTX 5090" | RTX 6090 (2028, C); RDNA 5 AT0 (C); Rubin Ultra 100 PF FP4 (A/B) | **Holds** vs every client GPU; datacenter is different | vs RTX 6090: if AI roughly doubles to ~6.7k TOPS, X9 is **~10×**, and one E1080 tile ~2.5×. vs Rubin Ultra: 67.8 PF sparse vs 100 PF FP4 | **Extend:** against Rubin Ultra, frame per watt: X9 67.8 PF at 2 kW = **33.9 PF/kW** vs 100 PF at 3.6 kW = **27.8 PF/kW** (precision bases may differ; NVIDIA's FP4 basis isn't stated in the source). A laptop out-efficient a datacenter package is a stronger line than raw PF |
| 6 | **GPU raster / "every metric"** | RTX 6090 ~+30–35% raster vs 5090 (C) | **Holds** | FP32 5.4× 5090 gives **~4×** vs 6090; pixel fill ~1.9× 5090 gives **~1.4×** vs 6090 | **Extend:** pixel fill is the slimmest metric. A ROP bump per tile in V2 secures "every metric" |
| 7 | **Unified memory** (V1 hub: "Up to 1 TB ZAM", "Up to 2 TB (ZAM + DDR6)"; skus.json X9: 2,048 GB ZAM + 1 TB DDR6; V2: 2 TB ZAM) | M5 Ultra **512 GB at 1.2 TB/s (A, shipped Aug 2026; corrected from a pre-launch 768 GB rumour)**; M7 Ultra 2028 unknown; Rubin Ultra 1 TB (A/B) | **Holds** | **V1 hub ZAM 1 TB = 2× M5 Ultra**; V1 hub unified 2 TB (ZAM+DDR6) = 4×; **V2 2 TB ZAM = 4×**. Bandwidth: V1 ZAM 5–6 TB/s ≈ 4–5× M5 Ultra's 1.2 TB/s. Rubin Ultra: V1 ZAM 1×, V2 2× | M7 Ultra would need 2× (vs V1 ZAM) or 4× (vs V2) to match |
| 8 | **ZAM bandwidth** 5–6 TB/s (V1) | Rubin Ultra **32 TB/s** (A/B); RDNA 5 AT0 ~2.3 TB/s (C); M-series hundreds of GB/s | vs client: **holds**. vs Rubin Ultra: **trails** | V1: 2.5× AT0, ~0.17× Rubin Ultra | **Extend:** V2's ZAM at ~5.3 TB/s per stack × 8 ≈ **42 TB/s** gives **1.3× Rubin Ultra** (SPECULATION-LOOP-2 #24) |
| 9 | **448 Tbps package fabric** | Lightmatter M1000 114 Tbps (A, mass-production readiness late 2028); B200 die-to-die 10 TB/s (A); NVLink 7 3.6 TB/s/GPU (A/B) | **Holds** | 3.9× M1000; 5.6× B200 die-to-die | Clean lead, tied to the real 2028 photonics timeline |
| 10 | **16K @ 1,200 Hz** on one cable | HDMI 2.2 96 Gbps (devices 2027); DP 2.1 80 Gbps | **Holds** | V1 link 3.07 Tbps ≈ **32× HDMI 2.2** | — |
| 11 | **0.5 W → 2,000 W** in one chip | Rubin Ultra 3,600 W (no low floor); Apple/Qualcomm low floors, sub-300 W tops | **Holds** (range) | 4,000:1 range is unique | Framing is the range, not the top |
| 12 | **"Three in-house nodes"; 04A "0.4nm-class"** | TSMC A16/A14 (Zen 7 roadmap), Apple 2 nm, Intel 18A/14A | **Holds** | 04A "0.4nm-class" vs A14 "1.4nm-class" | Naming lead; V2 node threads carry the physics |
| 13 | **World-first AV2 hardware encode** | none announced; YouTube AV2 early 2027 on CPU; Chips&Media AV2 **decode** IP ready (A/B) | **Holds today** | first, but a timing race | **Extend:** watch Nova/Razor Lake Xe3P media, Apple and NVIDIA through 2027. V1's lead depends on launch date, so naming AV2 encode profiles and resolutions (the SKU page has "4K480 AV2") makes the claim concrete |
| 14 | **Killer S1: Wi-Fi 7, eight bands** | Wi-Fi 8 certification Jan 2028, standard 1H 2028 (B) | **Thin** | Wi-Fi 7 in 2028 meets the first Wi-Fi 8 parts | **Extend:** a Wi-Fi 8-ready S1 (V2 decision for Francis). The dual-radio bonding still stands out |
| 15 | **Thunderbolt 6 / PCIe 6.0 / USB4 80 Gbps** | PCIe 7 spec done; TB5 80/120 Gbps shipping | **Holds** on TB6; PCIe 6.0 meets peers | TB6 is ahead of anything announced | **Extend:** the catalog's PCIe 7.0 line is the forward-looking option (RESOLUTION-OPTIONS §1c) |
| 16 | **1.4 W always-on 88 TOPS LPNPU** | no rival ships a second always-on NPU at this size | **Holds** | unique | ISSCC 2026 macro efficiency backs it (SPECULATION-LOOP-2 #10) |

## Summary
- **Holds clearly (11):**
  - core count vs client
  - Kache 14×
  - client GPU AI ~10×
  - client GPU raster ~4×
  - memory capacity 2–2.6×
  - fabric 3.9–5.6×
  - display ~32×
  - power range
  - node naming
  - always-on NPU
  - Thunderbolt 6
- **Holds but thin, so extend (5):**
  - V1 6.0 GHz (V2's 6.5 already extends it)
  - NPU INT8 1.5× vs a 2 nm Snapdragon X3
  - pixel fill ~1.4× vs RTX 6090
  - AV2 encode timing
  - Wi-Fi 7 vs Wi-Fi 8 in 2028
- **Datacenter comparisons, reframed:**
  - vs Rubin Ultra, X9 leads **per watt** (33.9 vs 27.8 PF/kW, precision caveat) and on **capacity** (2 TB vs 1 TB).
  - On bandwidth it leads once V2's 42 TB/s ZAM is used.

## Sources
- [Wccftech: Nova Lake roundup](https://wccftech.com/roundup/intel-nova-lake-s/) (C)
- [TechSpot: Intel roadmap leak, May 2026](https://www.techspot.com/news/112352-leaked-intel-cpu-roadmap-references-nova-lake-razor.html) (B)
- [Wikipedia: Zen 6](https://en.wikipedia.org/wiki/Zen_6) (A/B)
- [TweakTown: Medusa Halo leak](https://www.tweaktown.com/news/107261/amds-next-gen-medusa-halo-apu-specs-leak-up-to-24-cores-powerful-48-cus-of-rdna-5-gpu/index.html) (C)
- [Tom's Hardware: Medusa Halo LPDDR6](https://www.tomshardware.com/pc-components/cpus/amds-future-medusa-halo-apus-could-use-lpddr6-ram-new-leak-suggests-ryzen-ai-max-500-series-could-have-80-percent-more-memory-bandwidth) (C)
- [MacRumors: 2027 Macs to get M7](https://www.macrumors.com/2026/06/25/2027-macs-m7-chips/) (B)
- [Notebookcheck: Snapdragon X3 "Kydal"](https://notebookcheck.net/Exclusive-Qualcomm-s-next-flagship-PC-chip-is-reportedly-running-hot.1464942.0.html) (C)
- [Tom's Hardware: X2 Elite Extreme 5 GHz](https://www.tomshardware.com/pc-components/cpus/qualcomms-new-snapdragon-x2-elite-extreme-and-elite-chips-for-pcs-stretch-up-to-a-record-5-ghz-3nm-arm-chips-sport-new-oryon-prime-cores) (A)
- [Tom's Hardware: Nvidia Rubin / Rubin Ultra / Feynman](https://www.tomshardware.com/tech-industry/semiconductors/nvidia-enterprise-roadmap-rubin-rubin-ultra-feynman-and-silicon-photonics) (A/B)
- [VerdictBits: RTX 60 rumor tracker](https://verdictbits.com/news/rtx-60-series/) (C)
- [Club386: RDNA 5 specs leak](https://www.club386.com/rdna-5-specs-leak-suggests-amd-is-cooking-up-a-proper-high-end-gpu/) (C)
- [Wi-Fi NOW: Wi-Fi 8 standard 1H2028, certification Jan 2028](https://wifinowglobal.com/news-blog/wi-fi-8-standard-on-track-for-completion-in-1h2028-with-certification-scheduled-for-january-2028/) (B)
- [Wccftech: HDMI 2.2 devices in 2027](https://wccftech.com/first-devices-with-the-hdmi-2-2-interface-expected-to-arrive-in-2027/) (B)
- [HWBusters: YouTube AV2 early 2027 on CPU](https://hwbusters.com/news/youtube-av2-streams-are-headed-to-the-web-in-early-2027-and-the-first-wave-will-lean-on-your-cpu/) (B)
- [Chips&Media AV2 HW decoder IP](https://www.edge-ai-vision.com/?p=57682) (A)
