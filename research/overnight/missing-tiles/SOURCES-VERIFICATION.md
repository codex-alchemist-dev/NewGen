# Source verification: every cited patent and paper (Dec 15, live check)

✅ **verified** means the primary record was opened live and says what we cite. ◐ **partly verified** means the record exists but some cited number is not in it, or comes from elsewhere. ❌ **unverified** means I could not confirm it from a primary source, so nothing rests on it alone.

## Patents
| Cited as | Live link | Status | Note |
|---|---|---|---|
| AMD US 12,763,111 B2 | [Google Patents](https://patents.google.com/patent/US12763111B2/en) | ✅ | "Logic die-based techniques for DRAM row segmentation and fine-grained accesses on stacked memory", AMD, granted 2026-10-13. Row-segmentation logic sits in a non-memory die and drives wordline drivers through the stack. The "14 % → 1.01 %" area figure is from the [vlsi.kr](https://www.vlsi.kr/en/amd-stacked-memory-logic-die-patent-en/) write-up, not checked in the claims, so ◐ for that number. |
| AMD US 2026/0288661 A1 | [Google Patents](https://patents.google.com/patent/US20260288661A1/en) | ✅ (application, not a grant) | "Chiplet-integrated machine learning accelerators", published 2026-09-24. Part of a chiplet cache is reconfigured as directly accessible memory for an on-chiplet ML accelerator. |

## Papers
| Cited as | Live link | Status | Note |
|---|---|---|---|
| AmpereOne MTE, arXiv 2511.17773 | [arXiv](https://arxiv.org/abs/2511.17773), [HTML](https://arxiv.org/html/2511.17773) | ✅ | Tags in ECC bits (MCU), SECDED-128+4+9, SymbolECC-64-14+2, 99.98 % unbounded-fault correction, −7.6 % SPECrate geomean. **Measured in SYNC mode only.** Our "async ~1-2 %" is my assumption. |
| Kelle, arXiv 2510.16040 | [arXiv](https://arxiv.org/abs/2510.16040), [HTML](https://arxiv.org/html/2510.16040) | ✅ | Systolic evictor 0.06 mm² / 28 mW; 2DRP refresh by token importance and bit position; 3.9× speed, 4.5× energy vs baselines. |
| FPGA PQC accelerator, arXiv 2609.04058 | [arXiv](https://arxiv.org/abs/2609.04058), [HTML](https://arxiv.org/html/2609.04058) | ✅ | ML-DSA-65 verify 1.273 ms, sign 2.083 ms; ML-KEM-768 decaps 0.726 ms. Kintex-7, 100 MHz core, host-measured over PCIe. The paper does **not** mention secure boot; using it as a boot-time figure is my extrapolation. |
| Four-level IGZO, arXiv 2610.16255 | [arXiv](https://arxiv.org/abs/2610.16255) | ◐ | Real paper, but a **device-statistics study** (37 transistors, DC sweeps, ~12.5 % reference-cell overhead), not an array demo. Wording in loops/10 is downgraded to match. |
| Microring >200 Gb/s, arXiv 2609.36690 | [arXiv](https://arxiv.org/abs/2609.36690) | ✅ | Device physics and operating point beyond 200 Gb/s per lane. The 200 Gb/s lane in push 6 is a design point, not a measured result. |
| OpenTitan ML-KEM / ML-DSA, IACR ePrint 2024/1192 | [ePrint](https://eprint.iacr.org/2024/1192) | ✅ (exists) | "Towards ML-KEM & ML-DSA on OpenTitan". |
| imec IGZO 2T0C retention | [imec](https://www.imec-int.com/en/articles/disrupting-dram-roadmap-capacitor-less-igzo-dram-technology) | ✅ | >400 s (2020), >1,000 s (2021), >4.5 h (2023), <10 ns write, >10^11 cycles. |

## Conference talks and industry sources
| Cited as | Live link | Status | Note |
|---|---|---|---|
| Intel Diamond Rapids, Hot Chips 2026 | [Intel keynote PDF](https://cdrdv2-public.intel.com/926846/diamond-rapids-hot-chips-2026-keynote-presentation.pdf), [ServeTheHome](https://www.servethehome.com/intel-diamond-rapids-the-2027-intel-xeon-at-hot-chips-2026/) | ✅ | "Each Fabric Hub houses 2 Accelerator complexes with Intel QAT, DSA, IAA." |
| Samsung LPDDR5X-PIM, Hot Chips 2026 | [programme](https://hc2026.hotchips.org/) | ◐ | Talk verified (Karam Hwang, Aug 25). 1 PIM per bank and 76.8 → 614 GB/s are from a [secondary recap](https://semihub.io/en/blog/hot-chips-2026-recap.html), so ❌ for the numbers. |
| NVIDIA LPU decode coprocessor, Hot Chips 2026 | [programme](https://hc2026.hotchips.org/) | ◐ | Talk "Think Fast: LPU Accelerator for Heterogeneous Compute" verified. "Groq 3 LPX" naming and 3,431 tok/s at 100K are ❌. |
| AMD secure computing SoC for physical AI, Hot Chips 2026 | [programme](https://hc2026.hotchips.org/) | ✅ (title only) | |
| TSMC 2 nm DCIM compiler, VLSI 2026 C8.1 | [programme PDF](https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf) | ✅ | "A 2nm 234.4 TOPS/W and 511.9 TOPS/mm2 Digital Computing-in-Memory Compiler...". |
| 3 nm always-on TinyNPU (DCIM), VLSI 2026 | — | ❌ | Not found in the programme text I could read. H5 rests on C8.1 instead. |
| VLA edge processor, 6.7 ms, VLSI 2026 | — | ❌ | Not found. H6 is marked unverified. |
| SK hynix selector-only memory for CXL, VLSI 2026 | — | ❌ | Only a KIOXIA short course mentions SOM. H7 is marked unverified. |
| Apple M6 / M5 Ultra | [Apple newsroom](https://www.apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute/) | ✅ | Primary. |
| Lightmatter M1000 / L200 | [DatacenterDynamics](https://datacenterdynamics.com/en/news/lightmatter-unveils-m1000-and-l200-passage-photonic-interconnects), [BusinessWire](https://www.businesswire.com/news/home/20250331220170/en/Lightmatter-Unveils-Passage-M1000-Photonic-Superchip-Worlds-Fastest-AI-Interconnect) | ✅ (exists) | |
| Snapdragon 8 Elite Gen 5 brief | [Qualcomm PDF](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf) | ✅ (exists) | Primary. |
| ISSCC 2026 chiplet trends (MAIA 200 decap, Rebellions decap chiplets) | [secondary](https://fundaai.substack.com/p/deepheterogeneous-integration-and) | ❌ | Not relied on; the items were already covered by V2 and not proposed. |
| Intel Razer / Titan / Serpent Lake | [rumour](https://hardwaretimes.com/intel-cpu-roadmap-2027-29-razer-lake-titan-lake-serpent-lake-with-nvidia-rtx-igpu/) | ❌ | Leak; not relied on. |
| "Loihi 3" (2026) | — | ❌ | Already marked not relied on in file 03. |

## Rounds 24-28 (display, radio, gaming context)
| Claim | Source | Checked live? |
|---|---|---|
| Variable refresh saves "up to 22%" display power vs fixed 120 Hz | [Samsung Display, Note20 VRR](https://news.samsung.com/us/samsung-display-commercializes-new-variable-refresh-rate-technology-for-increasing-smartphone-power-savings-galaxy-note20/) | Search result title/snippet only (vendor max) |
| eDP 1.5 adds Panel Replay / selective update | VESA eDP 1.5 announcement (search result) | Search result only |
| Perceptually lossless OLED dimming ~10-25 % | PARVAI (NUS), ShutPix-class user studies (search results) | Not opened; low end used |
| Cellular RRC tail energy dominates small background transfers | TailEnder-class measurement studies | From background knowledge, not re-checked tonight |
| Wi-Fi 7 EMLSR single-radio listen | IEEE 802.11be | From background knowledge, not re-checked tonight |
| V1: Refresh On Demand to 0 Hz; 2DKR direct output-buffer scanout, <100 mW static | V1 hub + 2DKR sections (repo grep) | Yes (repo) |
| V1: Killer S1 Wi-Fi 7 Full MLO, BT 6.2, 5G, SONAR <10 mW, idle <50 mW | V1 Killer S1 tile + SKU pages | Yes (repo) |
| V1: phone D390 "max ~3W active"; Druid "Min active 3W (single EU)", "Max active 22W" | SKU/P9-599HF, GPU/Druid | Yes (repo) |
| V1: XeSS 5.0 / XeFG 3.0 / Xe-MFG 2.0 "Powered by HNPU + Xe5" | V1 hub AI rendering section | Yes (repo) |
| V1: TD Druid frame classification and DVFS pre-scale | Technology/ThreadDirector | Yes (repo) |

## Round 44 (fetched Dec 16)
- NXP/TSMC 16 nm eMRAM: "one-million cycle endurance", "20-year data retention at 150°C". https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-AND-TSMC-DELIVER-FIRST16NM-FINFET-MRAM (verified)
- TSMC 22 nm 32 Mb eMRAM, ISSCC 2020: 0.0456 µm² bitcell, "1M cycle endurance for 1Mb data", "10 years data retention at 150C". https://semiwiki.com/semiconductor-manufacturers/tsmc/283868-tsmc-32mb-embedded-stt-mram-at-isscc2020/ (verified)
- ML-DSA-87 signature 4,627 B (FIPS 204); Intel 22FFL STT-MRAM (IEDM 2018): from memory, not fetched this round.

## Round 48: sources for rounds 41-47 (Dec 16)
| Claim | Source | Status |
|---|---|---|
| V1 I/O tile "Intel 2.5GbE", "Ethernet 802.3bz" (r41 A8) | tile-tech/v1-text/Tile_IO.txt L119-123 | verified (V1) |
| V1 LPNPU "88 TOPS of inference power while consuming less than 1.4W at peak" (r41 CAM5, r43) | tile-tech/v1-text/Tile_LPNPU.txt L7 | verified (V1) |
| V1 IPU "Per-Scene Denoising" (r41 CAM5) | tile-tech/v1-text/Tile_IPU.txt L66 | verified (V1) |
| V1 IPU "Sub-40 ms video pipeline latency" (r41 CAM5 latency) | tile-tech/v1-text/Tile_IPU.txt L114 | verified (V1) |
| V1 X9 "~140h on a 70Wh battery", "~12.3h on a 70Wh battery" (r46 PW1 fix) | v1-cpu-gpu-sku/verbatim/SKU_X9-599HKX.txt L795, L801 | verified (V1) |
| ML-DSA-87 signature 4,627 B (FIPS 204 Table 1) (r44) | [RFC 9964](https://www.rfc-editor.org/rfc/rfc9964.txt), reproducing FIPS 204 Table 1: "ML-DSA-87 \| 4896 \| 2592 \| 4627" | verified |
| Intel STT-MRAM in 22FFL, IEDM 2018 paper 18.1 (Golonzka et al.): 1T-1R in the interconnect stack (M2-M4), 7.2 Mbit array, retention ">10 years", endurance ">10^6 cycles" (r44, r47 Q22) | [Embedded Computing Design, Dec 2018](https://embeddedcomputing.com/technology/storage/iedm-intel-embeds-mram-in-finfet-process) | verified. The article itself says a paper "does not guarantee a commercial offering", so it supports "Intel has shown", not "Intel ships". |
| Kept 14A-E roster lists only OTP/eFuse for the PSM, under proposal space (r44, r46) | v2-docs `docs/v2/intel/nodes/14A-E/tech-roster.md` L59, L89 (read-only) | verified |
| Kept 06E Vault Ferro: HZO NV flops with a CeO₂ interlayer (r44 route b) | v2-docs `docs/v2/intel/nodes/06E/TECH-PROPOSALS.md` #1 (read-only) | verified |
| AmpereOne SymbolECC-64-14+2 (r40, reused r45) | arXiv 2511.17773 | verified in round 6 |
| Unverified (A) and labelled so in the docs: per-op energies in r43 (I3C ingest, fusion, wake), MF4 record sizes/rates and 50 % MRAM array efficiency (r44), A3 agent 0.35 % and X9 ~2,500 mm² logic silicon (r45), CAM5 20-50 kOP/px (r8). | | assumptions |

The sources pass found no wrong numbers. Round 44's wording "Intel has shown" already matches the 22FFL source.

## Round 53 (fetched Dec 16)
- NB-IoT NTN over GEO measurements: ~9 s E2E median <32 B (Skylo); 10-packet traces 0.0101-0.0262 Wh; 1,679 / 259.4 / 59.8 mW power model; MSG3 retx ~56 % of energy. https://arxiv.org/pdf/2609.06280 (verified; per-packet J is my division)
- GSMA NB-NTN device guidelines: Power Class 3 23 dBm; SIB19/SIB31 contents; UE uses its GNSS location; Rel-19 "Reduced GNSS dependence". https://www.gsma.com/solutions-and-impact/technologies/internet-of-things/wp-content/uploads/2026/11/Implementation-Guidelines-for-NB-NTN-3GPP-Devices-whitepaper.pdf (verified)

## Round 56: precedents behind the top items (fetched Dec 16)
| Item | Claim used | Source and quote | Status |
|---|---|---|---|
| B1 | x86 ChkTag exists as an industry ISA | [Intel newsroom](https://www.intel.com/content/www/us/en/newsroom/news/client-computing/chktag-x86-memory-safety.html): "a universal x86 memory tagging instruction set architecture being specified by Intel and AMD"; announced Oct 13, 2025; still being specified, no ship date. It "loads tags from linear/virtual memory"; granularity is not stated. | verified. Note: ChkTag doesn't say tags live in ECC bits. B1's ECC-bit storage is my implementation choice (AmpereOne precedent), kept "ChkTag-compatible" at the ISA level. |
| MF1 | IFS takes a core offline up to 200 ms | [kernel.org IFS](https://docs.kernel.org/arch/x86/ifs.html): "ALL THREADS ON THE CORE ARE EFFECTIVELY OFFLINE FOR THE DURATION OF THE TEST. This can be up to 200 milliseconds." It detects "problems that are not caught by parity or ECC checks". | verified |
| DBG1 | Intel Trace Hub precedent | [kernel.org intel_th](https://docs.kernel.org/trace/intel_th.html): "a set of hardware blocks that produce, switch and output trace data from multiple hardware and software sources"; GTH switch, MSU (memory) and PTI (external) sinks | verified |
| H2 | LPDDR6-PIM on a JEDEC track | [TrendForce, Apr 24 2026](https://www.trendforce.com/news/2026/04/24/news-jedec-previews-lpddr6-enhancements-develops-socamm2-standard-for-ai-memory/): JEDEC is "close to finalizing an LPDDR6 Processing-in-Memory (PIM) standard". The Samsung + SK hynix pairing is from a [TweakTown headline](https://www.tweaktown.com/news/101983/sk-hynix-and-samsung-team-up-to-standardize-lpddr6-processing-in-memory-pim-for-on-device-ai/index.html) (page not fetched). | verified (JEDEC); Samsung + SK hynix pairing: headline only (◐) |
| PW2 | Intel DrGaN (IEDM 2023) | [Intel newsroom](https://www.intel.com/content/www/us/en/newsroom/news/research-advancements-extend-moore-law.html): "a high-performance, large-scale integrated circuit solution – called “DrGaN” – for power delivery". [eeNews](https://www.eenewseurope.com/en/intel-moves-into-gan-with-high-performance-integrated-48v-driver/): GaN + CMOS "on 300mm silicon", 48 V focus. | verified. Intel gives **no efficiency figure**; round 11's 92 % vs 88 % Si is my assumption (A) and is already labelled so. |

No doc line contradicts these sources, so no fixes are needed. One clarification is recorded: B1 is ChkTag-compatible at the ISA, while storing its tags in the ECC bits is my choice, not part of ChkTag.

## Round 63
- imec 2T0C IGZO (IEDM 2021): ">10^3 s" retention, ">100 s" at 14 nm, ">10^11" endurance; no tails, temperature or variability on the page. Verified via the imec article.
- arXiv 2610.16255: retention not measured; spatial correlation "not identifiable". Verified.

## Round 67 (rounds 61-66)
- RAIDR, Liu et al., ISCA 2012 (https://pdl.cmu.edu/PDL-FTP/NVM/raidr-isca12_abs.shtml): 74.6 % fewer refreshes, 16.1 % DRAM power, +8.6 % performance, Bloom-filter retention bins, 1.25 KB. Verified.
- BCH check bits: textbook bound ≤ m·t (+1 for extra detection); m = 10 for 528 bits, so DEC-TED = 21 and TEC-QED = 31. Consistent with round 62.
- RTD noise: Analog Devices, "High-accuracy temperature measurements" (https://www.analog.com/en/resources/technical-articles/highaccuracy-temperature-measurements.html): ~7 mK noise-free at 10 sps, so ~70 mK at 1 kHz by √N. Round 65's 0.05 K was slightly optimistic; re-run at 0.1 K with a 50 ms window (round 67).
- imec IGZO: see round 63.

## Round 69
- easyperf, Intel PT: "less than 1 byte per instruction", "at least 100 MB/s of encoded data", ~5 % overhead. Verified.
- Georgia Tech ISTC-ARSA PT gzip experiment: no numeric ratio in the text, so 1.5-3× stays an assumption.

## Round 72
- LPDDR6 burst: Power Systems Design, "256 bits of actual user data … 32 bits handle the overhead (including masking, ECC, and EDC)"; DMI pins removed. Verified as quoted. The host-usable split is not public.

## Round 73
- arXiv 2601.11786, "ARM MTE Performance in Practice": Pixel 8 tags in reserved RAM (~3 %, 4/128), two reads on a miss; SPEC2006 ASYNC 1.08/1.18/1.08×, SYNC 1.56/1.23/1.14×; AmpereOne tags in ECC (66 B lines), no miss penalty, SYNC 1.03-1.10×; Apple M5 1.02×. Verified.

## Round 75
- Wevolver JEDEC DDR6 preview (Nov 18 2026): 96 DQ; "DDR6 ECC lines are not public"; in development. Verified as quoted.

## Round 76
- enclaive TDX docs: 28-bit MAC (SHA-3-256 truncated) per 64 B line plus a TD-owner bit; Logical Integrity = owner bit only. Verified. Where TDX stores the MAC is not stated there.
- US 12,066,888 (ECC security metadata without dedicated bits): title only, not read.
- V1 X9 SKU pages: 376 physical cores, 400 threads, UPI 24 GT/s × 4. Verified (corrects the 372 used since round 13).

## Round 79
- LPDDR6 phone bandwidth: Xenospectrum (Snapdragon SM8A75 estimate), 96-bit (4 × 24) at 10.6 Gb/s ≈ 113 GB/s of data. That scales to ~105 GB/s net at 9.8 Gb/s (117.6 GB/s raw × 256/288), which matches round 72/73's assumption. Verified as an estimate.
- UPI: Intel ARK (Xeon 6960P) lists "UPI Speed 24 GT/s" and 6 links. No official per-link GB/s was found. The ~48 GB/s per direction (2 B per transfer) stays an assumption. Round 76's verdict (never stream trace over UPI) holds even at half that, where 8 GB/s would be ~33 % of a link.

## Round 86
- Ha 2018, Stanford DRAM energy thesis (vlsiwiki.stanford.edu/people/alum/pdf/1810_Ha_DRAMEnergy.pdf): bitline charge/discharge dominates row and refresh energy; model defaults BLSA 40 fF, cell 10 fF; E = α·C·Vint·Vext. Verified (first 100k characters read). No per-bit refresh figure in the read part.
- imec "capacitor-less IGZO DRAM" article: >400 s (IEDM 2020), >1,000 s retention, <10 ns write, practically unlimited endurance (IEDM 2021), >4.5 h later work. Verified. No voltage, capacitance or energy figures.
- No public array-level 2T0C refresh energy found; round 86's 0.02-0.2 pJ/bit is an assumption-built estimate (A).

## Round 88
- imec "capacitor-less IGZO-based DRAM cell with excellent retention, endurance and gate length scaling" (2021): >400 s (2020), >10^3 s, >100 s at 14 nm; mechanisms have "different time kinetics and activation energies". No test temperature or Ea stated on the page. Verified.
- TU Wien SISPAD 2023 (in4.iue.tuwien.ac.at/pdfs/sispad2023/SISPAD2023_1-2.pdf): simulated 2T0C retention "drops below 64 ms at 360 K", reachable in a 7-layer stacked array; temperature raises off-state leakage via a negative Vth shift. No Ea given. Verified (simulation, pessimistic bound).
- Ea 0.4-0.7 eV and the 25 °C reading of imec's figures are assumptions (A).

## Round 92
- JEDEC "LPDDR6 Key ..." slides, S. Moon, 2025-03-29 (jedec.org/sites/default/files/Seunghyun%20Moon_03_29_25_Final.pdf): LP6 288 bits = 256 data + 16 metadata + 16 DBI or link ECC/EDC; BL24; DM pin removed; meta region inside bank for inline ECC parity / poison bit. Verified.
- ServeTheHome DDR6 preview: "support for multiple ECC implementations"; 96-bit width "4×24-bit?" unconfirmed; no ECC layout. Verified (still not public).

## Round 94
- Intel "SoC Memory Protection" doc 869103-0011 (cdrdv2-public.intel.com, 2026 WW23): Li/Ci definitions; MAC 29b (Section 2.3; 28b in the intro, inconsistent) SHA-3/Keccak-p[1600] stored in ECC memory, no sequestered memory, no bandwidth overhead, reduced ECC space and reliability; owner bit in ECC metadata or a separate in-memory table; MAC covers owner + poison bits. Verified.
- US 12,066,888 (Google Patents): XOR fixed pattern into ECC bits keyed by the access-control field; mismatch = known syndrome; claims no impact on correction capability vs bit-stealing (which can prevent SDDC). Verified (abstract and description, first 100k characters).

## Round 96
- Linux kernel coretemp doc (kernel.org v7.3): Intel DTS "measurement resolution is 1 degree C"; values are a delta from TjMax. Verified.
- TI LM95231 product page: remote diode 0.125 °C LSB (0.03125 °C with filtering), ±0.75 °C max remote accuracy. Verified.
- arXiv 2508.10515 (virtual sensing for IGBT solder degradation): simulation-only; delamination area MAE 1.17 % at ~±1 K T1 noise, 2.13 % at γ 2.0; voiding 3.7-6.8 %. Verified.
- Intel Core Series 3 datasheet DTS page: fetched, accuracy text not in the returned content. Not verified.

## Round 97
- WikiChip Fuse, "Intel Expands 22FFL With Production-Ready RRAM and MRAM" (ISSCC 2019): MRAM cell 216 × 225 nm = 0.0486 µm²; 10.6 Mb/mm²; 10-year retention −40 to 105 °C and at 200 °C; endurance 10^6; read 4 ns at 0.9 V; write <1 µs; >99.9 % bit yield; production-ready. Verified.
- NXP/TSMC 16 nm FinFET eMRAM press release: up to 10^6 update cycles, 20-year retention at 150 °C. Verified.

## Round 98
- Microsoft Learn, "Hardware-Offloaded Audio Processing": the hardware audio engine must provide the final output as a loopback stream, "especially critical for ... Acoustic Echo Cancellation"; the driver exposes a loopback pin. Verified.
- US 9,554,210 (Google Patents): multichannel AEC "non-uniqueness" with correlated speaker signals; fixes: Benesty non-linear distortion, time-varying all-pass, per-channel delay or noise; the patent's own approach is to train per channel with decorrelation, then freeze. Verified.

## Round 100
- Linux kernel docs, In-Field Scan (docs.kernel.org/7.0/arch/x86/ifs.html): tests take "up to 200 milliseconds"; SBAF batches 100-200 ms; all threads on the core offline during a test; move latency-sensitive apps first; no recommended interval. Verified.
- Meta Engineering, "Detecting silent errors in the wild" (2022): Ripple ~2.5 billion test seeds per month, ~100 M fleet-seconds per month, tests in the hundreds of milliseconds, ~70 % of common SDC coverage in ~15 days vs ~6 months opportunistic. Verified.
- Semiconductor Engineering, "Margin sensors in the wild": proteanTecs 448 margin agents on TSMC 5 nm; 10.77 % power saving (9-14 % typical); area "minimal" (no number). Verified.

## Round 101
- GPS World, "Broadcom launches its lowest power GNSS receiver for mobile, wearables" (BCM4778): 7 nm CMOS; 4 mW L1-only, 6 mW L1+L5 typical; 5× less power and 35 % smaller than the previous generation; integrated L1/L5 LNAs. Verified.
- arXiv 2311.14523 Table I: NXP SR040/SR150 236 mW TX / 207 mW RX peak, ±10 cm; Qorvo DW3220 63 / 158 mW, ±5 cm; BLE ±60 cm. Verified (paper's own table; accuracy statements vary in its text).

## Round 102
- Bosch Sensortec BHI260AB product page: Fuser2 32-bit MCU 20/50 MHz; CoreMark 950 µA (20 MHz) / 2.8 mA (50 MHz); game rotation vector fusion 1.2 mA at 800 Hz, 1.0 mA at 100 Hz; standby 8 µA; 1.8 V. Verified (table layout garbled, values matched in order).

## Round 103
- Rochester (Friedman group) TCAS-II 2015 NVFF paper: VCMA-MTJ NVFF >342× (33.7×) lower backup energy per bit than SHE-NVFF; restore ~2 ns; cell area up to ~1.3× a standard D flip-flop; no endurance discussion. Verified.
- TI SLAA502 (FRAM vs flash): FRAM endurance >10^14 write cycles; ~100 ns per word write; ~400 pC vs ~200 nC per word (illustrative). Verified.

## Round 104 (ST4+ST5 audit)
- Microsoft hardware-accelerated BitLocker (techcommunity blog 4474609): Panther Lake vPro + NVMe, XTS-AES-256 default, hardware-wrapped keys, ~70 % CPU cycles saved. Verified (fetched r104 session).
- IBM NVMe docs: sanitize crypto-erase action, format SES=2. No timing given.
- Synopsys ultra-high-perf AES-XTS IP, CAST AES-XTS brief: multi-core throughput pattern. No pJ/bit given, so energy stays A.
- NIST SP 800-88: crypto erase = Purge (standard, unchanged).

## Round 105 (DBG1 audit)
- perf-intel-pt(1) man page: "hundreds of megabytes per second per core"; TSC/MTC/CYC timing packets; snapshot mode overwrites older data. Verified (fetched).
- Linux kernel CoreSight doc: CTI/CTM star topology, funnels of per-CPU ETMs, TMC-ETR link. Verified (fetched). No ETR buffer size stated.

## Round 106 (PW5+PH5 audit)
- Apple HT208387: impedance, cold, low charge, and peak management to prevent shutdown. Verified (fetched).
- Battery University "Rising internal resistance": phone cell 50 mΩ, pack ca. 130 mΩ. Verified (fetched).
- batterydesign.net "Pack Internal Resistance": non-cell parts 10-30 mΩ. Verified (fetched).
- Intel Core Series 3 datasheet "Vsys_crit based Reactive PL4 with PL4 Boost": section title verified; body not retrieved.

## Round 107 (XB6 audit)
- Qualcomm XPAN white paper: 24-bit/96 kHz lossless, triple-band micro-power Wi-Fi, P2P or via AP. Verified (fetched). No latency or power figures.
- arXiv 2402.15900 (R-TWT model): 4 ms period gives <3 ms average delay under dedicated SPs. Fetched; the tool returned a paraphrase.
- B&O wH105 page (repo): Wi-Fi 7 Direct line and the IMU head-tracking line, verified verbatim.

## Round 108 (A9 audit)
- Apple Platform Security, MacBook Neo camera indicator. Verified via Daring Fireball's quotation of the guide (fetched).
- Microsoft Learn, Windows Hello ESS: isolated camera-to-VBS pathway. Verified (fetched).
- Intel PSE: LinuxSecurity says Core Ultra Series 2, isolation, no camera mention (fetched). The Intel blog redirected to search (not read). Round 1's "camera/ISP security" claim is DOWNGRADED to A.

## Round 109 (TH4 audit)
- Google Patents US11720154B2 (HP, 2019): ambient-noise microphone, more fan noise allowed in louder rooms. Fetched (description only).
- US 9,311,909 / 8,295,504 / 6,591,198: titles from search, not read.
- ECMA-74 / ECMA-418: titles only.

## Round 110 (P1 audit)
- Apple Platform Security, Secure Enclave MPE: AES-XEX, CMAC, replay protection from A11/S4, halt until reboot on mismatch. Verified (fetched).
- Gueron, ePrint 2016/204: abstract only (integrity tree, small internal root). No overhead numbers read.

## Round 111 (AUD2 audit)
- TI TAS2563 product page: I/V-sense speaker protection, thermal + over-excursion, on-chip DSP. Verified (fetched).
- speakersafetyd README: Apple protection lives in CoreAudio userspace plugins; temperature model from coil V/I; reduce power when hot. Verified (fetched).
- wH105 Driver-Aware DSP line: verified verbatim in the repo.

## Round 112 (D1 audit)
- Microsoft DirectX blog "Dynamic refresh rate": 60 Hz for email/writing, seamless 120 Hz for inking/scrolling, VRR + WDDM 3.0, battery. Verified (fetched).
- Android Developers "Frame rate": setFrameRate, FIXED_SOURCE, 24 Hz video → 120 Hz, non-seamless switches may black out. Verified (fetched).

## Round 113 (CAM3-4 audit)
- Wikipedia "Advanced Professional Video": royalty-free, intra-only, 10-16-bit, Android 16, Galaxy S26, FFmpeg, Resolve 20.2, RFC 9924 listed. Fetched (secondary; the IETF draft-lim-apv is the primary, not read).
- Sony Xperia 1 VI feature page: S-Cinetone named; S-Log3 / log / 10-bit not mentioned. Verified (fetched).

## Round 114 (PH1-Z audit)
- RAIDR (Liu et al., ISCA 2012), CMU PDL abstract: 74.6 % refresh reduction, 16.1 % DRAM power reduction, leaky rows refreshed normally. Verified (fetched).
- Micron LPDDR4 datasheet: MR4 table titles found; entries not loaded. The 4× low-temperature factor is A.

## Round 115 (PH2 audit)
- AOSP "Implement dm-verity": per-block hash on access, signed root hash, the reason for not hashing everything at boot. Verified (fetched).
- coreboot Sandy Bridge Raminit doc: RAM training results written to flash; CRC invalidation. Verified (fetched).
- JEDEC UFS 5.0 BusinessWire: "Inline Hashing for greater security"; host or device side not stated. Verified (fetched).

## Round 116 (P2 audit)
- Apple Platform Security (sec067eb0c9e): "portion of the Secure Neural Engine — protected within the Secure Enclave". Verified (fetched).
- BiometricUpdate Dec 2017: Snapdragon 845 SPU "hardware isolated subsystem" for biometrics. Verified (fetched).

## Round 117 (ST3 audit)
- Tom's Hardware, Samsung 9100 Pro review p.2: 2 TB has a 226 GB SLC cache, ~12.9 GB/s inside, just below 1.9 GB/s after. Verified (fetched).
- TenForums hiberfile tutorial: full = 40 %, reduced = 20 % of RAM. Verified (fetched; compression not stated).

## Round 118 (R1 audit)
- Android Developers "Optimize for Doze and App Standby": suspends network, defers alarms, syncs and jobs to maintenance windows; RemoteNotification gives temporary network. Verified (fetched).
- Huang et al. MobiSys 2012: the fetch hit an unrelated page; the tail figures are carried from round 26 (A).

## Round 119 (B5 audit)
- GSMArena (Feb 2023): Snapdragon 8 Gen 2 iSIM, "<1 sq mm", first GSMA iSIM certification, less power. Verified (fetched).
- GSMA SGP.18 v1.2 (May 2025): Integrated eUICC certification via PP-0117; TRE certified with GSMA eSA or SOG-IS CC (EUCC). Verified (fetched).
- Thales press release: fetch failed.

## Round 120 (PH3+TH3)
- Intel Core Series 3 datasheet, Skin Temperature Control (STC) section: https://edc.intel.com/content/www/us/en/design/platforms/core-processor-series-3-datasheet-volume-1-of-2/skin-temperature-control-stc/ (title only; body did not load)
- Android thermal mitigation: https://source.android.com/docs/core/power/thermal-mitigation (fetched)
- Android NDK thermal (getThermalHeadroom): https://developer.android.com/ndk/reference/group/thermal (title only)
- Linux intel_dptf sysfs: https://docs.kernel.org/6.19/driver-api/thermal/intel_dptf.html (title only)
- IEC 62368-1 preview: https://webstore.iec.ch/p-preview/info_iec62368-1%7Bed1.0%7Db.pdf (title only; TS1 values labelled A)

## Round 121 (ST1b)
- AnandTech, Storage Matters: Xbox, PS5 and a new era of gaming, p2: https://at-web1.www.anandtech.com/show/15848/storage-matters-xbox-ps5-new-era-of-gaming/2 (fetched: PS5 8-9/22 GB/s, ~9 Zen 2 cores; XSX 4.8/6 GB/s, ~5 cores)
- V1 grep: DirectStorage 2.0 on 108 pages, no decode stage; IAA/QAT only on Xeon pages (SKU/X9-599HKX)

## Round 122 (D4)
- Intel Core Series 3 datasheet, Display Power Savings Technologies: https://edc.intel.com/content/www/us/en/design/platforms/core-processor-series-3-datasheet-volume-1-of-2/display-power-savings-technologies/ (fetched: names DPST 8.0, OPST 1.1, PSR2/Panel Replay, LRR; no bodies)
- Wikipedia, Intel Display Power Saving Technology: https://en.wikipedia.org/wiki/Intel_Display_Power_Saving_Technology (title/summary only)
- Dell KB 000135009, LCD brightness constantly changing with Intel Display Power Setting: https://www.dell.com/support/kbdoc/en-us/000135009 (title only)
- V1: Intel/Eventide/GPU/Elementalist VRS 3.0 "Saliency- and motion-aware" (LPNPU)

## Round 123 (C1+H4)
- Taming the Fragility of KV Cache Eviction in LLM Inference: https://arxiv.org/abs/2510.13334 (abstract fetched: 20 % budget, DefensiveKV 2.3x / 4.3x lower quality loss vs strongest baseline)
- Hold Onto That Thought: Assessing KV Cache Compression On Reasoning: https://arxiv.org/html/2512.12008v1 (title only)
- No Token Left Behind (MiKV): https://arxiv.org/pdf/2402.18096 (title only)
- V1 grep: no KV mechanism; Tile/HNPU "full context windows"; no Kache TB/s

## Round 124 (XB4)
- PetaPixel, Sigma Is Finally Making Progress With Its Full Frame Foveon Sensor (Mar 2026): https://petapixel.com/2026/03/11/sigma-is-finally-making-progress-with-its-full-frame-foveon-sensor/ (fetched: 3 layers, Stage 2, noise problems)
- GSMArena, Huawei teases spectral image sensor for Mate 70 series: https://m.gsmarena.com/huawei_teases_spectral_image_sensor_for_mate_70_series-news-65416.php (fetched: "Red Maple", colour accuracy, no channel count)
- V1: Intel/Eventide/Tile/IPU (Bayer CFA, 8 stages incl. demosaic); Sony/ILCE-0 (6-layer Hexa BSI, "6-CH SPECTRAL DEMOSAIC")

## Round 125 (PW3+PW4)
- Sony support, HS power control: https://www.sony.co.uk/electronics/support/articles/00264201 (fetched: "The battery doesn't get charged when this feature is ON")
- Android Authority, Galaxy bypass charging: https://androidauthority.com/galaxy-s23-bypass-charging-feature-more-phones-3282489 (fetched: PPS charger, >20 %, game in foreground)
- XDA, ROG Phone 3 Bypass Charging: https://www.xda-developers.com/rog-phone-3-bypass-charging-game-genie/ (title only)
- V1: SKU/P9-597DXL (Performance 12 W "On charger"), SKU/U7-576HK (Unleashed "auto-disabled on battery"); no bypass charging, no USB PD/EPR named

## Round 126 (PW1)
- Plugable, What is 240W USB Extended Power Range: https://plugable.com/blogs/news/what-is-240w-usb-extended-power-range-epr (fetched: 28/36/48 V at 5 A, AVS 15-48 V 100 mV, cable marking, 63 V caps)
- BGR, Why do some laptops have two charging ports: https://bgr.com/2212479/why-some-laptops-have-two-charging-ports/ (fetched: "from either side")
- Framework community, both 240 W and 60 W chargers at once: https://community.frame.work/t/can-i-use-both-the-240w-and-the-60w-charger-at-the-same-time/80650 (fetched: one at a time, community answer)
- TI SSZTD49 (BQ25756/TPS26750): https://ti.com/lit/SSZTD49 (title only)
- V1: Technology/ThreadDirector "ON ADAPTER 15W – 175W"; hub "Up to 4x TB6"

## Round 127 (B6=AUD3)
- Cirrus Logic CS40L26/26B: https://cirrus.com/products/cs40l26-26b (fetched: 130 MHz DSP, 18 KB waveform ROM, audio-coupled haptics over I2S, closed loop, 11 V boost, 5 ms wake)
- Android HapticGenerator: https://developer.android.com/reference/android/media/audiofx/HapticGenerator (class page; description truncated)
- V1: no haptic hits in Intel/Eventide; BangOlufsen/wH105 "Haptic nudge if poor seal detected"

## Round 128 (P3)
- Linux kernel docs, AMD NPU (amdxdna): https://docs.kernel.org/accel/amdxdna/amdnpu.html (fetched: column-boundary partitions, PASID per partition, 6/16 concurrent contexts, mixed spatial+temporal scheduling)
- NVIDIA Multi-Instance GPU: https://www.nvidia.com/en-us/technologies/multi-instance-gpu/ (title only)
- V1: SKU/U7-576HK "Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines"; hub "all concurrently, with zero contention"

## Round 129 (H1)
- NVIDIA, Fine-Grained DRAM: Energy-Efficient DRAM for Extreme Bandwidth Systems (MICRO 2017): https://research.nvidia.com/publication/2017-10_fine-grained-dram-energy-efficient-dram-extreme-bandwidth-systems (abstract fetched: 2x energy efficiency vs HBM2, 4x BW, +19 % GPU perf)
- Half-DRAM (ISCA 2014): https://computer.org/csdl/proceedings-article/isca/2014/06853217/12OmNzRZq3G (title only)
- Subchannels (HPCA 2017): https://www.cs.utexas.edu/users/skeckler/pubs/HPCA_2017_Subchannels.pdf (title only)
- V1: no ZAM row/bank/activation detail; only photonic pJ/bit figures

## Round 130 (R1-R7)
- Synopsys, What Designers Need to Know About HBM3: https://www.synopsys.com/designware-ip/technical-bulletin/hbm3-ip-dwtb.html (fetched: mandatory on-die ECC 272+32, ECS in self-refresh, RFM/ARFM row hammer)
- Semiconductor Engineering, Chiplet Interfaces Embrace Failures: https://semiengineering.com/chiplet-interfaces-embrace-failures/ (fetched: UCIe/HBM spare lanes, e-fuse repair, BIST)
- Intel Xeon 6 RAS Technical Paper: https://cdrdv2-public.intel.com/825951/Intel%20Xeon%206%20RAS%20Technical%20Paper%20June%2028%202024.pdf (title only)
- V1: SKU/X9-599HKX Run Sure "machine-check recovery, memory mirroring, and rank-sparing"; hub "inline ECC"; no scrub/poison/row hammer

## Round 131 (B4=U1+T1+F1)
- IEEE 802.15 TG4ab: https://grouper.ieee.org/groups/802/15/pub/TG4ab.html (fetched: scope ranging, sensing, narrowband assist)
- IEEE P802.15.4ab PAR extension (2025): https://mentor.ieee.org/802.15/dcn/25/15-25-0378-00-0000-p802-15-4ab-par-extension.pdf (title only)
- MacRumors, Apple's latest Macs and iPads have hidden Thread radio (Jun 2024): https://www.macrumors.com/2024/06/05/hidden-thread-macs-ipads/ (fetched)
- MacRumors, Apple adds Thread to iPhone 15 Pro: https://www.macrumors.com/2023/09/12/iphone-15-pro-thread-support (title only)
- V1: S1 "Wi-Fi 7, Bluetooth 6.2 and 5G cellular with SONAR presence sensing"; no UWB/NFC/Thread

## Round 132 (PH1)
- Micron LPDDR5X MT62F512M32D1 datasheet: https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7182/MT62F512M32D1.pdf (fetched: Table 16 IDD6 at 25 C typical -> 0.77 mW per 16 Gb package)
- Lexar LPDDR5X power guide: https://lexarenterprise.com/lpddr5x-power-consumption-guide/ (fetched; its 5-8 mW/GB conflicts with the datasheet, not used)
- Computerworld, Pixel 4 standby power: https://www.computerworld.com/article/3451983/pixel-4-standby-power.html (fetched: Pixel 3a 3 points overnight)
- V1: CPU/Darkmont Connected Standby "sub-2W"; SKU/P9-597DXL Supersaver 0.05W (display on)

## Round 133 (R2 MLO link parking)
- Cisco Meraki, Wi-Fi 7 (802.11be) Technical Guide: https://documentation.meraki.com/Wireless/Design_and_Configure/Architecture_and_Best_Practices/Wi-Fi_7_(802.11be)_Technical_Guide (fetched: STR and EMLSR implemented by most clients; EMLSR = less power)
- Comparison of STR and EMLSR Performance in Wi-Fi 7 MLO: https://arxiv.org/abs/2501.04149 (abstract fetched)
- V1: Tile/KillerS1 "Full MLO · simultaneous band aggregation"; Bluetooth "Power-Saving Default ... (−35% RX power vs. LLL sustained mode)"

## Round 134 (DSP3)
- intel-xe list, [v5 00/24] Plane Color Pipeline support for Intel platforms (Jul 2025): https://lists.freedesktop.org/archives/intel-xe/2025-July/087426.html (fetched: pre-CSC degamma, 3x4 CTM, post-CSC gamma, display ver 12/13+)
- Linux Color Pipeline API: https://docs.kernel.org/gpu/rfc/color_pipeline.html (title only)
- Microsoft DirectX blog, Auto Color Management: https://devblogs.microsoft.com/directx/auto-color-management (fetched: hardware accelerated, FP16, WDDM 3.0, Intel 12th Gen+)
- V1: SKU/U7-576HK "via BionzXR tone-mapping", "Unified Display Engine"; hub iDP 1.0 96-bit RGB+MCY

## Round 135 (CAM1)
- CNX Software, MIPI C-PHY v3.0 released with 18-wirestate encoding (May 2025): https://www.cnx-software.com/2025/05/09/mipi-c-phy-v3-0-released-with-18-wirestate-mode-encoding-increasing-the-per-lane-performance-by-up-to-35-percent/ (fetched: v2.1 18.3 Gbps, v3.0 24.9 Gbps)
- Qualcomm Snapdragon 8 Elite Gen 5 product brief: https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf (fetched: triple 20-bit AI-ISP, 48 MP triple ZSL, dual always-sensing ISPs)
- V1: no MIPI/CSI/C-PHY; IPU 8.2 "201MP"; hub "Sony USB-C/Thunderbolt plug-and-play"

## Round 136 (A5)
- DPDK 22.07, Driver for the Intel Dynamic Load Balancer (DLB2): https://doc.dpdk.org/guides-22.07/eventdevs/dlb2.html (fetched: domains, reorder buffers, atomic buffers, priorities, CoS)
- Intel, Proof Points of Intel DLB: https://www.intel.com/content/www/us/en/developer/articles/technical/proof-points-of-dynamic-load-balancer-dlb.html (fetched: qualitative only)
- V1: SKU/X9-599HKX DLB line; Technology/ThreadDirector fabric mux/demux + latency table

## Round 137 (A7)
- Apple Vision Pro technical specifications: https://www.apple.com/apple-vision-pro/specs (fetched: R1 12 ms photon-to-photon, 256 GB/s, paired with M5)
- Qualcomm Snapdragon XR2 Gen 2: https://www.qualcomm.com/products/mobile/snapdragon/xr-vr-ar/snapdragon-xr2-gen-2-platform (fetched: 10 concurrent cameras, 12 ms video see-through, dedicated XR acceleration blocks)
- V1: Tile/BionzXR VRV2 "predictive frame interpolation for head motion compensation"; hub XeLL Pro+ "hardware frame warp"

## Round 138 (CAM5)
- Google Store, Night Sight Video with Video Boost: https://store.google.com/intl/en/ideas/articles/night-sight-video/ (fetched: on-device Tensor denoise + cloud Video Boost)
- Qualcomm Snapdragon 8 Elite Gen 5 product brief (fetched r135): ultra-low-light 4K60 capture, 4K30 AI noise reduction
- V1: Tile/IPU "Per-Scene Denoising", "Multi-Band Noise Reduction", "on-die neural compute fabric", "Within 40ms of sensor readout"

## Round 139 (XB2)
- Phoronix, AV2 v1.0 Specification Released: https://phoronix.com/news/av2-1.0-specification-released (fetched: released late May 2026; HW support a while away)
- VESA display compression codecs: https://vesa.org/vesa-display-compression-codecs/ (fetched: DSC 3.75:1 @8 bpp 30-bit; VDC-M 5:1 @6 bpp 30-bit)
- V1: Sony/XCD-LED "AV2 / eDP2.5 / PCIe 6.0", Meridian; Eventide Tile/Display iDP 1.0 ~768 Gbps, 16K@1200Hz, 96-bit

## r140 H2 (LPDDR6-PIM)
- HotHardware, JEDEC LPDDR6 roadmap (Apr 2026): https://hothardware.com/news/jedec-lpddr6-roadmap-memory-centric-computing (fetched; "nearing the completion" of LPDDR6 PIM; no date). G.
- V1 Atom SKU pages: LPDDR6X-8600/9000/9400/9800/10200 (grep counts 20/22/23/26/4). G.
- Samsung ~70 % energy saving and per-bank 8x: vendor claims, not re-verified. A.

## r141 ST2 (near-storage filter / NVMe Computational Programs)
- Computer Weekly, "NVM Express boosts computational storage standards": https://www.computerweekly.com/news/366567258/NVM-Express-boosts-computational-storage-standards (fetched; CP + SLM command sets 23 Jan 2024; few suppliers, no interchangeability). G.
- UNH-IOL Computational Programs Conformance v24.0 (2025-07-29): https://www.iol.unh.edu/sites/default/files/testsuites/nvme/v24/UNH-IOL_Computational_Programs_Conformance_v24.0_2025.07.29.pdf (search result title only). G for existence.
- TechRadar Pro (16 Sep 2025), SmartSSD fate: https://www.techradar.com/pro/samsung-and-amd-made-a-revolutionary-ssd-together-then-it-was-left-to-wither-in-the-shadows-and-nobody-knows-exactly-why (fetched; SmartSSD nearly gone, ScaleFlux dropped CS, SNIA CS API flat). G.
- TechRadar, Phison NPU SSD: https://techradar.com/pro/phision-shows-off-a-new-ssd-design-with-its-own-npu-and-64gb-of-memory-which-it-says-can-cut-data-transfers-by-10-to-100-times (title only). A.
- V1: Tile/IO (PCIe 6.0 x4 ~24 GB/s; Tier 3 storage QoS), Tile/ZAM (~32 GB/s diagram), SKU/X9-599HKX (IAA filtering). G.

## r142 A4+PW2 (on-package 48 V + Intel GaN)
- SemiEngineering, "Breakthrough Thin GaN Chiplet Technology" (Intel Foundry, IEDM Dec 2025; page Apr 2026): https://semiengineering.com/breakthrough-thin-gan-chiplet-technology/ (fetched; 300 mm GaN-on-Si, 19 um, Si PMOS logic, 78 V blocking, 33 ps inverters; sponsored). G existence, A claims.
- All About Circuits, Vicor 48 V FPA Q&A (Jul 2026): https://allaboutcircuits.com/news/exclusive-powering-ai-processors-using-a-48-v-factorized-power-architecture (fetched; 64x lower I2R vs 6 V, 600 A multipliers, 5 A/mm2, <100 ns). Vendor, A.
- Electronic Design, Infineon vertical power modules: https://www.electronicdesign.com/technologies/power/video/55362417/electronic-design-infineon-unveils-vertical-power-modules-to-supply-ai-silicon (title only). A.
- v2-docs (read-only): docs/v2/intel/foveros-2/PROPOSED-TECHNOLOGIES.md #5 Deep-stack power spine (SC 2:1 1.4 -> 0.7 V, 85 % assumed, TSV 2.5 A/mm2).
- V1: PowerVia 1.5/2.0 on node pages; SKU/U7-576HK AFFINITY table (Unleashed 300 W, power-delivery dock; V8 HB external PSU). G.

## r143 DSP1 (phone panel link)
- VESA, eDP 1.5 published (27 Oct 2021): https://vesa.org/?p=42700 (fetched; enhanced Panel Replay, PSR, link-off in vblank). G.
- MIPI DSI-2 spec page: https://mipi.org/specifications/dsi-2 (fetched; v2.2 Jul 2024, C-PHY/D-PHY/A-PHY, >6 Gpixel/s, DSC + VDC-M, VRR). G.
- V1: SKU/A3-533U Display Engine (iDP 1.0 5,120x2,880 @ 240 Hz, eDP 1.6, DP 2.1b, HDMI 2.2, DSC 1.2a); 0 MIPI/DSI hits. G.
- DP/eDP 1/2/4-lane model and HBR3 8.1 Gbps per lane: standard DP knowledge, not re-fetched. G.

## r144 P4 (UCIe partner-chiplet port)
- ServeTheHome, "UCIe 3.0 spec released" (5 Aug 2025): https://www.servethehome.com/ucie-3-0-spec-released-with-big-speed-up-for-chiplets/ (fetched; 48/64 GT/s, manageability framework, open-drain event pins, runtime recalibration). G.
- Business Wire, UCIe Consortium 3.0 release: https://www.businesswire.com/news/home/20250805909613/en/UCIe-Consortium-Introduces-3.0-Specification-With-64-GTs-Performance-and-Enhanced-Manageability (search result). G.
- Intel Foundry Chiplet Alliance: https://www.intel.com/content/www/us/en/foundry/accelerator/chiplet-alliance.html (fetched; interoperable + secure chiplets; members not in text). G existence.
- v2-docs (read-only): docs/v2/intel/nodes/14A-E/tech-roster.md ("UCIe 1.1 at 48G ... Klangkerne and PSM interconnect to the photonic base"; Cadence 18A IP source).
- V1: 0 hits for UCIe / chiplet / partner chiplet. G.

## r145 D2 (compressed 2DKR layer surfaces)
- Arm Frame Buffer Compression: https://www.arm.com/technologies/graphics-technologies/arm-frame-buffer-compression (fetched; lossless, "up to 50 percent" bandwidth/power). Vendor, A.
- Linux kernel AFBC docs: https://docs.kernel.org/7.1/gpu/afbc.html (fetched; DRM format modifiers, producer/consumer agreement, YTR, canonical formats). G.
- Kept floorplan: /mnt/project-files/eventide-floorplan/out/round12/areas.md (2DKR 10.8 mm2: 16 layer pipes with decompress 4.5; FB compression enc/dec 0.6). Read-only.
- V1: 0 hits framebuffer/surface compression; QAT lossless (Xeon SKUs), VRV2 link compression (Tile/Display). G.

## r146 A1 (Xeon accelerator home)
- Hot Chips 2023, Intel Gianos, Granite Rapids/Sierra Forest platform: https://hc2023.hotchips.org/assets/program/conference/day1/Platforms/HC2023.Intel.Gianos.v7.pdf (fetched; DSA/IAA/QAT/DLB on the I/O die, slide 11; compute die Intel 3). G. I/O die node (Intel 7) not in deck: A.
- V1: X7/X9 SKU pages (QAT, DLB, IAA, DSA text). G.
- Kept rules: Francis node rule (floorplan memory, Dec 15); r136 A5 DLB in TD tile; r141 ST2a inline IAA filter slice.

## r147 C3 (photonic external I/O)
- Futurum, Lightmatter + Flex 204.8 Tbps CPO tray (13 Oct 2026): https://futurumgroup.com/insights/lightmatter-and-flex-bring-2048-tbps-co-packaged-optics-into-open-racks/ (fetched; validation platform; production sampling 2027). G.
- DCD, Passage L20 + vClick (12 Mar 2026): https://www.datacenterdynamics.com/en/news/lightmatter-unveils-passage-l20-photonic-interconnect-announces-vclick-optics-offering-for-high-volume-cpo-manufacturing/ (fetched; 6.4 Tbps NPO/OBO, sampling late 2026; detachable FAU). G.
- Business Wire, L200 announcement (31 Mar 2025): https://www.businesswire.com/news/home/20250331315231/en/Lightmatter-Announces-Passage-L200-the-Fastest-Co-Packaged-Optics-for-AI (r18). G.
- v2-docs (read-only): docs/v2/intel/foveros-2/PROPOSED-TECHNOLOGIES.md (external laser module, light in), DECISIONS.md P4, P10.
- V1: 0 hits for co-packaged / optical port / external optical. G.

## r148 A8 (high-speed Ethernet)
- ServeTheHome, "New Intel E610 NICs shown for low power 10GBASE-T and 2.5GbE" (5 Jul 2025): https://www.servethehome.com/new-intel-e610-nics-shown-for-low-power-10gbase-t-and-2-5gbe/ (fetched; XT2 5.1 W dual 10GBASE-T, IT4 7.2 W typ). G.
- Intel newsroom, E610/E830 launch (Feb 2025): https://newsroom.intel.com/data-center/intel-unveils-high-performance-power-efficient-ethernet-solutions (search result). G existence.
- V1: hub + Tile/IO (Intel 2.5GbE, 802.3bz, x1 PCIe Gen 3; TB6 160/240 Gbps); 0 hits 10GbE/25GbE/RDMA/RoCE. G.

## r149 consolidation
- No new external sources. Cross-checked: round35/45-TILE-TECH-DEDUPE.md addendum (A4 chain 94.6 %, 115 W, 98.6 C), round37/47-QUESTIONS-FOR-FRANCIS.md (Q3, Q4, Q7, Q10, Q11, Q18), round31/41 + round78/83 (judgment-based top 5).

## r150 TH2 second pass
- TI TPS536C9T product page: https://www.ti.com/product/TPS536C9T (fetched; VR14 SVID, multi-slope IMON calibration; no public accuracy figure, datasheet NDA). G for features; accuracy stays A.
- TI TPS546C25 datasheet section: https://www.ti.com/document-viewer/lit/html/SLVSI25/GUID-B5E87152-3654-404F-9CB4-D8D2E82304D5 (fetched; READ_IOUT equation, 95 us update; accuracy not in fetched text). A.
- 1-D die/TIM resistances: own calculation (Si k 130, LM TIM 25 um k 20 + 0.75e-6 contact; A). ZAM power from floorplan round 14 (410 W at 42 TB/s).

## r151 XB6 second pass
- SoundGuys, vivo TWS 5 Pro Wi-Fi earbuds (1 Jul 2026): https://www.soundguys.com/vivo-tws-5-pro-wi-fi-earbuds-159365/ (fetched; 4.6 Mb/s 96/24 lossless, 42 ms low-latency mode, 11 h BT vs 5 h Wi-Fi). G.
- Android Authority, Qualcomm XPAN update (7 May 2026): https://androidauthority.com/qualcomm-xpan-update-2026-3663562/ (fetched; no new products named; power parity claim; no latency figure). G/A.
- V1/NewGen: BangOlufsen/wH105 (Wi-Fi 7 Direct 96/24 sub-2 ms; battery 62/48/38 h). Canon.

## r152 B1 second pass
- HotHardware, x86 EAG first-year update (14 Oct 2025): https://hothardware.com/news/amd-and-intel-reflect-on-1st-year-of-x86-ecosystem-alliance-and-whats-next (fetched; ChkTag = x86 memory tagging, needs HW, backward-compatible; no granule/width/timeline). G/A.
- ServeTheHome DDR6 preview (Nov 2026): https://www.servethehome.com/jedec-previews-ddr6-memory-standard-2-35x-more-bandwidth-44-narrower-dimms?type=Enterprise (fetched; "multiple ECC implementations", 96-bit; no metadata layout). G.
- Intel ChkTag blog (redirected, not retrieved) and Phoronix LAM/ChkTag (fetch failed): noted, not used.

## r153 MF4 second pass
- arXiv 2409.05584, "Impact of external magnetic fields on STT-MRAM": https://arxiv.org/pdf/2409.05584 (fetched; standby up to a few hundred mT; write errors from a few tens to ~100 mT; Toggle MRAM 2.5-15 mT). G.
- Dock magnet field: own on-axis cylinder-magnet calculation (Br 1.3 T, 10 mm dia, 3 mm thick; A).

## r154 AUD1 second pass
- Cadence Tensilica HiFi DSP family product brief: https://www.cadence.com/en_US/home/resources/product-briefs/tensilica-hifi-dsp-family-pb.html (fetched; MACs/cycle table; no energy figures). G for MACs/cycle.
- Ceva-BX1 audio DSP IP (Design & Reuse): https://design-reuse.com/sip/modern-audio-dsp-designed-for-battery-operated-high-performance-audio-and-voice-applications-ip-47462 (fetched; no public power data). Noted.
- Break-even pJ/MAC: own calculation from r98 upper MAC rates and the 0.18 W LPE-core figure (r57/r98).

## r155 ST4+ST5 second pass
- NIST SP 800-88 Rev. 2 FAQ (dated 16 Jul 2026): https://csrc.nist.gov/files/pubs/sp/800/88/r2/final/docs/sp800-88r2-faq.pdf (fetched; CE = Purge under conditions: FIPS 140, no prior plaintext, >=128-bit, zeroize all target keys, verification + validation). G.
- NIST SP 800-88r2 final page: https://csrc.nist.gov/pubs/sp/800/88/r2/final (search result). G.
- Rambus ICE-IP-338: https://www.rambus.com/security/inline-memory-encryption/ice-ip-338/ (fetched; AES-XTS/GCM, 50 Gbps-2 Tbps, inline disk encryption; no area/power). G throughput.

## r156 DBG1 second pass
- Qualcomm US 11,625,064 B2 (granted 11 Apr 2023), sleep-clock-edge global counter sync in a chiplet system: https://patents.google.com/patent/US11625064 (fetched; skew <=2 XO cycles, some <1 cycle ~52 ns; purpose: chiplet timestamps + debug traces). G.
- Tile-tech dossier 20-foveros-2-fabric.md F3 Comb Clock (PROPOSED, medium) - read-only.
- v2-docs foveros-2/*.md: 0 timestamp hits (read-only git show).

## r157 A3+MF1 second pass
- SemiEngineering, "Silent Data Errors Redefine Test Coverage And Fleet Maintenance Strategies" (10 Sep 2026): https://semiengineering.com/silent-data-errors-redefine-test-coverage-and-fleet-maintenance-strategies/ (fetched; ~1/1000 servers, 80 % time-0 escapes, Intel 1.2 M CPUs: 5 % of tests catch ~50 %, >70 % caught by one test). G.

## r158 PW5+PH5 second pass
- EV-blog R_int vs temperature chart: https://ansh-bohrey.github.io/EV-blog/assets/bms-concepts/rint-temperature-chart.html (fetched; −20 °C 3-5× vs 25 °C; uncited -> A, secondary).
- Honor battery buying guide: https://www.honor.com/uk/shop/buying-guide/best-phone-battery-features-for-you/ (fetched; Si-C, −20 °C charging, 11 min video at 10 % SoC, Magic6 Pro). G (vendor claim).
- V1 SilCa cold lines: local grep (read-only).

## r159 second-pass summary
- No new sources; it collects r150-r158 entries above.

## r160 G1 second pass
- Broadcom BCM4778 PB: https://docs.broadcom.com/doc/4778-PB1 (fetched; 7 nm, 2.4x2.7 mm FCBGA, integrated SMPS; no mW, no die area). G (package bound).
- Qualcomm OnQ 10 Jun 2026 quad-frequency GNSS: https://www.qualcomm.com/news/onq/2026/06/quad-frequency-gnss-location-accuracy (fetched; X105 L1/L2/L5/L6, -25 % GNSS power). G.
- V1 Intel/Eventide/** GNSS/GPS/L5/UWB grep: 0 hits.

## r161 A2 second pass
- ST ISPU presentation: https://www.st.com/content/dam/st-developer-zone/st-edge-ai-suite/edge-ai-explained/pdf/presentation-intelligent-sensor-processing-unit.pdf (fetched; 6-axis fusion 226 µA, 9-axis 370-380 µA, events 4-27 µA, 8 kGE core). G.
- Mouser LSM6DSO16IS: https://www.mouser.in/new/stmicroelectronics/stm-lsm6dso16is-inemo-inertial-module/ (fetched; 0.59/0.46 mA combo). G.
- V1 Intel/Eventide/** sensor hub/ISH/IMU/fusion/batching grep: 0 hits.

## r162 A9 second pass
- CybersecurityNews X230 webcam LED bypass (Nov 2024): https://cybersecuritynews.com/hackers-can-access-laptop-webcams/ (fetched; LED on separate GPIO; firmware rewritable over USB). G.
- Yanko Design Librem 16 (Aug 2026): https://www.yankodesign.com/2026/08/08/most-laptops-mute-your-camera-in-software-this-one-cuts-the-wire/ (fetched; camera+mic electrically disconnected). G.
- Schneier Mar 2026: https://www.schneier.com/blog/archives/2026/03/apples-camera-indicator-lights.html (search result only).
- V1 Intel/Eventide/** kill switch/shutter/indicator/overlay grep: 0 hits.

## r163 TH4 second pass
- Siemens TNR/PR article: https://community.sw.siemens.com/articles/en_US/Knowledge/tone-to-noise-ratio-and-prominence-ratio (fetched; TNR >= 8 dB / PR >= 9 dB prominent at >= 1 kHz). G.
- ECMA-418-1 3rd ed. Dec 2024 PDF: search result only (not fetched).
- V1 Intel/Eventide/** fan-noise/Noctua/dBA grep: 0 hits; no Noctua page in repo.

## r164 P1 second pass
- CAST AES-GCM ASIC brief: https://www.cast-inc.com/pdfs/cast_aes-gcm-brief-asic.pdf (fetched; 7 nm: S 11.4 k gates 2.9 Gbps, F 27.6 k 19.8 Gbps, X 258 k 218 Gbps; pre-layout). G.
- Gate-to-mm² factor ~0.085 µm²/GE (N7, 70 % util): A.

## r165 ranks 11-15 second-pass summary
- No new sources (collects r160-r164).

## r166 PH1-Z second pass
- Micron 200b auto LPDDR4/4X datasheet Rev. F 12/2020 (MT53E1G32D2FW): https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7180/MT53E1G32D2FW.pdf (downloaded + pdftotext; Table 32 MR4 OP[2:0] 4x/2x/1x/0.5x/0.25x with note 1 "longer (2x, 4x) refresh interval at lower temperatures"; Table 10 LPDDR4X IDD6: 25 C typ 0.40/0.90 mA identical full vs 1/8 array, 95 C max VDD2 28 vs 10 mA). G.
- Kept elementalist/targets.md 06E-M cells + 06E base-die periphery + "never gated" (read-only git show origin/v2-docs).

## r167 D1 second pass
- Tom's Hardware LG 1 Hz LCD (23 Mar 2026): https://www.tomshardware.com/laptops/lg-produces-the-worlds-first-mass-production-lcd-laptop-display-capable-of-1-hz-to-save-power-oled-version-arriving-in-2027 (fetched; 1-120 Hz oxide LCD, content-change detection, 48 % claim, OLED 2027, Dell OLED 20-120 Hz). G.
- Tom's Hardware XPS 14 battery: https://www.tomshardware.com/laptops/1hz-laptop-display-reportedly-helps-deliver-outstanding-43-hour-battery-life-on-the-xps-14-during-web-browser-use-beats-the-m5-macbook-air-by-more-than-28-hours-in-the-same-test (fetched; 43 h 03 m browsing, 70 Wh, 150 nits). G.

## r168 AUD2 second pass
- TI SLYP715: https://ti.com/lit/pdf/SLYP715 (fetched; "doubles SPL from small speakers", bass extension; no dB). G existence / A magnitude.
- TI SSZT848: https://ti.com/document-viewer/lit/html/SSZT848 (fetched; title/date only).

## r169 CAM3-4 second pass
- Sony Xperia 1 VII help guide PDF: https://helpguide.sony.net/mobile/xperia-1m7/v1/en/print.pdf (downloaded; "S-Cinetone for mobile"; 0 S-Log/S-Gamut/LUT hits). G.
- Samsung Newsroom UK 9 Mar 2026 APV S26 Ultra: https://news.samsung.com/uk/for-creators-by-creators-samsungs-pro-grade-apv-codec-supported-on-galaxy-s26-ultra (fetched; Qualcomm co-dev, 8K30, APV HDR/Log, 422 HQ/LQ, -10 % storage). G.

## r170 P2 second pass
- Whispering Pixels, arXiv 2401.08881: https://arxiv.org/html/2401.08881v1 (fetched; uninitialised GPU registers leak on Apple/NVIDIA/Qualcomm; 16/256 pixels per kernel; firmware register clear). G.
- NC State GATEBLEED (8 Oct 2025): https://news.ncsu.edu/2025/10/ai-privacy-hardware-vulnerability/ (fetched; AMX power-gating timing side channel; MICRO 2025). G.

## r171 ranks 16-21 second-pass summary
- No new sources (collects r166-r170).

## r172 PH2 second pass
- StorageNewsletter 30 Mar 2026: https://www.storagenewsletter.com/2026/03/30/updated-jedec-universal-flash-storage-ufs-and-memory-interface-standards/ (fetched; JESD220H UFS 5.0, JESD223G UFSHCI 5.0, inline hashing, 10.8 GB/s, 46.6 Gb/s/lane). G.
- Embedded Computing Design 26 Jun 2026: https://embeddedcomputing.com/technology/storage/advancing-flash-memory-performance-for-the-edge-ai-era (fetched; inline hashing in host controller interface). G.
- JEDEC press release: fetch failed (server error).

## r173 ST3 second pass
- Samsung 9100 PRO datasheet Rev. 2.0: https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_9100_PRO_Datasheet_Rev.2.0.pdf (downloaded; active avg write 7.2/7.9/8.2/8.8 W). G.

## r174 B5 second pass
- 1GLOBAL 7 Jan 2026: https://www.1global.com/blog/mobile-operators/isim-and-the-future-of-connected-devices (fetched; vendor-biased; ~0.8 M iSIM devices 2024; eUICC ~5x5 mm; no consumer phone named). A/G-context.
- GSMA iSIM page: fetch failed (client error).

## r175 PH3+TH3 second pass
- UL IEC 62368-1 touch-temp tech brief (2010): https://japan.ul.com/wp-content/uploads/sites/27/2014/06/1_techbrief_touchtemp.pdf (downloaded; TS1 >1 min 48/48 C, 10 s-1 min 51/60, 1-10 s 60/77, <1 s 70/94 metal/plastic; TS2 = TS1+10 K). G.
- IEC 62368-1:2018 iTeh sample PDF (downloaded; contents only).

## r176 summary + open questions
- No new sources (collects r172-r175; questions list r150-r175).

## r177 ST1b second pass
- CAST LZ4/Snappy-D ASIC brief: https://www.cast-inc.com/pdfs/cast_lz4snp-d-brief-asic.pdf-2 (fetched; 7 nm 500 MHz, 42.6 k gates + 549 kbit for 64-bit LZ4, 7.8 B/clk). G.
- CAST ZipAccel-D ASIC brief: https://www.cast-inc.com/pdfs/cast_zipaccel-d-brief-asic.pdf (fetched; <200 k gates, ~3 B/clk at 40 nm). G.

## r178 D4 second pass
- IEEE Access 2020 Peripheral Dimming: https://doaj.org/article/c52f3ddf76ec47509307b943226319b3 (fetched abstract; up to 34.4 % OLED power). G.
- MDPI Electronics 10(16):1896 (2021): https://mdpi.com/2079-9292/10/16/1896 (fetched; threshold 0.39 %/deg, 0.3-0.5; mean 11.5 % saving; LCD greyscale caveat). G.

## r179 (R1)
- Xu et al., "Understanding Operational 5G..." (SIGCOMM 2020), https://www.cs.princeton.edu/courses/archive/spring21/cos563/papers/5G_measurement.pdf. Fetched OK. Used: NSA ~20 s tail vs ~10 s 4G; 1.67x short-burst energy. The power table did not extract, so it is not used.

## r180 (C1+H4)
- NVIDIA Dynamo KVBM overview, https://docs.nvidia.com/dynamo/v1.4.0/knowledge-base/modular-components/kvbm/overview. Fetched (stored copy Dec 10 2026). Used: write-through, tier list. It gives no numbers.
- NVIDIA blog "How to Reduce KV Cache Bottlenecks with NVIDIA Dynamo" (Sep 18 2025), https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo. Fetched. Used: Vast 35 GB/s to one H100; WEKA 270 GB/s across 8 H100s; the "offload pays when..." condition. TTFT is given without a multiplier.

## r181 (XB4)
- Adobe DNG SDK dng_tag_values.h (AOSP mirror), https://android.googlesource.com/platform/external/dng_sdk/+/e26fa7d/source/dng_tag_values.h. Fetched. Used: ColorKeyCode Red 0 ... Yellow 5, White 6. No plane-cap constant in this file.
- awaresystems CFAPlaneColor tag page. Fetched. Default 0,1,2 (RGB); count = ColorPlanes; no stated maximum. Not relied on.

## r182 (PW3+PW4)
- Notebookcheck, "All-scenario bypass charging coming to select OnePlus and Oppo devices" (Dec 8 2025), https://www.notebookcheck.net/All-scenario-bypass-charging-coming-to-select-OnePlus-and-Oppo-devices.1180580.0.html. Fetched. The page also carries an odd "Update: 2026-10-5" date.
- ASUS ROG, "How to extend the battery life of your ROG Ally", https://rog.asus.com/lk/articles/guides/how-to-extend-the-battery-life-of-your-rog-ally/. Fetched; the tool paraphrased it, so it is not quoted verbatim.

## r183 (B6=AUD3)
- AOSP, "UX foundation for haptic framework", https://source.android.com/docs/core/interaction/haptics/haptics-ux-foundation. Fetched (stored copy Dec 12 2026). Used: haptic channels as extra audio channels, HAPTIC_A|B, Vibrator HAL external control, 150 Hz / 300 Hz / Q 8 and 4.
- Android HapticGenerator reference page. Fetched, but only navigation came back, so it is not used.

## r184 (P3)
- Phoronix, "Linux 7.1 To Prevent Intel NPUs From Being Exhausted By Single Programs" (Mar 5 2026), https://phoronix.com/news/intel-npu-restrictions-linux-71. Fetched. Used: 64/127 non-root, 128/255 root, and the DoS rationale. No HWS or preemption detail.

## r185 (H1)
- BEP Research, "The Bandwidth Tax", https://newsletter.bepresearch.com/p/the-bandwidth-tax. Fetched (stored copy Nov 30 2026). Used: HBM3 interface 0.29 pJ/bit (Chae ISSCC 2023), host PHY 0.5 pJ/bit (Mehta VLSID 2025); HBM4 relative efficiency claims. No activation breakdown.
- The Register, SK hynix HBM4 mass production (Sep 12 2025), https://tollbit.theregister.com/2025/09/12/sk_hynix_hbm4_mass_production. Fetched. Used: 2,048 I/O, 10 Gb/s, >40 % efficiency.
- HBM3E ~3.5-4 pJ/bit full access: rule of thumb, NOT re-sourced (A).

## r186 (R1-R7 + R8)
- Olgun et al. (SAFARI), "Understanding the Security Benefits and Overheads of Emerging Industry Solutions to DRAM Read Disturbance", https://arxiv.org/html/2406.19094v3. Fetched (stored copy Oct 23 2026). Used: PRAC description and overheads at NRH 1K/128/64/20.
- PRACtical (arXiv 2507.18581): title only, not fetched.

## r187 (PW1)
- Notebookcheck, "USB-C or barrel connector? Why some laptops in 2026 still rely on two charging ports" (Jun 18 2026), https://www.notebookcheck.net/USB-C-or-barrel-connector-Why-some-laptops-in-2026-still-rely-on-two-charging-ports.1324356.0.html. Fetched; paraphrased.
- Razer Insider thread, https://insider.razer.com/systems-14/330w-100w-100w-charging-razer-blade-18-63543. Fetched. It has 0 replies and is not used as evidence.

## r188 (B4)
- BusinessWire, FiRa Consortium 802.15.4ab specification update (Oct 21 2025), https://www.businesswire.com/news/home/20251021063989/en. Fetched (stored copy Oct 31 2026). Used: "forthcoming", "backward compatibility", "sensing capabilities".
- FiRa release PDF (Sep 2025), https://www.firaconsortium.org/sites/default/files/2025-09/FiRa%20IEEE%20802.15.4ab%20Release%20-%20Final.pdf. Fetched. Same wording; it has no date in the body.

## r189 (DSP3)
- B&H Explora, "Sony's 2026 BRAVIA TVs & TRIO Soundbar Deliver True RGB & Immersive Sound", https://www.bhphotovideo.com/explora/node/128291. Fetched (stored copy, undated). Used: "upscale older sources to near-4K quality"; True RGB independent R/G/B LEDs. Retailer source, so treat as marketing.

## r190 (CAM1)
- "An 18.24-Gb/s, 0.93-pJ/bit Receiver With an Input-Level-Sensing CDR Using Clock-Embedded C-PHY Signaling Over Trio Wires", IEEE (Xplore 9684018; catalogue https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2631958493). Title figures only; the full text was not fetched.

## r191 (A5)
- Sanchez, Yoo, Kozyrakis, "Flexible Architectural Support for Fine-Grain Scheduling" (ASPLOS 2010), https://web.stanford.edu/~kozyraki/publication/2010-adm-asplos. Fetched; abstract paraphrased by the tool. Used: matches Carbon, up to 70 % better with tailored policy, tens to hundreds of cores.

## r192 (A7)
- Suleiman et al., "Navion: A 2mW Fully Integrated Real-Time Visual-Inertial Odometry Accelerator for Autonomous Navigation of Nano Drones" (JSSC 2019), https://arxiv.org/html/1809.05780. Fetched. Used: 65 nm, 2 M gates, 854 kB SRAM, 2/24 mW, 752x480, IMU up to 52 kHz, 0.28 % error. Die area is not stated on the page.

## r193 (CAM5)
- CVPR 2026 poster 37087, "Efficient Real-Time Raw-to-Raw Denoising for Extreme Low-Light Ultra HD Video on Mobile Devices", https://cvpr.thecvf.com/virtual/2026/poster/37087. Fetched (abstract). Used: UHD 4K/8K, <1 lx, <33 ms, <250 mA at 30 fps.
- PocketDVDNet, https://arxiv.org/html/2601.16780. Fetched. Used: 0.65 M vs 2.48 M parameters, 30 % faster, 480p runtimes. No GMACs given.

## r194 (C7)
- DQ India, "CEA-Leti scales ferroelectric RAM to 22nm node..." (Jun 17 2026, VLSI 2026), https://www.dqindia.com/semiconductors/cea-leti-scales-ferroelectric-ram-to-22nm-node-unlocking-denser-more-efficient-memory-for-edge-ai-12042136. Fetched. Used: 22 nm, two BEOL schemes, 0.047 µm2 at 1.3 V, 2.5x smaller than SRAM, wake-up-free, ~80 % o-phase. No endurance or retention figure given.

## r195 (XB2)
- Design & Reuse, "Chips&Media Completes Development of Next-Gen AV2 HW Decoder IP" (May 12 2026), https://www.design-reuse.com/news/202530501-chips-media-completes-development-of-next-gen-av2-hw-decoder-ip/. Fetched. Used: 4K@240 / 8K@60 example targets, RTL May 2026, no encoder mentioned.
- TechPowerUp "YouTube sets early 2027 target for AV2 streams" (Oct 2026): fetch blocked by robots.txt, so only the listing title is used, as context.

## r196 (H2)
- EE Times Japan, "LPDDR6、データセンターにも活路:LPDDR6-PIMの規格も完成間近" (Jun 5 2026), https://eetimes.itmedia.co.jp/ee/spv/2606/05/news079.html. Fetched; summarised in English by the tool. Used: "nearly complete", JC-42.6 chair/vice-chair statements, no PIM figures.
- HPCwire JEDEC LPDDR6 roadmap: fetch failed (client error), not used.

## r197 (A4+PW2)
- Princeton, "MSC-PoL" 48-to-1-V 450 A VRM (TPEL; TechRxiv Feb 2023), https://oar.princeton.edu/bitstream/88435/pr1cr5nc4t/1/TPEL_MSC-PoL.pdf. Fetched (abstract). Used: 91.7 % peak, 85.8 % full load, 621-724 W/in3.
- IBM "94.7% ... 48V-to-1V/3.3V hybrid converter": research.ibm.com 404, so the title is from the search listing only.

## r198 (P4)
- UCIe Consortium, "Chiplet Summit 2026: UCIe momentum across a growing ecosystem" (Mar 5 2026), https://www.uciexpress.org/post/chiplet-summit-2026-ucie-momentum-across-a-growing-ecosystem. Fetched (stored copy Dec 15 2026). Used: first live UCIe-S interop demo (Intel + Cadence, Cameron Creek, 16G PHY); UCIe 3.0 award; named members.
- Alphawave "Intel and Alphawave Semi demonstrate UCIe interoperability": redirected to qualcomm.com, not followed, not used.

## r199 (DSP1)
- VESA Taipei Workshop deck (Oct 2025), https://vesa.org/wp-content/uploads/2025/10/VESA-Taipei-Workshop_Oct-2025.pdf. Fetched (first 100k of 108k characters). Used: eDP 2.0 v1.0 published Sep 2024 (DP 2.1 based, UHBR10/13.5/20); ~95 % notebook penetration, high-end tablets, automotive; phones only via DP Alt Mode.

## r200 (ST2)
- HWBusters, "Phison's computational SSD puts an NPU and 64GB of memory right next to the NAND" (Nov 21 2026), https://hwbusters.com/news/phisons-computational-ssd-puts-an-npu-and-64gb-of-memory-right-next-to-the-nand/. Fetched. Used: 36,800 DMIPS, 64 GB at 130 GB/s, frameworks, 10-100x claim, concept stage.

## r201 (A1)
- Intel Xeon 6 product brief (Feb 2025), https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2025-02/xeon-6-granite-rapids-product-brief.pdf. Fetched (stored copy Dec 15 2026; paraphrased). Used: DSA 2.0 2x throughput + transforms; IAA 2.0 improved bandwidth. No counts or enablement given.

## Round 202 (C3)
- Lightmatter L200 press release (BusinessWire, 2025-03-31): https://www.businesswire.com/news/home/20250331315231/en/Lightmatter-Announces-Passage-L200-the-Fastest-Co-Packaged-Optics-for-AI
- The Register 2025-04-01: https://www.theregister.com/2025/04/01/lightmatter_photonics_passage/
- Counterpoint, Lightmatter joins NVLink Fusion: https://counterpointresearch.com/cn/insights/lightmatter-joins-nvlink-fusion-club

## Round 203 (D2)
- Linux kernel AFBC doc (v7.4-rc2): https://www.kernel.org/doc/html/v7.4-rc2/gpu/afbc.html
- Arm AFBC overview: https://www.arm.com/technologies/graphics-technologies/arm-frame-buffer-compression

## Round 204 (A8)
- Intel newsroom, E830/E610 launch: https://newsroom.intel.com/data-center/intel-unveils-high-performance-power-efficient-ethernet-solutions
- Intel E830 product brief: https://cdrdv2-public.intel.com/789775/Intel%20Ethernet%20Controller%20E830%20Product%20Brief.pdf
- Mouser E830-CQDA2 listing: https://www.mouser.com/new/intel/intel-e830-cqda2-network-adapters/

## Round 205 (B1 third pass)
- LWN, "x86: Simplifying LAM": https://lwn.net/Articles/1059658/
- LKML v2 1/4 "Shorten the default LAM tag width" (2026-02-24): https://lkml.org/lkml/2026/2/24/1142

## Round 206 (TH2 third pass)
- ISSCC 2026 21.4, Toth and Makinwa, Crossref record: https://api.crossref.org/works/10.1109%2FISSCC49663.2026.11409074
- TU Delft repository record: https://repository.tudelft.nl/record/uuid:8fc175fc-bc1c-4af2-9102-53cdd4d021c2

## Round 207 (MF4 third pass)
- Seoul Economic Daily, Samsung 5 nm MRAM cell (2026-06-12): https://en.sedaily.com/finance/2026/06/12/samsung-builds-early-lead-in-dream-memory-achieves-world

## Round 208 (AUD1 third pass)
- Cadence HiFi 1 white paper: https://www.cadence.com/en_US/home/resources/white-papers/hifi-1-an-ultra-low-energ-dsp-for-tws-bluetooth-headset-and-always-on-applications-wp.html
- arXiv 2509.07051 (KWS on STM32, no per-MAC energy): https://arxiv.org/abs/2509.07051

## Round 209 (TH1=T4 third pass)
- Igor's Lab, Blackwell hotspot IBHE estimation + register findings: https://www.igorslab.de/en/blackwell-hotspot-ibhe-estimation-register-findings-download-nvidia-question/

## Round 210 (ST4+ST5 third pass)
- HW Cooling, Windows 11 hardware disk encryption on Panther Lake: https://www.hwcooling.net/en/windows-11-introduces-hardware-disk-encryption-with-panther-lake-chips/
- Microsoft announcement (Windows IT Pro blog): https://techcommunity.microsoft.com/blog/windows-itpro-blog/announcing-hardware-accelerated-bitlocker/4474609

## Round 211 (DBG1 third pass)
- Synopsys, UCIe 3.0 IP blog: https://www.synopsys.com/blogs/chip-design/ucie-3-0-chiplet-ip-solutions.html

## Round 212 (XB6 third pass)
- Samsung Research, IEEE 802.11bn UHR (Wi-Fi 8): https://research.samsung.com/blog/IEEE-802-11bn-Ultra-High-Reliability-UHR-Wi-Fi-8

## Round 213 (A3+MF1 third pass)
- Phoronix, Intel BFF driver for aging silicon / stuck bits (2026-08-26): https://phoronix.com/news/Intel-BFF-Driver-Stuck-Bits
- Linux kernel IFS doc (latest): https://kernel.org/doc/html/latest/arch/x86/ifs.html

## Round 214 (PW5+PH5 third pass)
- Novak and Mikolasek, Measurement Science Review 2026: https://reference-global.com/article/10.2478/msr-2026-0040
- AAU, Batteries 11 (2025) EIS on NCR18650GA: https://vbn.aau.dk/ws/files/813599395/batteries-11-00011.pdf

## Round 215 (G1 third pass)
- European GNSS Service Centre, "What is Galileo HAS?": https://www.gsc-europa.eu/node/7066

## Round 216 (A2 third pass)
- Phoronix, HP Panther Lake ISH firmware (2026-05-22): https://phoronix.com/news/hp-panther-lake-ish-firmware
- Phoronix, Dell XPS Panther Lake ISH firmware: https://phoronix.com/news/dell-xps-ptl-firmware-intel-ish
- Linux kernel ISH doc: https://kernel.org/doc/html/latest/hid/intel-ish-hid.html

## Round 217 (A9 third pass)
- Schneier, "Apple's Camera Indicator Lights" (2026-03-30), now fetched: https://www.schneier.com/blog/archives/2026/03/apples-camera-indicator-lights.html

## Round 218 (TH4 third pass)
- Notebookcheck, Noctua engineer on fan design limits (2025-08-05): https://www.notebookcheck.net/Noctua-s-attempt-to-make-the-perfect-fan-Noctua-engineer-outlines-limitations-in-current-fan-design.1078972.0.html

## Round 219 (P1 third pass)
- Keysight, DRAM interposer attacks on confidential computing (2025-10-22): https://www.keysight.com/blogs/en/tech/nwvs/2025/10/22/security-highlight-dram-interposer-attacks-on-confidential-computing
- The Hacker News, Battering RAM: https://thehackernews.com/2025/10/50-battering-ram-attack-breaks-intel.html

## Round 220 (D1 third pass)
- Yahoo Tech, BOE + Intel IIDT 2.0 "Winning Display 1Hz": https://tech.yahoo.com/computing/articles/boe-intels-ai-display-tech-111416720.html
- Intel Core Series 3 datasheet, display power-saving technologies (TOC): https://edc.intel.com/content/www/us/en/design/platforms/core-processor-series-3-datasheet-volume-1-of-2/display-power-savings-technologies/

## Round 221 (AUD2 third pass)
- Cirrus Logic, laptop audio smart amplifiers: https://cirrus.com/products/audio/boosted-amplifiers/laptop-audio
- TI SSZT700 (body not captured): https://ti.com/document-viewer/lit/html/SSZT700

## Round 222 (CAM3-4 third pass)
- Sony Xperia 1 VIII help guide (PDF, text-searched): https://helpguide.sony.net/mobile/xperia-1m8/v1/en/print.pdf

## Round 223 (PH1-Z third pass)
- JEDEC LPDDR6 release (Business Wire, 2025-07-09): https://www.businesswire.com/news/home/20250709315796/en/JEDEC-Releases-New-LPDDR6-Standard-to-Enhance-Mobile-and-AI-Memory-Performance

## Round 224 (ST3 third pass)
- Windows Latest, Windows 11 adaptive hibernate policy (2026-08-08): https://windowslatest.com/2026/08/08/windows-11-users-were-right-about-modern-standby-and-microsoft-is-fixing-it-with-hibernation

## Round 225 (P2 third pass)
- Microsoft Learn, Windows Hello Enhanced Sign-in Security (updated 2026-02-19): https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/windows-hello-enhanced-sign-in-security

## Round 226 (PH2 third pass)
- gamingpcguru, DDR5 memory training slow boot (2026-12-05; no timings): https://gamingpcguru.com/ddr5-memory-training-slow-boot-2026/
- AMD patent US 11,682,445 (memory context restore): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11682445

## Round 227 (PH3+TH3 third pass)
- SL Power / Advanced Energy, "Maximum allowable temperature" app note (PDF, text-searched; IEC 60601-1 Tables 23/24): https://www.advancedenergy.com/getmedia/8544158d-181a-4083-814e-90ffb75cf298/an_maximum_allowable_temperature.pdf
- Advanced Energy blog (62368-1 2nd Ed. table 38, image only): https://www.advancedenergy.com/en-us/about/news/blog/design-considerations-for-maximum-temperature-per-iec-safety-standards/

## Round 228 (ST1b third pass)
- Microsoft DirectX blog, DirectStorage 1.4 adds Zstandard (2026-03-11): https://devblogs.microsoft.com/directx/directstorage-1-4-release-adds-support-for-zstandard/

## Round 229 (D4 third pass)
- V1 local read: Sony/XCD-LED/index.html (128×64 dimming zones per backlight layer, "zone gating is power management only"); Intel/Eventide/SKU/* (107 pages list XCD-LED). No web source used; the V1 read was decisive.

## Round 230 (B5 third pass)
- GSMA, "eSIM mass market deployment moves from forecast to fact" (2026-05-01): https://www.gsma.com/solutions-and-impact/technologies/esim/?p=19143

## Round 231 (R1 third pass)
- telecoms.com 510551, "Ericsson, Telia tech trial lowers 5G latency, boosts battery life" (15 Jul 2021), fetched: commercial 5G SA, RRC_INACTIVE, access latency up to 3x lower, shorter inactivity timer, up to 30% modem battery saving. Not a 2026 source; no newer public SA tail-power figure found.

## Round 232 (C1+H4 third pass)
- arXiv 2609.03515, Zeng et al., "What Matters for Aggressive Decoding-Time KV Eviction?" (Sep 2026), fetched. Table 7, Llama-3.1-8B, 20% budget: LongBench 44.92 vs 45.87, LongBench-v2 0.290 vs 0.288, RULER 82.65 vs 94.59. Headers parsed approximately.

## Round 233 (XB4 third pass)
- AOSP external/dng_sdk nougat-dr1-release source/dng_sdk_limits.h, fetched verbatim: kMaxSamplesPerPixel = 4; kMaxColorPlanes = kMaxSamplesPerPixel; kMaxCFAPattern = 8. Older SDK snapshot; the 2026 SDK was not checked.

## Round 234 (PW3+PW4 third pass)
- androidauthority.com 3636728 (30 Jan 2026), fetched: OnePlus bypass "now works during any high-demand task" (previously gaming mode only). No activation rule or thermal figure.
- sammobile.com ?p=16644528 (29 Mar 2026), fetched: optimized battery charging uses ML on the charging routine, pauses ~80 %, thermal management "plays a role". No bypass content.

## Round 235 (B6=AUD3 third pass)
- developer.microsoft.com games articles 2025/09 "GameInput PC v2.2 Adds Support for Haptics, Motion and More", fetched: haptics for "audio-driven devices", associated audio endpoint, targeted "via audio APIs like WASAPI". No device models named.

## Round 236 (P3 third pass)
- kernel.org/doc/html/v7.4-rc5/accel/amdxdna/amdnpu.html, fetched: column-boundary "spatially isolated partition"; "mixed spatial and temporal (time sharing) scheduling"; Phoenix/Hawk Point 6 contexts (4x5), Strix Point 16 contexts (4x8).

## Round 237 (H1 third pass)
- news.samsung.com "Samsung Ships Industry-First Commercial HBM4" (12 Feb 2026), fetched: 11.7 Gb/s, 3.3 TB/s/stack, 4 nm base die, 1c DRAM, 40% power efficiency vs HBM3E, low-power design in core die. No pJ/bit.
- blogs.sw.siemens.com semiconductor-packaging 2026/04/24 hbm3e-hbm4-ic-design-guide, fetched: efficiency ratios only, no pJ/bit, no row/page detail.

## Round 238 (R1-R7 third pass)
- arXiv 2507.18581 abstract (PRACtical, Nazaraliyev et al., Jul 2025), fetched: +8% avg (up to 20%) performance, -19% energy vs state of the art; subarray-level counter update; bank-level recovery isolation; <6% degradation under performance attacks.

## Round 239 (PW1 third pass)
- engadget.com 2243628 (31 Aug 2026), fetched: dual charging ports for side choice/peripherals; no aggregation mentioned.
- notebookcheck.net ROG Flux dock article (announced 24 Aug 2026, updated 5 Oct 2026), fetched: 260 W total, Priority Mode 140 W to main device, Dual Laptop Mode 2x100 W.

## Round 240 (B4 third pass)
- grouper.ieee.org stds-802-lmsc msg00822 (2 Feb 2026, 802.15 WG chair), fetched: LB227 recirculation closed 8 Jan 2026 at 91.89%; SA ballot of P802.15.4ab-D04 to be initiated; RevCom package posted. No approval or publication date.

## Round 241 (PH1 third pass)
- comnets.etit.tu-dortmund.de Joerke_CCNC2025_AuthorsVersion.pdf (IEEE CCNC 2025), fetched: DRX average 34.8 mW (5G NR, Quectel RM520N), 21.9 mW (RedCap, RG255C, RRC Inactive DRX/eDRX), 21.8 mW (RedCap eDRX RRC Idle); connected waiting 252.6/588.2 mW.

## Round 242 (R2 MLO third pass)
- patchwork.kernel.org linux-wireless 20250327051320.3253783-4-quic_ramess (v5, 27 Mar 2025), fetched: EMLSR padding delay 32-256 µs, transition delay 16-256 µs, transition timeout in TUs.
- rtings.com router research wifi-7-mlo (Feb 2026): only meta description loaded; not used as evidence.

## Round 243 (DSP3 third pass)
- sony.mediaroom.com 2026-05-27 BRAVIA 9 II / 7 II RGB TVs release, fetched: independently driven R/G/B LEDs, RGB Backlight Master Drive Pro; no processor named, no video upscaling (audio 3D Surround Upscaling only).

## Round 244 (CAM1 third pass)
- mipi.org press release "C-PHY v3.0 Adds New Encoding Option..." (7 May 2025), fetched: 18-Wirestate / 32b9s, +30-35% per lane, up to 75 Gbps over a short channel, low EMI/power maintained. No per-trio Gbps quoted.

## Round 245 (A5 third pass)
- danglingpointers.substack.com "Extended User Interrupts (xUI)" (Oct 2025) reviewing ASPLOS 2025 paper (Aydogmus et al.), fetched: UIPI 1,360 cycles end to end on Sapphire Rapids, receiver flush dominant; tracked interrupts save 414 cycles (simulation). Linux UINTR mainline status not stated.

## Round 246 (A7 third pass)
- financialcontent.com Press Advantage release (30 Jun 2026), fetched: Play For Dream Dream X built on Snapdragon Reality Elite (CPU, GPU, dedicated NPU). No tracking hardware detail.

## Round 247 (CAM5 third pass)
- lumen-cvpr26.github.io raw-to-raw-extreme-low-light-enhancement paper.pdf (CVPR 2026), fetched: Galaxy S25 Plus Hexagon NPU, 4K30, 5 V supply; BRQ 12.91 ms / 244 mA; B 20.53 ms / 503 mA; A 25.32 ms / 621 mA; targets <33 ms, <250 mA. No GMACs.

## Round 248 (C7 third pass)
- semi.org files 2026-11 04_Laurent_Grenouillet.pdf (CEA-Leti), fetched: "> 10[exponent lost] cycling endurance" and array operation to 1.2 V (S. Martin, VLSI 2026, 22 nm 1T-1C); 0.047 µm2 bitcell; 0.0028 µm2 3D FeCap; 125 C retention (Okuno, VLSI 2020, 130 nm).

## Round 249 (H2 third pass)
- trendforce.com news 2026/04/24 JEDEC LPDDR6 / SOCAMM2, fetched: LPDDR6 PIM "close to finalizing", edge and data center. No figures or date.
- hpcwire.com JEDEC release copy: fetch failed (client error); not used.

## Round 250 (A4+PW2 third pass)
- arXiv 2606.25281 (Intal, Ebong, UNC Charlotte, Jun 2026), fetched (first 100k of 120k chars): LLC-DCX 900 W, 98.4% (4:1) and 98.0% (8:1) peak; LEGO-PoL 48 -> ~1.5 V at 300 A, no efficiency given.
- Read-only: origin/v2-docs FRANCIS-DECISIONS.md (lines 77, 100, 104-106), 14A-E REPLACEABLE-EDGE-TILES.md (regulator input up to 2.4 V).

## Round 251 (XB2 third pass)
- phoronix.com/news/av2-1.0-specification-released (31 May 2026), fetched: AV2 v1.0 spec released (AVM reference); "a while before seeing new GPUs with built-in AV2 support"; dav2d CPU decoder.
- Read-only origin/v2-docs grep "AV2": BionzXR media engines (floorplan areas, tiles_x9.json), 04A V1-FRAMING-DEEP.md "World-First AV2 Encode". No display-stream use.

## Round 252 (P4 third pass)
- community.cadence.com blog "Cadence Tapes Out 32GT/s UCIe IP Subsystem on Samsung 4nm Technology" (10 Feb 2026), fetched: SF4X, 4-32 Gbps, builds on silicon-proven 32G/16G IP, vendor interop claim, -40 to 125 C background recalibration.
- awavesemi.com Intel/Alphawave interop page: redirects to qualcomm.com/data-center; not used.
- Read-only origin/v2-docs grep UCIe: FOveros 2.0 comparator only (DECISIONS P7, FOVEROS-2-V2.md, ARCHITECTURE.md).

## Round 253 (DSP1 third pass)
- mipi.org/specifications/c-phy, fetched: supports CSI-2 and DSI-2 up to 4 m; latest C-PHY v3.1 (Dec 2025); v3.0 18-Wirestate described for camera applications.
- VESA eDP 2.1 / 1.6 search: no 2026 eDP release found in results; not used.

## Round 254 (ST2 third pass)
- docs.kernel.org/7.3/nvme/feature-and-quirk-policy.html, fetched: three criteria (release spec or ratified TP; no conflict with Linux/driver design; clear value and wide consensus); vendor-specific extensions generally unsupported. No mention of Computational Programs.

## Round 255 (A1 third pass)
- servethehome.com "Intel Diamond Rapids the 2027 Intel Xeon at Hot Chips 2026" (24 Aug 2026), fetched: each Fabric Hub tile has two accelerator complexes (QAT, DSA, IAA); two Fabric Hub tiles per package; DLB not mentioned; no versions.
- Read-only origin/v2-docs grep QAT|DSA|IAA: only ML-DSA (14A-E roster S2), unrelated.
