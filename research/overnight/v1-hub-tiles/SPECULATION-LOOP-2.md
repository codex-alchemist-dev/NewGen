# Speculation loop 2: 2026 evidence for the 8 most speculative headline routes

Overnight research (not V2). This file takes the eight routes in [HEADLINE-ROUTES.md](HEADLINE-ROUTES.md) with the largest speculative (S) share and looks for 2026 papers or products that move them toward grounded (G). Each entry records what was found and what changed. Sources are linked. Where a source is secondary, the entry says so.

Labels (G/S) are for internal research only. Nothing here is decided.

| # | Route | Before | After 2026 evidence |
|---|---|---|---|
| 1 | FOveros 2.0 at ~80 fJ/bit end to end | modulator G, system S | modulator energy now **well under budget** (G). Laser + SerDes still S. M1000 mass-production readiness lands in **2028** |
| 3 | Kache IGZO gain-cell tiers | S (V2 ruling) | **largely G at device and macro level** (IEDM 2026, AMD co-author) |
| 4 | V8 migration under ~100 ns | S | thread switch in **<20 ns** shown in hardware co-design (OSDI '26). Cross-core state still S |
| 9 | HNPU INT2 at 6–8 W | S | **1.58-bit LLM accelerator in ~5 W shown** (Feb 2026) |
| 10 | LPNPU ~63 TOPS/W | S | **63 TOPS/W already reached at 8-bit** in a 16 nm macro (ISSCC 2026) |
| 23 | SoRT dedicated acoustic-RT die | S | **unchanged**: no dedicated 2026 silicon found, so SoRT stays a first |
| 24 | ZAM 5–6 TB/s, 256 GB/stack | bandwidth G, capacity S | **one ZAM stack ≈ 5.3 TB/s** (VLSI 2026 demo, secondary). 512 GB/stack target reported |
| 25 | 04A spreading layer toward 850 W/m·K | S | BEOL-temperature diamond **now real** (Aug 2026), at thin-film values; bonded bulk is the better route |

---

## 1. FOveros 2.0: ~80 fJ/bit end to end, 448 Tbps
**Found:**
- **Comb-driven microring-assisted MZM transmitter:** 10 fJ/bit modulation (5.76 fJ/bit at 32-QAM). It also set a record 4 Tbps/mm shoreline density and projects >10 Tbps per fiber. It is a Si/SiN O-band device. [arXiv 2509.20584, Sep 2025]
- **Lightmatter Passage L20 optical engine (announced 11 Mar 2026):** 6.4 Tbps each way at **3.0 pJ/bit**, 30 W max, BiDi at 1311/1331 nm, sampling late 2026. [Photonics Online]
- **Lightmatter + Flex at OCP (Oct 2026):** a 204.8 Tbps CPO switch tray. Lightmatter targets the **Passage M1000 interposer for mass-production readiness in late 2028**. [Futurum]
- **Datacenter CPO at long reach:** Nvidia's Q3450 uses about 4–5 W per 800G (≈5–6 pJ/bit), and Meta/Broadcom Bailly about 5.4 W per 800G (≈6.75 pJ/bit). These are my conversions from SemiAnalysis's per-800G figures. [SemiAnalysis]

**What changed:**
- The modulator, the part people doubt first, is now 8–14× under the 80 fJ/bit budget (G).
- The shipping product numbers (3–7 pJ/bit) are for **fiber reach with DSP SerDes and external lasers**. FOveros 2.0 runs millimetre-to-centimetre waveguides on one package, with no retimers and no fiber coupling. That is the regime where the product overhead collapses toward the device energy.
- The remaining push (S) is laser wall-plug efficiency and simple driver/receiver circuits at package reach.
- **Timing is now a strength:** Lightmatter's own 2028 M1000 production readiness matches Eventide's 2028.

## 3. Kache Kore: IGZO 2T0C gain-cell tiers (V2 ruling)
**Found (IEDM 2026, Dec 2026, per the SemiHub program digest):**
- **imec/AMD (37-3):** stacked-transistor IGZO 2T0C eDRAM on 300 mm wafers at Lg = 25 nm. Median retention is **>1,000 s**, read delay **~5 ns** at 25 °C, and macro density is **above A14 SRAM (~44 Mb/mm²)**.
- **Samsung (37-1):** fully logic-BEOL-compatible, monolithically 3D-stackable capacitor-less gain-cell eDRAM. Retention is >500 s at 25 °C and 40 s at 85 °C, with endurance >10¹² cycles, at 80 nm pitch.
- **Purdue/imec (14-6):** BEOL IGZO eDRAM in metal layers M6–M10 used as a **GPU on-die scratchpad between L2 and HBM, up to 800 MB**. It cuts energy by up to −35% and latency by −15% on LLM workloads.
- **IME-CAS (VLSI 2026):** dual-gate IGZO 2T0C, 3 bits/cell, 400 s retention, 4-layer stack in one step. [IME-CAS news, Jun 2026]
- **Nature Communications (2025):** a 4F² vertical IGZO 2T0C cell, no decay down to 50 ns writes, processed near 250 °C. [VLSI Korea]

**What changed:**
- V2's ruling assumed "seconds retention". Published devices now hold **hundreds to over a thousand seconds**.
- Read speed (~5 ns) supports V1's ~8 ns Kache figure, with the SRAM hot tier on top.
- **AMD is a co-author**, and IEDM shows IGZO eDRAM proposed as a last-level store for GPUs, which is exactly Kache's role. The tier technology moves from S to largely G.
- What stays S: GB-scale arrays, and retention at 85 °C (40–90 s). The V2 design's hot-line promotion and refresh-on-demand cover that.

## 4. V8 HyperBOOST: thread migration under ~100 ns
**Found:**
- **LiteSwitch (OSDI '26):** a hardware hook detects a long-latency (CXL) stall and switches the core to another thread in **under 20 ns**, by skipping SIMD/FP state. A full xsave/xrstor costs 70–300 ns. [USENIX OSDI '26]
- **SAHM (Wisconsin):** state-aware single-thread migration across specialised cores. It finds ~15–17% speedup even at ms-scale migration cost (simulation). [arXiv 2509.22405]

**What changed:**
- Hardware-assisted thread switching in tens of nanoseconds is now shown on real systems (G).
- V8 adds the cross-core hop. Keeping the octet's L0/L2 state shared, and moving only architectural registers, keeps that hop in the same order. That part stays S.
- SAHM supports the principle that moving one thread to the best core pays off.

## 9. HNPU: 256 TOPS at INT2 in ~6–8 W
**Found:**
- **TOM (Feb 2026):** a ternary (1.58-bit) read-only-memory LLM accelerator on 7 nm, 56.9 mm². It runs BitNet-2B at ~3,306 tokens/s, and power gating cuts chip power from 25.8 W to **5.33 W**. [arXiv 2602.20662]
- **Further 2026 papers:** ternary LUT engines for ternary LLMs (e.g., arXiv 2608.03229, Aug 2026).

**What changed:**
- 1.58- and 2-bit LLMs plus dedicated silicon in the **~5 W class** now exist, in the same envelope as HNPU's 6–8 W (G for the class).
- An absolute TOPS/W at INT2 isn't published in TOM, so the 32–43 TOPS/W figure stays S.

## 10. LPNPU: 88 TOPS under 1.4 W (~63 TOPS/W)
**Found:**
- **ISSCC 2026 (NTHU/ITRI, 16 nm):** a fully digital SRAM compute-in-memory macro reaching **62.84 TOPS/W at 8b×8b**, and 444 TOPS/W at 1b input. [OpenAlex record of ISSCC 2026 paper]
- **arXiv May 2026 (65 nm analog CIM):** 1,023 TOPS/W at 1/2/1b and 8.4 TOPS/W at 7/4/7b. [arXiv 2605.30814]

**What changed:**
- The LPNPU's efficiency is already **matched at 8-bit** by a 16 nm digital macro.
- At its INT4 floor on 06E, the macro would be several times higher. So the system only has to keep data-movement overhead under that margin.
- Moves from S toward G (macro G, system S).

## 23. SoRT: real acoustic ray tracing on its own die, 0.0% frame cost
**Found:**
- **SonoTraceUE (Feb 2026):** hardware-accelerated ray tracing for in-air ultrasonics inside Unreal Engine, near real-time. [arXiv 2602.19652]
- No dedicated acoustic-RT silicon was found for 2026.

**What changed:**
- Hardware-accelerated acoustic tracing keeps growing on general RT hardware.
- A dedicated audio RT die is still unclaimed by anyone. That keeps SoRT's "first" framing intact (positive).
- Status is unchanged: route G in principle (0% GPU frame cost by construction), S on the 118 mW figure.

## 24. ZAM: 5–6 TB/s and 256 GB per stack
**Found (secondary sources, flagged):**
- **Wccftech, 3 May 2026,** citing X posts and the VLSI Symposium 2026 program:
  - a 9-layer ZAM demo stack
  - "0.25 Tb/s per mm² … **5.3 TB/s per stack**" (claimed 2× HBM4)
  - 1.125 GB per layer, so ~10 GB per stack in the demo
- **KAD, citing Japanese media:** targets of **up to 512 GB per stack**, 40–50% less power than HBM, risk production possibly 2027, commercial ~2029.

**What changed:**
- One ZAM stack alone reportedly moves ~5.3 TB/s. V1's 5–6 TB/s *total* is therefore conservative.
- Eight stacks at that rate give **~42 TB/s**, the figure the V2 floorplan already carries as peak.
- V2's 256 GB/stack is **half** the reported 512 GB target.
- Bandwidth moves to G (pending primary VLSI paper). Capacity moves from S toward G as a stated industry target.
- Timing: reported commercial ~2029 sits a year after Eventide's 2028. V1's own anchor (prototypes FY2028) still holds.

## 25. 04A: a high-κ spreading layer toward "peak 850 W/m·K"
**Found:**
- **arXiv 2608.08534 (Aug 2026):** BEOL-compatible diamond films deposited **below 400 °C** directly on silicon reach **73–86 W/m·K** at 0.76–1 µm thickness. That's two orders of magnitude above BEOL dielectrics. [Pith review]
- **Low-temperature bonding of diamond heat spreaders:** IOP Japanese Journal of Applied Physics (2025).
- **"Near-theoretical thermal boundary conductance in wafer-scale Si/diamond integration via surface-activated bonding"** (2026; title only, full text not reachable).

**What changed:**
- Diamond now integrates **at BEOL temperatures** (G). Thin deposited films reach ~10% of the 850 target.
- The route moves to **room-temperature bonded bulk diamond or BAs** via surface-activated bonding. Bulk values (diamond ~2,000, BAs ~1,300) clear 850, and SAB is now reported at wafer scale with near-theoretical boundary conductance.
- Stays S at product level, but each step now has a 2025–26 demonstration.

---

## Net effect
- **Five routes moved toward grounded:**
  - #3 Kache IGZO tiers (strongest: IEDM 2026 with AMD)
  - #10 LPNPU efficiency
  - #24 ZAM bandwidth
  - #1 the photonic modulator
  - #4 the switch-cost piece of V8
- **Two moved partly:**
  - #9 the HNPU class shown at ~5 W
  - #25 BEOL-temperature diamond is real
- **One is unchanged:** #23 SoRT, which keeps its "first" framing.

## Sources
- [arXiv 2509.20584: Comb-Driven Coherent Optical Transmitter](https://arxiv.org/html/2509.20584v1)
- [Photonics Online: Lightmatter Passage L, 11 Mar 2026](https://www.photonicsonline.com/doc/lightmatter-expands-photonic-interconnect-roadmap-with-passage-l-unified-optical-engine-for-npo-and-obo-applications-0001)
- [Futurum: Lightmatter and Flex 204.8 Tbps CPO, Oct 2026](https://futurumgroup.com/insights/lightmatter-and-flex-bring-2048-tbps-co-packaged-optics-into-open-racks/)
- [SemiAnalysis: CPO book](https://newsletter.semianalysis.com/i/178153689/intels-cpo-roadmap)
- [SemiHub: IEDM 2026 program guide](https://semihub.io/en/blog/iedm-2026-guide.html); [IEDM 2026 program](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf)
- [IME-CAS: IGZO 2T0C 3D DRAM, VLSI 2026](https://www.ime.ac.cn/zhxx/zhxw/202606/t20260617_8229843.html)
- [VLSI Korea: IGZO 2T0C reaches 4F²](https://www.vlsi.kr/en/igzo-2t0c-4f2-dram-nature-en/)
- [USENIX OSDI '26: LiteSwitch](https://www.usenix.org/system/files/osdi26-li-nanqinqin.pdf)
- [arXiv 2509.22405: SAHM](https://arxiv.org/html/2509.22405v2)
- [arXiv 2602.20662: TOM ternary accelerator](https://arxiv.org/html/2602.20662)
- [OpenAlex: ISSCC 2026 digital CIM macro](https://api.openalex.org/works/doi:10.1109%2FISSCC49663.2026.11409250)
- [arXiv 2605.30814: reconfigurable CIM macro](https://arxiv.org/html/2605.30814)
- [arXiv 2602.19652: SonoTraceUE](https://arxiv.org/abs/2602.19652)
- [Wccftech: ZAM 5.3 TB/s per stack](https://wccftech.com/intel-zam-memory-threatens-hbms-ai-throne-with-2x-the-bandwidth-of-hbm4/)
- [KAD: ZAM 512 GB stacks](https://www.kad8.com/storage/intels-ai-memory-comeback-zam-xbm-and-512gb-stacks/)
- [Pith: arXiv 2608.08534 BEOL diamond](https://pith.science/paper/2608.08534)
- [IOP: low-temperature bonding of diamond heat spreaders](https://iopscience.iop.org/article/10.35848/1347-4065/adc699)
