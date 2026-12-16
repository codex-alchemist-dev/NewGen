# Category C: blocks for future technology

Same conventions as files 01-02 (G = grounded, S = speculative, sizes are estimates). Eventide is a 2028 part, so "future" here means things that are shipping or standardised by 2026-2028, plus a few deliberate moonshots marked S.

---

## C1. LLM Context Engine (hardware KV-cache manager) — RANK 3 overall
**What:** a fixed-function block that owns transformer KV caches for every AI engine on the package: paged allocation (PagedAttention in hardware), on-the-fly KV quantisation to 2-4 bit, importance-based eviction (keep sink + recent + high-attention tokens), and placement across memory tiers.
**Precedent:** software: vLLM PagedAttention, KIVI / KVQuant (2-bit KV), H2O / SnapKV eviction (G, papers 2023-24). Hardware: **Kelle** (arXiv 2510.16040, 2025): eDRAM KV cache + a "systolic evictor" of only ~0.06 mm² / 28 mW, importance- and bit-aware refresh, 3.9× lower latency and 4.5× better energy than SRAM baseline (G, paper silicon model).
**The NewGen hook (S, strong):** Francis already decided Kache Kore = SRAM hot tier + **IGZO 2T0C gain-cell tiers**. Gain cells are eDRAM-like: they need refresh. Kelle shows the KV cache is the ideal tenant for that kind of memory, because unimportant tokens and low-order bits can be refreshed rarely or allowed to decay. So the Context Engine turns the gain-cell tier's weakness (refresh) into a feature: importance-aware refresh, near-zero cost for cold tokens.
**Sizing (checked arithmetic):** an 8B model with GQA (32 layers, 8 KV heads, head dim 128) stores 2×32×8×128×2 B = 131 KB per token at FP16. 128k tokens = 16.8 GB FP16 → **4.2 GB at 4-bit**, i.e. a whole 128k-context 8B assistant fits in Kache Kore's 4 GB class. A 70B model (80 layers) at 128k = 42 GB FP16 → 10.5 GB at 4-bit, which sits in ZAM with the hot window in Kache.
**V2 overlap (found after writing):** Elementalist V2 already KEPT a hardware-paged KV cache with FP8/FP4 KV quantisation on the GPU (xmx5.md). C1 is therefore the package-wide extension of that kept item, not a new idea from zero: same page format, shared with HNPU/LPNPU/Druid, plus importance eviction and gain-cell-aware refresh.
**Why:** every NPU spec in V1 is TOPS; LLM decode is bound by KV and weight bandwidth, not TOPS. V1 says HNPU handles "LLM inference" and Kache caches "model weights", but nothing manages context. This is the block that makes long-context on-device assistants (and the Alloy OS / NewGen AI guide) fast and frugal.
**Fit:** 04A, a peripheral of Kache Kore (sits in the central slot), estimate 1-3 mm² (evictors + quantisers + page tables). Serves HNPU, LPNPU, XMX5 on Elementalist and Druid's XMX4E. Touches Kache Kore, ZAM, HWTD (which model owns which pages).

## C2. Post-Quantum Crypto Engine (ML-KEM / ML-DSA / SLH-DSA / LMS) — RANK 4 overall
**What:** hardware NTT/polynomial engine + Keccak for NIST FIPS 203 (ML-KEM), 204 (ML-DSA), 205 (SLH-DSA), plus LMS/XMSS hash signatures for firmware.
**Precedent (G):** NIST FIPS 203/204/205 final (Aug 2024); NSA CNSA 2.0 requires quantum-safe firmware/software signing (prefer from 2025, exclusive by 2030) and moves networking and OS too; OpenTitan ML-KEM/ML-DSA work (IACR 2024/1192); Synopsys Agile PQC PKA IP; Microchip KiviPQC; Apple iMessage PQ3 and Chrome ML-KEM TLS already deployed.
**Why:** Eventide ships in 2028 and the Xeon 500 class is sold into government (V1 PSM lists FIPS 140-3, EAL 3+, "Government deployable"). A 2028 root of trust that signs firmware with RSA/ECC only would miss CNSA 2.0. EGP's anti-rollback, attestation and secure boot chain all need PQ signatures.
**Fit:** small engine inside PSM for boot/attestation (G-leaning, ~0.3-0.8 mm² at 14A-E), plus bulk PQ-TLS key exchange in the A1 data engine's crypto lane. Touches PSM (EGP, Pluton, SSE), A1, Killer S1/I/O (link handshakes).
**Overlap:** PSM's crypto; this is an upgrade of what algorithms the PSM speaks, framed as an addition.

## C3. Photonic External I/O (FOveros light leaving the package) — RANK 8 overall
**What:** co-packaged optics chiplet on the FOveros 2.0 base that carries the on-package photonic fabric out through fibre: dock link, multi-package clustering, optical memory expansion.
**Precedent (G):** Lightmatter (V1's own photonic partner) Passage **M1000** 114 Tbps (shipping from summer 2025) and **L200 / L200X** 3D co-packaged optics at 34 / 64 Tbps with UCIe, due 2026 (DCD, Mar 2025). Ayar Labs TeraPHY, NVIDIA Spectrum-X/Quantum-X CPO switches, Broadcom Bailly CPO.
**Why:** V1 FOveros 2.0 is 448 Tbps inside the package. Outside, V1 has TB6 (160 Gbps) and, on Xeon 500 SKUs, UPI at 24 GT/s with up to 4 links for 1S-8S systems (roughly 1-2 Tbps aggregate, my estimate). That is still a 200-400× cliff at the package edge. Photonic I/O would turn V1's existing UPI scale-out into a light-speed one and let a dock add memory or GPU modules at package-class bandwidth. This is the most natural extension of the Intel × Lightmatter story V1 already tells.
**Fit (S-leaning):** one optical edge chiplet on Xeon 500 / dock SKUs, an L200-class 32-64 Tbps link through a fibre-array dock connector. Protocol: CXL 3.x + Ethernet/RDMA over the same light (see C4, A8). Touches FOveros 2.0, I/O, ZAM controller, Display (iDP over fibre to XCD-LED displays is a bonus).
**What must come true:** a detachable fibre connector that survives laptop docking cycles (expanded-beam connectors exist in military/aero; consumer-grade is unproven, S).

## C4. CXL Memory Expansion & Pooling — RANK 20 overall (protocol under C3/I/O)
**What:** CXL.mem over PCIe 6.0 lanes (or over C3 light) to add dock memory beyond the 2 TB ZAM+DDR6, and to share a memory pool between two docked machines.
**Precedent (G):** CXL 2.0/3.x on Xeon 6 and Diamond Rapids (Flat2LM, CXL memory encryption), Samsung CMM-D, Astera Leo controllers.
**Fit:** a CXL home agent in the ZAM controller + root ports in I/O tile (14A-E), ~2-4 mm². Tier below DDR6 in V1's Kache → ZAM → DDR6 hierarchy, managed by the same HW scheduler.

## C5. ZAM Logic-Layer Processing-in-Memory — RANK 10 overall
**What:** simple MAC/GEMV and reduce units inside the ZAM stacks' logic base die, so memory-bound kernels (LLM decode GEMV, embedding lookups, vector-database search, reductions) run at the stack's internal bandwidth without crossing the fabric.
**V1 hook:** the hub already calls ZAM "a near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile". V1 named the compute logic but never said what it computes. This makes it concrete (an addition, not a correction).
**Precedent (G):** Samsung HBM-PIM (Aquabolt-XL, 2021) and LPDDR5-PIM, SK hynix AiM (GDDR6-AiM, 2022), UPMEM DPUs; academic: Newton, AttAcc (PIM for attention, ASPLOS 2024).
**Why:** single-batch LLM decode reads every weight once per token; at 70B INT4 that is ~35 GB per token. Fabric-side that costs bandwidth and FOveros energy; in-stack it costs only internal DRAM reads. Typical PIM gains 2-4× decode speed and 2-3× energy (AttAcc range).
**Fit:** in ZAM base dies (DRAM-process logic, S), managed by ZAM controller; the Context Engine (C1) places KV in PIM-capable ZAM pages for attention. Thermal caveat: floorplan thread shows ZAM already runs hot (66-134 °C range in rounds); PIM adds heat, so it is duty-limited and power-matched on the canon VC-fin dock (no chiller; r46 fix). C5 is now merged into tile-tech Z3 (r35).

## C6. GNSS (dual-frequency) + Satellite NTN messaging — RANK 11 overall (RANK 2 for Atom)
**What:** a GNSS receiver baseband (GPS/Galileo/BeiDou/GLONASS/NavIC, L1+L5 dual-band) and 3GPP Rel-17/18 non-terrestrial-network support in the 5G modem (satellite SOS and texting).
**Precedent (G):** every flagship phone SoC integrates dual-band GNSS (Snapdragon, Dimensity, Tensor). Satellite: Apple Emergency SOS (Globalstar), Pixel 9/10 Satellite SOS (Skylo, NB-NTN), T-Mobile T-Satellite on Starlink direct-to-cell (2025).
**Why:** V1 has **no positioning at all**. Atom 500 / Atom Ultra 500 are phones; a phone without GNSS cannot navigate. Laptops benefit too (location services, find-my, time sync). NTN keeps Atom competitive with every 2026 flagship phone.
**Fit:** GNSS baseband + NTN modes in Killer S1 (14A-E), ~1-2 mm² digital; RF off-package. Touches Killer S1, ISH (A2) for dead-reckoning fusion, PSM (secure location for find-my).

## C7. Non-Volatile State Retention (MRAM) for AFFINITY power-cuts — RANK 13 overall
**What:** small STT/SOT-MRAM arrays that snapshot each tile's architectural state, firmware and configuration before a power-cut, so the tile wakes instantly with zero retention leakage.
**Precedent (G):** Intel 22FFL embedded STT-MRAM (ISSCC/IEDM 2018-19), TSMC 22/16 nm eMRAM, Samsung 28 nm eMRAM; SOT-MRAM caches are research (S).
**Why:** AFFINITY's whole pitch is cutting power to entire tiles ("dark fiber-optic interconnects leak nothing") and waking them "in microseconds". Today that means either keeping retention SRAM powered (leaks) or reloading state (slow). NV retention makes a full power-cut free to undo: deeper Supersaver (0.5 W floor could drop), faster HWTD tile wake.
**Fit:** a few hundred KB to a few MB per tile, in a 14A-E or BEOL MRAM layer; ~0.5-1 mm² per tile. Touches HWTD (sleep/wake orchestration), PSM PUNIT, every tile.

## C8. Reconfigurable Fabric (CGRA / eFPGA) — RANK 15 overall
**What:** a coarse-grained reconfigurable array (or embedded FPGA) that can be loaded with new codecs, crypto, DSP or AI operators after shipping.
**Precedent (G):** Xeon Gold 6138P with in-package Arria 10 FPGA (2018), AMD/Xilinx Versal AI Engines (the origin of XDNA), Intel Agilex; eFPGA IP from Achronix/Flex Logix; CGRAs (SambaNova RDU, Stanford Plasticine) (S for consumer).
**Why:** "scalability through cores" taken to the limit: CGRA tiles are another kind of core the HWTD can schedule. It future-proofs a "unique one-off generation" against standards that arrive after tape-out: post-AV2 codecs, PQC algorithm changes (crypto agility), new AI operators, pro-audio plugins for Klangkerne.
**Fit:** 06E for efficiency; 15-40 mm² for a useful array, so Xeon 500 / Core Ultra top SKUs only. Touches HWTD, Kache Kore, BionzXR, Klangkerne, PSM (signed bitstreams).
**Caveat to raise up front:** density and perf/W are 5-20× worse than fixed function for the same task, so it is a flexibility block, not a performance block.

## C9. Wi-Fi 8 (802.11bn UHR) readiness — RANK 16 overall
**What:** Wi-Fi 8 features (multi-AP coordination, seamless roaming, distributed RU, better reliability at range) in Killer S1.
**Precedent (G):** Broadcom first Wi-Fi 8 silicon (Oct 2025), Qualcomm Wi-Fi 8 chips at MWC 2026; standard expected ~2028, the year V1 states for Eventide.
**Fit:** Killer S1 baseband update (14A-E). An addition for a 2028 product, framed as "Wi-Fi 7 quad-band per chip, Wi-Fi 8 ready", not as a V1 flaw. Francis's call.

## C10. Neuromorphic Event-Vision Core (Sony × Prophesee lineage) — RANK 17 overall
**What:** a spiking/event-driven processor that consumes event-camera pixels (and audio spikes) at microwatts: gesture, gaze-free presence, high-speed motion tracking.
**Precedent (G):** Intel Loihi 2 and Hala Point (1.15 B neurons, 2024); Sony IMX636 event-based vision sensor co-developed with Prophesee; SynSense, BrainChip Akida. (Web reports of a "Loihi 3" in 2026 come from syndicated sites I could not verify; not relied on.)
**Why:** Sony is NewGen's imaging partner on BionzXR and IPU; an event sensor + neuromorphic core is a Sony-lineage always-on vision path at a fraction of a frame camera + LPNPU cost. Also suits XR low-latency tracking (A7) and CRT-VR-class high-refresh motion.
**Fit:** 06E, 2-4 mm² in LP Island or IPU. Touches IPU 8.2, A7, LPNPU, HWTD.

## C11. Contactless Health Sensing (feature on existing tiles) — RANK 25 overall
**What:** breathing and heart-rate from Wi-Fi/UWB radar (extend SONAR), camera rPPG on IPU, fall detection via ISH.
**Precedent (G):** Wi-Fi sensing IEEE 802.11bf (2025), Google Nest Hub Soli sleep sensing, Apple Watch-class algorithms, academic rPPG.
**Fit:** no new silicon: LPNPU models + SONAR + A2 + B4 UWB. Privacy gating through PSM/A9.

## C12. Lockstep Safety Island (automotive Eventide) — product-scope question, not ranked
Ford is a NewGen member. If Eventide ever goes into a car, it needs an ASIL-D lockstep safety island (NVIDIA Thor, Intel SDV SoC, Renesas R-Car precedents). Only relevant if Francis wants an automotive Eventide; raise as a question, do not add.

## C13. Photonic Compute in the fabric (moonshot) — RANK 26 overall, S
Lightmatter's Envise (2021) did matrix multiplies in interferometer meshes before the company pivoted to interconnect. Moonshot: use FOveros 2.0's waveguides for analog optical MACs on low-precision AI ops. Precision (~4-6 bits), calibration drift and ADC/DAC energy are the walls. Note it, don't push it.

---

## Category C ranking (within category; the overall order is in 04-RANKED-SHORTLIST.md)
1. C1 LLM Context Engine (uses Francis's IGZO gain-cell Kache tiers as a strength)
2. C2 Post-quantum crypto engine (CNSA 2.0 deadline lands inside Eventide's life)
3. C3 Photonic external I/O (Lightmatter L200 lineage) with C4 CXL as its protocol
4. C5 ZAM logic-layer PIM (V1 already says ZAM has "compute logic")
5. C6 GNSS + satellite NTN (top-2 for Atom phones)
6. C7 MRAM state retention for AFFINITY
7. C8 CGRA fabric, C9 Wi-Fi 8, C10 neuromorphic event vision
8. C11 health sensing (feature), C12 automotive (question), C13 photonic compute (moonshot)

Sources: Kelle (arXiv 2510.16040); Lightmatter M1000/L200 (DatacenterDynamics, Mar 2025); NIST FIPS 203/204/205; CNSA 2.0 guide (postquantum.com/cnsa-2-0); OpenTitan PQC (IACR 2024/1192); Broadcom Wi-Fi 8 release (Oct 2025) and Qualcomm Wi-Fi 8 (TechRadar, MWC 2026); Intel Hala Point newsroom (2024).
