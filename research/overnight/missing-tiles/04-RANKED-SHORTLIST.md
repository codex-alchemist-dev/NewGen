# Missing tiles for Eventide: ranked shortlist (all categories)

Research only. Not V2, not a page plan. Nothing here is decided; every item is a proposal for Francis. Details, precedent and sources are in files 01 (Intel lineage), 02 (competitors), 03 (future tech); V1 baseline in 00; deep dives in `deep/`.

**Revision 2 (after reading all 107 SKU pages):** V1's Xeon 500 SKU pages already list QAT, DSA, IAA, DLB, RDT, TDX, SGX, UPI 1S-8S and Run Sure, and every family lists TME-MK. Memory encryption (A6) and Kache QoS (A10) are withdrawn; the Xeon accelerators (A1) become "give them a home tile"; network (A8) is narrowed. Lesson logged: read SKU pages before calling anything missing.

Ranking rule: (1) does a V1 claim already depend on it, (2) is it needed by a whole family (dock X9 or Atom phones), (3) strength of real precedent, (4) NewGen synergy (Lightmatter, Sony, B&O, CRT-VR, Francis's decided Kache tiers).

| # | Candidate | Kind | Where it fits | Est. size | Why it ranks here |
|---|---|---|---|---|---|
| 1 | A4 Integrated Power Delivery | new layer under tiles | FOveros base; actuator for HWTD's "PMIC pre-programmed" | 600-2,400 mm² of vertical VR at 1-4 A/mm² | 2,000 W ≈ 2,390 A of core current; at core voltage that is ~5,000 power balls, so the dock must feed 12-48 V and the package must convert. 90% vs 95% efficiency = 223 W vs 106 W of extra heat under the GPUs. Big bank must be gated off for the 0.5 W Supersaver. (deep/A4) |
| 2 | B1 Hardware Memory Tagging | ISA + memory feature | all 5 core classes; tags in Kache hot tier + 3.1% carve-out | 62.5 GB of tags at 2 TB | Intel+AMD announced x86 ChkTag (Oct 2025); Apple MIE ships on M5. V1 has CET for control flow but nothing for data memory safety. |
| 3 | C1 LLM Context Engine | Kache Kore peripheral, 04A | central slot | 1-3 mm² | Makes Francis's IGZO gain-cell Kache tiers the ideal KV store (Kelle 2025). 8B at 128k: 289 → 1,240 tok/s and 213 → 50 mJ/token memory energy (deep/C1). |
| 4 | C2 Post-Quantum Crypto Engine | PSM block + bulk lane | 14A-E | 0.3-0.8 mm² in PSM | CNSA 2.0: PQ firmware signing exclusive by 2030; V1 sells Xeon 500 as "Government deployable". ML-DSA-87 signatures are ~40× bigger than ECDSA, flag for EGP storage. |
| 5 | A2 Integrated Sensor Hub (+ micro-NPU, own SRAM) | LP Island block | 06E | 0.5-1.5 mm² | #1 for Atom phones/foldables (hinge, IMU, ALS). Qualcomm X2: dual eNPU + 9 MB. Lets LPE and LPNPU sleep. |
| 6 | A1 Home tile for V1's QAT/DSA/IAA/DLB | new tile in the mosaic | next to ZAM ctrl / I/O, 14A-E | 6-12 mm² per complex | V1 names these on Xeon SKUs but no tile holds them, and ENQCMD ships on every UHP/DP core with no device to talk to on non-Xeon SKUs. Proposal: one tile, sized, plus a cut-down complex for Core Ultra. Shares GDeflate/Zstd/LZ4 with Elementalist V2's decompressor. |
| 7 | A3 Silicon Lifecycle Monitor | distributed + controller | every tile; controller in PSM/HWTD | ~1 mm² + ~0.3% per tile | Sensor layer under TBM 5.0's "continuous per-core V/F profiling" and 10 GHz bursts at 0.35 V min. V1 has Run Sure RAS and thermal sensors, not in-field scan or aging/margin monitors. |
| 8 | C3 Photonic External I/O (+ C4 CXL over it) | optical edge chiplet | FOveros base, Xeon/dock SKUs | L200-class chiplet | 448 Tbps inside vs TB6 160 Gbps and UPI (~1-2 Tbps est.) outside. Lightmatter L200 (34-64 Tbps CPO, 2026) is V1's own partner. Turns V1's UPI scale-out photonic. |
| 9 | A7 Vision & XR Processing Unit (with dense optical flow) | new tile | 06E near IPU/LPNPU | 4-8 mm² | CRT-VR synergy; Apple R1 / Movidius precedent; feeds head pose to XeLL Pro+ frame warp. |
| 10 | C5 ZAM Logic-Layer PIM | ZAM base-die feature | in-stack | - | V1 says ZAM has "compute logic" but never what it computes. Big-model decode (70B) is weight-bound, which C1 cannot fix; PIM can. Thermal caveat. |
| 11 | C6 GNSS + satellite NTN | Killer S1 addition | 14A-E | 1-2 mm² | No positioning anywhere in V1; Atom phones need it. |
| 12 | B3 Integrated NAND controller + per-file keys | I/O addition | 14A-E | 5-10 mm² | Extends DirectStorage 2.0's "Intel controls every layer". Atom already has UFS 5.0. |
| 13 | C7 MRAM state retention | per tile | BEOL / 14A-E | 0.5-1 mm² per tile | Makes AFFINITY full power-cuts free to undo. |
| 14 | B4 UWB + Thread + NFC | Killer S1 addition | 14A-E | 2-4 mm² | Phone-flagship table stakes (Apple N1/U2). |
| 15 | C8 CGRA / eFPGA fabric | new tile (top SKUs) | 06E | 15-40 mm² | Future-proofing a one-off generation; flexibility, not perf/W. |
| 16 | C9 Wi-Fi 8 readiness | Killer S1 | 14A-E | - | Standard ~2028; Broadcom/Qualcomm silicon 2025-26. Francis's call. |
| 17 | C10 Neuromorphic event-vision (Sony × Prophesee) | LP block | 06E | 2-4 mm² | Sony lineage; µW always-on vision. |
| 18 | A8 High-speed Ethernet / RDMA | dock/Xeon SKUs | 14A-E | 10-20 mm² | Only 2.5GbE in V1; fold into C3 for an optical version. |
| 19 | A5 DLB placed inside HWTD | placement only | HWTD tile | 1-2 mm² | DLB is already a V1 Xeon technology; idea is to make it part of the director-core tile for all families. |
| 20-26 | C4 CXL, A9 camera privacy, B5 iSIM, B6 haptics in Klangkerne, B9 AMT over 5G, C11 health sensing, C13 photonic compute | small extensions / moonshot | various | small | See files 01-03. |

Withdrawn (already in V1): A6 memory encryption (TME-MK all SKUs, TDX on X), A10 Kache QoS (RDT on X).
Not ranked, question for Francis: C12 automotive safety island (Ford is a member).

## Cross-cutting observations
1. **The top items complete things V1 already claims** ("PMIC pre-programmed" + 2,000 W → A4; Kache gain-cell tiers → C1; ZAM "compute logic" → C5; ENQCMD + Xeon accelerators with no tile → A1). Easy to present as additions that make V1 concrete, never as V1 corrections.
2. **Atom phones are the biggest family gap:** sensor hub (A2), GNSS/NTN (C6), UWB/Thread/NFC (B4), iSIM (B5). All standard on 2026 flagship phone SoCs.
3. **The dock X9 is second:** power delivery (A4), off-package light (C3), silicon health (A3).
4. **Already covered, do not re-propose:** GPU decompression (Elementalist V2 KEPT); unified memory; ProRes; CPU matrix; NPUs; big LLC; modem; security core; TME-MK; TDX; RDT; QAT/DSA/IAA/DLB as technologies; UPI multi-socket; Run Sure RAS. Full list in 00 and 02.

## Naming
No product names proposed; working labels only. Names are Francis's call.

## Overlap with V2 thread work (read-only check of branch v2-docs, Dec 15 evening)
I did not touch docs/v2. Reading it shows some candidates already have partial homes in V2 proposals or decisions. The coordinator should route these to those threads rather than treat them as new:
| Candidate | V2 doc | Status there | What stays new here |
|---|---|---|---|
| C1 context engine | elementalist/xmx5.md: "Hardware-paged KV cache (PagedAttention-style page walker) + FP8/FP4 KV quantization", weight-stream engine, prefill/decode split | **KEPT by Francis (Dec 15), GPU only** | A shared Kache-side engine for HNPU/LPNPU/Druid too; importance eviction; decay-aware refresh on the IGZO gain-cell tier. Reframe C1 as "extend Elementalist's kept paged KV to the whole package". |
| A4 power delivery | nodes/06E TECH-STACK + ROUND2: "On-die regulator per island" (FIVR precedent); foveros-2 PROPOSED: per-tier switched-capacitor regulators in backside metal | proposed, awaiting Francis | The high-current layer: dock 48/12 V input, ~2,400 A vertical conversion, efficiency → heat numbers, gating the big bank in Supersaver. Complements both. |
| A3 lifecycle monitor | nodes/04A ROUND3-PROPOSALS item 39: "Ageing and droop monitors guarding Frame-Time Lanes" (Razor, silicon odometers) | proposed | Package-wide in-field scan + health log + healthiest-octet V8 + PQ-signed health (06 #4, #7). |
| A8 / C4 network + CXL | nodes/14A-E tech-roster P8: 224G SerDes for UALink/Ultra Ethernet, 64G PHY for PCIe 6.0/CXL 3.0/56G Ethernet on the I/O tile | proposed | Mostly covered there as PHYs; what stays is the RDMA/NIC logic and CXL memory-tier role. |
| C3 photonic external I/O | foveros-2 PROPOSED items 2 and 10: external laser module (ELSFP) at the faceplate, edge-coupler array | proposed | Those bring LASER LIGHT IN. C3 sends DATA OUT (dock/multi-package link). Related, not the same; same fibre/edge-coupler hardware could serve both. |

Note on numbers: my C1/C5 models use V1's ZAM 6 TB/s. The Elementalist and floorplan threads use ~20 TB/s (X9) and 42 TB/s peak as kept V2 inputs; at those rates every tok/s figure in deep/C1 scales up ~3.3-7×, and the relative gains are unchanged.
