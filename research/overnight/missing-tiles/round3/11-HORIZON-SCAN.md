# Horizon scan 2028-2032: blocks from roadmaps, ISSCC / VLSI / Hot Chips 2025-26 and chiplet patents

Research only, not V2. Every item is **proposed**, for Francis to decide. Before listing anything as new, I checked each item against V1 (grep of all 137 V1 page texts, SKU pages included) and the read-only V2 docs.

## Sources read
- Apple newsroom, M6 / M5 Ultra (Aug 2026), primary: [apple.com](https://www.apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute/)
- Hot Chips 2026 recap, secondary: [semihub.io](https://semihub.io/en/blog/hot-chips-2026-recap.html). Programme at [hc2026.hotchips.org](https://hc2026.hotchips.org/).
- ISSCC 2026 chiplet trends, secondary and paywalled after the intro: [fundaai.substack.com](https://fundaai.substack.com/p/deepheterogeneous-integration-and). Press kit: [ISSCC 2026](https://static1.squarespace.com/static/6130ef779c7a2574bd4b8888/t/69a9c050c62f5720adbc05eb/1772732500368/ISSCC2026PressKit.pdf).
- VLSI 2026 recap, secondary and marked DRAFT: [semihub.io](https://semihub.io/en/blog/vlsi-2026-recap.html)
- Intel client roadmap after Nova Lake, a rumour via RedGamingTech: [hardwaretimes.com](https://hardwaretimes.com/intel-cpu-roadmap-2027-29-razer-lake-titan-lake-serpent-lake-with-nvidia-rtx-igpu/)
- AMD patent US 12,763,111 B2 (granted Oct 13 2026), write-up: [vlsi.kr](https://www.vlsi.kr/en/amd-stacked-memory-logic-die-patent-en/)
- AMD application US 2026/0288661 A1 (published Sep 24 2026), write-up: [patentlyze.com](https://patentlyze.com/patent/amd-chiplet-cache-turned-ai-accelerator-memory/). I did not read the filing itself.

## New candidates (not in V1, not in the V2 docs)

| ID | Proposed block | Horizon precedent | Eventide host | Size / power | Value | Families |
|---|---|---|---|---|---|---|
| **H1** | **ZAM row-grain activation**: the ZAM logic base die drives grain-select, so a 64 B grain opens instead of a whole row | AMD US 12,763,111 B2: segmentation logic moves from the DRAM dies to the logic die; 14 % in-DRAM area becomes 1.01 % routing | ZAM logic base die (pairs with C5 PIM) | ~1 % of the logic die; saves power | Est. **~36 W at 20 TB/s** (~19 % of ZAM's 192 W), ~1.5 W at 176 W undocked (round3/loop2_top5.out; activation share and random-traffic share are my assumptions) | Core 500, Core Ultra, Xeon (ZAM families) |
| **H2** | **Per-bank PIM on LPDDR6X / DDR6**, which extends C5 to families without ZAM | Samsung LPDDR5X-PIM (Hot Chips 2026): one PIM unit per bank, 76.8 → 614 GB/s internal (8×), FP8/FP16 | Memory device, plus PIM command support in the Atom/i500 memory controller | Controller ~0.2 mm² (est.); the PIM sits in the DRAM | LLM decode on phones is bandwidth-bound, so ~8× internal bandwidth for GEMV | Atom, Atom Ultra, Core i500 |
| **H3** | **Kache partition as addressable scratchpad** for HNPU / E1080 (a cache region switches to directly addressed memory, then back) | AMD US 2026/0288661 A1 (secondary write-up) | Kache Kore (mode bit + address window in the Kache controller) | ~0 mm² (controller logic) | HNPU's V1 scratchpad is 32 MB; a pinned Kache window gives GBs with deterministic latency | Core 500 / i500 / Ultra / Xeon |
| **H4** | **Decode lane**: a weight-streaming LLM decode engine sitting on the Kache tiers. Proposed as an extension of C1, not a separate tile. | NVIDIA Groq 3 LPX, a dedicated decode coprocessor (Hot Chips 2026: 3,431 tok/s at 100K context, third-party figure); Google TPU 8i 384 MB SRAM | C1 context engine inside Kache | adds to C1's 1.23 mm² (not sized) | Splits prefill (HNPU / XMX5) from decode (bandwidth engine next to KV) | Kache families |
| **H5** | **Digital compute-in-memory (DCIM) micro-NPU** for the A2 sensor hub | VLSI 2026: 3 nm always-on TinyNPU with DCIM; 2 nm DCIM compiler at 234.4 TOPS/W | A2 sensor hub in LPNPU (fit study) | inside A2's 0.75 mm² | ~4× TOPS/W of V1 LPNPU's implied ~59 TOPS/W (88 TOPS < 1.5 W) for wake models | Atom first |
| H6 | Perception-to-action lane for physical AI (camera + IMU → policy in ms) | VLSI 2026 VLA edge processor: 6.7 ms perception-to-action; AMD physical-AI SoC (Hot Chips 2026) | A7 XR vision unit + HNPU | — | Robots and handhelds; low priority for laptops | Atom Ultra, Core Ultra |
| H7 | Selector-only memory (SOM) tier over CXL, between ZAM/DDR6 and NVMe | SK hynix 16 nm half-pitch SOM for CXL (VLSI 2026) | C4 CXL home agent | device-side | Persistent, byte-addressable tier for DirectStorage 2.0 | Xeon |

## Checked and NOT proposed (already covered)

| Horizon item | Covered by |
|---|---|
| Decap / power-integrity chiplets, deep-trench capacitors (Rebellions R100, MAIA 200) | 04A V2 "E1 on-die deep-trench capacitance per tier" + 14A-E "Omni MIM 397 fF/µm²"; A4 |
| In-network reductions (NVLink 6 switch, 130 TFLOPS) | Elementalist V2 multi-tile: "In-fabric multicast and reductions" |
| Three CPU tiers (Apple M6: super / performance / efficiency) | V1: five core classes (UHP / DP / SPE / UHE / LPE) |
| A neural accelerator in every GPU core (Apple M6) | V1: XMX5 in every Xe5-core |
| Two NPUs used together (M6 dual Neural Engine) | V1: HNPU + LPNPU + XMX5 scheduled together by the HWTD |
| Large LPDDR memory for an inference GPU (Intel Crescent Island) | V1: DDR6 up to 1 TB alongside ZAM |
| Co-packaged optics (NVIDIA 3 nm electrical die on a 65 nm optical die) | FOveros 2.0 + C3 |
| Near-memory compute in the last-level cache | V1: Kache Kore Prune Array (KPA, Elementalist page) |
| Backside power / 18A-P (20-40 % lower thermal resistance) | Node-level; belongs to the node threads, not a tile |
| 2D-channel FETs (imec / ASML / TSMC 300 mm MoS₂ + WSe₂) | 04A decision (RibbonFET 3, 2D CFET) |
| Quad-die bridging (M5 Ultra UltraFusion, 4.4 TB/s) | FOveros 2.0 at 448 Tbps |

## Note on Intel's own roadmap
The rumoured post-Nova-Lake parts (Razer Lake, Titan Lake, Serpent Lake with an NVIDIA RTX-class iGPU, LPDDR6) add no block that V1 Eventide lacks. That roadmap is a leak, so I don't rely on it.
