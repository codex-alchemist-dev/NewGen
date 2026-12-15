# Missing tiles for Eventide: ranked shortlist (all categories)

Research only. Not V2, not a page plan. Nothing here is decided; every item is a proposal for Francis. Details, precedent and sources for each item are in files 01 (Intel lineage), 02 (competitors), 03 (future tech). V1 baseline: 00.

Ranking rule: (1) does a V1 claim already depend on it, (2) is it needed by a whole product family (dock X9 or Atom phones), (3) strength of real precedent, (4) NewGen synergy (Lightmatter, Sony, B&O, CRT-VR, Francis's decided Kache tiers).

| # | Candidate | Kind | Where it fits | Est. size | Why it ranks here |
|---|---|---|---|---|---|
| 1 | A4 Integrated Power Delivery (vertical/on-package regulation) | new layer | FOveros base, under every tile; actuator for HWTD | distributed | 2,000 W dock ≈ 2,500 A at 0.8 V; 0.5 W Supersaver at the other end. V1 has PowerVia + "PMIC pre-programmed" but nothing that converts power on-package. Dojo / WSE-3 / B200 precedent. |
| 2 | A1 Data Streaming & Compression Engine (DSA+IAA+QAT class) | new tile/complex | next to ZAM controller / I/O, 14A-E | 6-12 mm² per complex | V1 cores list ENQCMD, which exists to feed this device. Makes DirectStorage 2.0's "zero CPU staging" true for non-GPU tiles. Diamond Rapids ships 4 such complexes. |
| 3 | B1 Hardware Memory Tagging | ISA + memory feature | all 5 cores, Kache/ZAM ECC bits | ~3% memory for tags | Intel+AMD announced x86 ChkTag (Oct 2025); Apple MIE now on every Mac. Stops the memory-safety bug class. |
| 4 | C1 LLM Context Engine (HW KV-cache manager) | Kache Kore peripheral | 04A, central slot | 1-3 mm² | Turns Francis's IGZO gain-cell Kache tiers into the ideal KV store (Kelle 2025). 8B model at 128k context = 4.2 GB at 4-bit, i.e. Kache-sized. |
| 5 | C2 Post-Quantum Crypto Engine | PSM + A1 lane | 14A-E | 0.3-0.8 mm² (PSM) | CNSA 2.0 makes PQ firmware signing exclusive by 2030; V1 sells Xeon 500 as "Government deployable". |
| 6 | A2 Integrated Sensor Hub (+ micro-NPU, own SRAM) | new LP block | LP Island 06E | 0.5-1.5 mm² | #1 for Atom phones/foldables (hinge, IMU, ALS). Qualcomm X2: dual eNPU + 9 MB. Lets LPE and LPNPU sleep. |
| 7 | A3 Silicon Lifecycle Monitor | distributed + controller | every tile; controller in PSM/HWTD | ~1 mm² + 0.3% per tile | Sensor layer under TBM 5.0's "continuous per-core V/F profiling" and V8 HyperBOOST at 10 GHz / 0.35 V. Intel In-Field Scan precedent. |
| 8 | C3 Photonic External I/O (+ C4 CXL over it) | optical edge chiplet | FOveros base, dock SKUs | L200-class chiplet | 448 Tbps inside vs 160 Gbps TB6 outside. Lightmatter L200 (34-64 Tbps CPO, 2026) is V1's own partner. Joins two docked X9s. |
| 9 | A7 Vision & XR Processing Unit (incl. dense optical flow) | new tile | 06E near IPU/LPNPU | 4-8 mm² | CRT-VR synergy; Apple R1 / Movidius precedent; feeds head pose to XeLL Pro+ frame warp. |
| 10 | C5 ZAM Logic-Layer PIM | ZAM base-die feature | ZAM stacks | in-stack | V1 already says ZAM has "compute logic". LLM decode is bandwidth-bound; HBM-PIM/AiM precedent. Thermal caveat. |
| 11 | C6 GNSS + satellite NTN | Killer S1 addition | 14A-E | 1-2 mm² | V1 has no positioning at all; Atom phones cannot ship without it. |
| 12 | A6 Inline Memory Encryption (TME-MK/TDX class) | ZAM controller feature | 14A-E | 5-12 mm² | Xeon 500 confidential VMs; nothing in V1 encrypts DRAM. |
| 13 | B3 Integrated Storage Controller + per-file keys | I/O addition | 14A-E | 5-10 mm² | Extends V1's "Intel controls every layer" DirectStorage claim; Apple precedent; UFS host for Atom. |
| 14 | C7 MRAM state retention | per-tile | BEOL/14A-E | 0.5-1 mm² per tile | Makes AFFINITY full power-cuts free to undo. |
| 15 | B4 UWB + Thread + NFC | Killer S1 addition | 14A-E | 2-4 mm² | Phone-flagship table stakes (Apple N1/U2). |
| 16 | C8 CGRA / eFPGA fabric | new tile (top SKUs) | 06E | 15-40 mm² | Future-proofing a one-off generation; flexibility, not perf/W. |
| 17 | A5 Hardware Task Queue (DLB class) | HWTD extension | 14A-E | 1-2 mm² | Spreads tasks over 288+ Venusmont cores; fits "scalability through cores". |
| 18 | C9 Wi-Fi 8 readiness | Killer S1 | 14A-E | - | Standard ~2028; Broadcom/Qualcomm silicon 2025-26. Francis's call. |
| 19 | C10 Neuromorphic event-vision (Sony × Prophesee) | LP block | 06E | 2-4 mm² | Sony lineage; µW always-on vision. |
| 20 | A8 Network/IPU (RoCE, 100-800 GbE) | dock SKUs | 14A-E | 10-20 mm² | Fold into C3 for the optical version. |
| 21-28 | C4 CXL, A9 camera privacy, A10 Kache QoS, B5 iSIM, B6 haptics, B9 AMT-over-5G, C11 health sensing, C13 photonic compute | small extensions / moonshot | various | small | See files 01-03. |

Not ranked, question for Francis: C12 automotive safety island (only if an automotive Eventide is wanted; Ford is a member).

## Cross-cutting observations (worth telling Francis)
1. **Three of the top four complete things V1 already claims** (ENQCMD → A1; "PMIC pre-programmed" + 2,000 W → A4; Kache gain-cell tiers → C1). That makes them easy to present as additions that make V1 true, not as V1 corrections.
2. **Atom phones are the biggest hole.** Sensor hub (A2), GNSS/NTN (C6), UWB/Thread/NFC (B4), iSIM (B5) and a UFS host (B3) are all standard on every 2026 flagship phone SoC and absent from V1 Atom.
3. **The dock X9 is the second hole.** Power delivery (A4), off-package light (C3/C4/A8) and silicon health (A3) all scale with the 2,000 W Unleashed mode.
4. **Things that look missing but are already covered** (do not re-propose): GPU decompression (Elementalist V2 KEPT), unified memory, ProRes, CPU matrix engines, NPUs, big LLC, modem, security core. List in file 02.

## Naming
No product names are proposed here on purpose; working labels only. Names are Francis's call.
